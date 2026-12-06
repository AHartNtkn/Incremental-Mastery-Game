# The squares group's families (note 134 C3, note 54: full traces of admitted
# items whose natural worked solutions make the pick keys on squares no trace
# had). Run by solve.py in its own namespace (solver, P, Trace and the
# helpers there).


def _sq_right_isosceles(t, V, X, perp, name, circ_reason, mark_reason, avoid_name=None):
    """At V on the straight line XV draw a perpendicular and cut off from it VN
    equal to VX (a circle about V through X): returns (N, the right angle XVN,
    the equality VN = VX). `perp` is the name of the point naming the
    perpendicular."""
    m = t.coords
    Vn, Xn = V.value["pt"], X.value["pt"]
    at0 = P.WANT["c.I11"]([V.value, X.value, V.value], perp)[0]
    K = free_point(t, "c.I11", [V, X, V], perp, f"at {Vn} draw {Vn}{perp} at right angles to {Xn}{Vn}", avoid=[at0])
    jK = t.step("g.join", [V, K], f"join {Vn}{perp}")
    circ = t.step("g.circle", [V, X], circ_reason)
    N = t.step("g.mark", [circ, jK, V, X, V, K], mark_reason, result=pt(name, *at0))
    e = t.step("def.circle", [circ, V, X, N], f"{Vn}{name} is drawn from the centre to the circle, so it equals {Vn}{Xn}")
    a = t.step("fig.same_angle", [K, V, X, N], f"{name} is on {Vn}{perp}, so the angle {Xn}{Vn}{name} is the angle {Xn}{Vn}{perp}")
    r = t.step("ax.trans", [a, pick(K, eq([ang(Xn, Vn, perp)], ["R"]))], f"so the angle {Xn}{Vn}{name} is a right angle")
    return N, r, e


# ---------------------------------------------------------------- square_eight_times

@solver("square_eight_times")
def square_eight_times(params):
    """PIER-MAD-MAT 1041: a square equal to eight times a given square (the
    square on the given straight line AB). Each right-angled isosceles
    triangle doubles the square (I.47): on AB, on its hypotenuse AC, on AE."""
    s = params["AB"]
    g = place([("A", (0, 0)), ("B", (s, 0))], params["turn_deg"])
    g.update(segs("AB"))
    t, (A, B) = setup(g, "A", "B")
    C, rB, eC = _sq_right_isosceles(t, B, A, "K", "C", "with centre B and distance BA describe a circle",
                                    "mark C where the circle meets BK")
    t.step("g.join", [A, C], "join AC")
    q = t.step("I.47", [rB], "ABC is right-angled at B: the square on AC equals the squares on AB and BC")
    s1 = t.step("lem.sq_of_equal", [eC], "BC equals BA, so the squares on them are equal")
    d1 = t.step("ax.subst", [q, s1], "put the square on AB for the square on BC: the square on AC is double the square on AB",
                out=P.sq("B", "C"))
    Ee, rC, eE = _sq_right_isosceles(t, C, A, "L", "E", "with centre C and distance CA describe a circle",
                                     "mark E where the circle meets CL")
    t.step("g.join", [A, Ee], "join AE")
    q = t.step("I.47", [rC], "ACE is right-angled at C: the square on AE equals the squares on AC and CE")
    s2 = t.step("lem.sq_of_equal", [eE], "CE equals CA, so the squares on them are equal")
    d2 = t.step("ax.subst", [q, s2], "put the square on AC for the square on CE: the square on AE is double the square on AC",
                out=P.sq("C", "E"))
    w = t.step("ax.doubles", [d1], "doubles of equals are equal: twice the square on AC is four times the square on AB")
    d2 = t.step("ax.trans", [d2, w], "so the square on AE is four times the square on AB")
    F, rE, eF = _sq_right_isosceles(t, Ee, A, "M", "F", "with centre E and distance EA describe a circle",
                                    "mark F where the circle meets EM")
    t.step("g.join", [A, F], "join AF")
    q = t.step("I.47", [rE], "AEF is right-angled at E: the square on AF equals the squares on AE and EF")
    s3 = t.step("lem.sq_of_equal", [eF], "EF equals EA, so the squares on them are equal")
    d3 = t.step("ax.subst", [q, s3], "put the square on AE for the square on EF: the square on AF is double the square on AE",
                out=P.sq("E", "F"))
    w = t.step("ax.doubles", [d2], "doubles of equals are equal: twice the square on AE is eight times the square on AB")
    d3 = t.step("ax.trans", [d3, w], "so the square on AF is eight times the square on AB")
    sq = t.tool("c.I46", [A, F], "XY", "on AF describe the square AFXY")
    for x, y in (("F", "X"), ("X", "Y"), ("Y", "A")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", "AFXY")])
    f = t.step("lem.square_figure", [sqf, A, F], "the figure AFXY is the square on AF")
    e = t.step("ax.trans", [f, d3], "so the square AFXY is eight times the square on AB")
    t.step("g.state", [sqf, e], "so AFXY is a square, and it is eight times the given square, the square on AB")
    return g, [("right_isosceles_three_times", t)]


# ---------------------------------------------------------------- obtuse_from_greater_square

@solver("obtuse_from_greater_square")
def obtuse_from_greater_square(params):
    """LON-M-1911-09 6a: the square on BC greater than the squares on BA, AC
    together: the angle BAC is obtuse. AD at right angles to AC and equal to
    AB: the square on CD is the squares on BA, AC (I.47), so BC is greater
    than CD, and the angle BAC greater than the right angle DAC (I.25)."""
    b, c, th = params["AB"], params["AC"], math.radians(params["angle_A_deg"])
    g = place([("A", (0, 0)), ("C", (c, 0)), ("B", (b * math.cos(th), b * math.sin(th)))], params["turn_deg"])
    g.update(segs("AB", "BC", "CA"))
    g.update(h1=gt([P.sq("B", "C")], [P.sq("A", "B"), P.sq("A", "C")]))
    t, (A, B, C) = setup(g, "A", "B", "C")
    m = t.coords
    # at A, at right angles to AC, on the side away from B
    at0 = P.WANT["c.I11"]([A.value, C.value, A.value], "K")[0]
    if P.side(at0, m["A"], m["C"]) == P.side(m["B"], m["A"], m["C"]):
        raise ValueError("the perpendicular is taken on the side of AC away from B")
    u = P.sub(at0, m["A"])
    k = b / math.hypot(*u)
    D0 = (m["A"][0] + k * u[0], m["A"][1] + k * u[1])
    K = free_point(t, "c.I11", [A, C, A], "K", "at A draw AK at right angles to AC, on the side away from B", avoid=[D0], past=[D0])
    jK = t.step("g.join", [A, K], "join AK")
    circ = t.step("g.circle", [A, B], "with centre A and distance AB describe a circle")
    D = t.step("g.mark", [circ, jK, A, B, A, K], "mark D where the circle meets AK", result=pt("D", *D0))
    eD = t.step("def.circle", [circ, A, B, D], "AD is drawn from the centre to the circle, so it equals AB")
    a = t.step("fig.same_angle", [K, A, C, D], "D is on AK, so the angle CAD is the angle CAK")
    rA = t.step("ax.trans", [a, pick(K, eq([ang("C", "A", "K")], ["R"]))], "so the angle CAD is a right angle")
    t.step("g.join", [C, D], "join CD")
    q = t.step("I.47", [rA], "CAD is right-angled at A: the square on CD equals the squares on AD and AC")
    s = t.step("lem.sq_of_equal", [eD], "AD equals AB, so the squares on them are equal")
    q = t.step("ax.subst", [q, s], "put the square on AB for the square on AD: the square on CD equals the squares on AB and AC",
               out=P.sq("A", "D"))
    w = t.step("ax.trans_unequal", [t.g("h1"), q],
               "the square on BC is greater than the squares on AB, AC, which together equal the square on CD: so it is greater than the square on CD")
    w = t.step("lem.sq_greater", [w], "the greater square stands on the greater straight line: BC is greater than CD")
    cA = t.step("ax.common", [A, C], "AC is common to the triangles BAC and DAC")
    a = t.step("I.25", [eD, cA, w],
               "the triangles BAC and DAC have BA, AC equal to DA, AC, and the base BC greater than the base DC: the angle BAC is greater than the angle DAC")
    t.step("ax.trans_unequal", [a, rA], "and the angle DAC is a right angle: so the angle BAC is greater than a right angle, that is, obtuse")
    return g, [("right_angle_on_the_other_side", t)]


# ---------------------------------------------------------------- rectangle_whole_and_part

@solver("rectangle_whole_and_part")
def rectangle_whole_and_part(params):
    """RMC-1881-07 1a (Book II.3 proved by Book I, its notions entering by
    Book II Def. 1): AB cut at C; the rectangle AB, BC equals the rectangle
    AC, CB with the square on CB. Euclid's figure: the square CBED on CB, the
    parallel AF to CD meeting ED produced; ABEF is made up of ACDF and CBED."""
    ac, cb = params["AC"], params["CB"]
    g = place([("A", (0, 0)), ("C", (ac, 0)), ("B", (ac + cb, 0))], params["turn_deg"])
    g.update(segs("AB"))
    t, (A, B, C) = setup(g, "A", "B", "C")
    R = {"A": A, "B": B, "C": C}
    sq = t.tool("c.I46", [C, B], "ED", "on CB describe the square CBED")
    Ee, D = t.points["E"], t.points["D"]
    R.update(E=Ee, D=D)
    for x, y in (("B", "E"), ("E", "D"), ("D", "C")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", "CBED")])
    _, right, (pCD_BE, pCB_DE) = square_is_pg(t, sqf, "CBED", R, pars=True)
    m = t.coords
    hit = _line_meet(m["A"], P.add_at(m["A"], P.sub(m["D"], m["C"]), 1.0), m["E"], m["D"])[0]
    K = free_point(t, "c.I31.line", [A, C, D], "K", "through A draw AK parallel to CD", avoid=[hit],
                   avoid_lines=[(m["E"], m["D"])])
    F = line_meet(t, A, K, Ee, D, "F")
    pAF = t.step("fig.par_on_line", [pick(K, P.par("AK", "CD")), A, K, F], "F is on the parallel through A, so AF is parallel to CD")
    pAF_BE = t.step("I.30", i30(t, pAF, pCD_BE), "AF and BE are both parallel to CD, so they are parallel to one another")
    pEF = t.step("fig.par_on_line", [pCB_DE, Ee, D, F], "F is on ED produced, so EF is parallel to CB")
    pAB = t.step("fig.par_on_line", [pEF, B, C, A], "A is on BC produced, so AB is parallel to EF")
    pAC = t.step("fig.par_on_line", [pAB, A, B, C], "C is on AB, so AC is parallel to EF")
    pFD = t.step("fig.par_on_line", [pAC, F, Ee, D], "D is on FE, so FD is parallel to AC")
    gB = t.step("def.parallelogram_from", [A, B, Ee, F, pAB, pAF_BE], "AB is parallel to EF and AF to BE: ABEF is a parallelogram")
    gC = t.step("def.parallelogram_from", [A, C, D, F, pFD, pAF], "AC is parallel to DF and AF to CD: ACDF is a parallelogram")
    # the whole is the two parts (Euclid: AE is equal to AD, CE)
    w = t.step("fig.area_split", [A, B, Ee, F, C, D], "CD cuts ABEF into ACDF and CBED")
    # ABEF is the rectangle AB, BC
    a = t.step("fig.same_angle", [C, B, Ee, A], "A is on BC produced, so the angle ABE is the angle CBE")
    rB = t.step("ax.trans", [a, right[ang("C", "B", "E")]], "which is a right angle")
    r1 = t.step("def.II.1", [gB, rB], "ABEF is right-angled at B: it is the rectangle contained by AB and BE")
    eBE = t.step("def.square", [sqf], "BE equals BC, sides of the square", result=eq([seg("B", "C")], [seg("B", "E")]))
    cAB = t.step("ax.common", [A, B], "AB is common")
    q1 = t.step("lem.rect_of_equal", [cAB, eBE], "AB is AB and BE equals BC: the rectangle AB, BE is the rectangle AB, BC",
                result=eq([P.rect("A", "B", "B", "E")], [P.rect("A", "B", "B", "C")]))
    # ACDF is the rectangle AC, CB
    x = t.step("I.13", [D, C, A, B], "DC stands on the straight line AB: the angles DCA, DCB together equal two right angles")
    x = t.step("ax.subst", [x, right[ang("D", "C", "B")]], "the angle DCB is a right angle", out=ang("D", "C", "B"))
    rC = t.step("ax.cancel", [x], "take a right angle from both: the angle ACD is a right angle")
    r2 = t.step("def.II.1", [gC, rC], "ACDF is right-angled at C: it is the rectangle contained by AC and CD")
    eCD = t.step("def.square", [sqf], "CD equals CB, sides of the square", result=eq([seg("B", "C")], [seg("C", "D")]))
    cAC = t.step("ax.common", [A, C], "AC is common")
    q2 = t.step("lem.rect_of_equal", [cAC, eCD], "AC is AC and CD equals CB: the rectangle AC, CD is the rectangle AC, CB",
                result=eq([P.rect("A", "C", "C", "D")], [P.rect("A", "C", "C", "B")]))
    f = t.step("lem.square_figure", [sqf, C, B], "the figure CBED is the square on CB")
    w = t.step("ax.subst", [w, r1], "put the rectangle AB, BE for ABEF", out=P.quad(*"ABEF"))
    w = t.step("ax.subst", [w, q1], "and the rectangle AB, BC for the rectangle AB, BE", out=P.rect("A", "B", "B", "E"))
    w = t.step("ax.subst", [w, r2], "put the rectangle AC, CD for ACDF", out=P.quad(*"ACDF"))
    w = t.step("ax.subst", [w, q2], "and the rectangle AC, CB for the rectangle AC, CD", out=P.rect("A", "C", "C", "D"))
    t.step("ax.subst", [w, f], "put the square on CB for CBED: the rectangle AB, BC equals the rectangle AC, CB with the square on CB",
           out=P.quad(*"CBED"))
    return g, [("square_on_the_part", t)]


# ---------------------------------------------------------------- Book II.9 proved by Book I (Euclid's figure)

def _rt_isos_halves(t, O, Xr, Vr, X, V, eqOX_OV, right_XOV):
    """_right_isosceles_halves with the right angle's vertex named by O's point
    (not only "O"). Returns (OVX twice = R, OXV twice = R)."""
    o = O.value["pt"]
    s1 = t.step("I.32.sum", [Xr, O, Vr], f"the three angles of the triangle {X}{o}{V} together equal two right angles")
    s2 = t.step("ax.subst", [s1, right_XOV], f"the angle {X}{o}{V} is a right angle", out=ang(X, o, V))
    s3 = t.step("ax.cancel", [s2], f"take one right angle from both: the angles {o}{X}{V} and {o}{V}{X} together make one right angle")
    s4 = t.step("I.5", [eqOX_OV], f"{o}{X} equals {o}{V}, so the angles {o}{X}{V} and {o}{V}{X} at the base are equal")
    s5 = t.step("ax.subst", [s3, s4], f"put the angle {o}{V}{X} for its equal {o}{X}{V}", out=ang(o, X, V))
    s6 = t.step("ax.subst", [s3, s4], f"put the angle {o}{X}{V} for its equal {o}{V}{X}", out=ang(o, V, X))
    return s5, s6


def _ii9_apex(t, A, B, O, eAO, nm):
    """Euclid's II.9 figure on AB bisected at O: OE at right angles to AB and
    equal to OA, joined to A and B. Returns the facts the feet use: the right
    angles AOE, BOE, AEB, the half right angles at A, B and E (taken twice,
    a right angle), OE equal to OA and OB, and the square on AE twice the
    square on AO. nm: the names of the point naming the perpendicular (K) and
    of the apex (E)."""
    a_, b_, o_, k_, e_ = A.value["pt"], B.value["pt"], O.value["pt"], nm["K"], nm["E"]
    at0 = P.WANT["c.I11"]([O.value, A.value, B.value], k_)[0]
    m = t.coords
    u = P.sub(at0, m[o_])
    s = P.dist(m[o_], m[a_]) / math.hypot(*u)
    Eat = (m[o_][0] + s * u[0], m[o_][1] + s * u[1])
    K = free_point(t, "c.I11", [O, A, B], k_, f"at {o_} draw {o_}{k_} at right angles to {a_}{b_}", avoid=[Eat])
    jK = t.step("g.join", [O, K], f"join {o_}{k_}")
    circ = t.step("g.circle", [O, A], f"with centre {o_} and distance {o_}{a_} describe a circle")
    E = t.step("g.mark", [circ, jK, O, A, O, K], f"mark {e_} where the circle meets {o_}{k_}", result=pt(e_, *Eat))
    eOE = t.step("def.circle", [circ, O, A, E], f"{o_}{e_} is drawn from the centre to the circle, so it equals {o_}{a_}")
    w = t.step("fig.same_angle", [K, O, A, E], f"{e_} is on {o_}{k_}, so the angle {a_}{o_}{e_} is the angle {a_}{o_}{k_}")
    rA = t.step("ax.trans", [w, pick(K, eq([ang(a_, o_, k_)], ["R"]))], f"so the angle {a_}{o_}{e_} is a right angle")
    w = t.step("I.13", [E, O, A, B], f"{e_}{o_} stands on {a_}{b_}: the angles {e_}{o_}{a_}, {e_}{o_}{b_} together equal two right angles")
    w = t.step("ax.subst", [w, rA], f"the angle {a_}{o_}{e_} is a right angle", out=ang(a_, o_, e_))
    rB = t.step("ax.cancel", [w], f"take a right angle from both: the angle {b_}{o_}{e_} is a right angle")
    eOB = t.step("ax.trans", [eOE, eAO], f"{o_}{e_} equals {o_}{a_}, which equals {o_}{b_}")
    t.step("g.join", [E, A], f"join {e_}{a_}")
    t.step("g.join", [E, B], f"join {e_}{b_}")
    hA = _rt_isos_halves(t, O, A, E, a_, e_, eOE, rA)
    hB = _rt_isos_halves(t, O, B, E, b_, e_, eOB, rB)
    w = t.step("fig.ang_sum", [A, E, B, O], f"{o_} lies inside the angle {a_}{e_}{b_}: it is the angles {a_}{e_}{o_}, {o_}{e_}{b_} together")
    s_ = t.step("ax.add", [hA[0], hB[0]], f"twice {o_}{e_}{a_} and twice {o_}{e_}{b_} together make two right angles", side=["R", "R"])
    hh = t.step("ax.halves", [s_], f"halving: the angles {o_}{e_}{a_}, {o_}{e_}{b_} together make one right angle")
    rE = t.step("ax.subst", [w, hh], f"so the angle {a_}{e_}{b_} is a right angle")
    q = t.step("I.47", [rA], f"{a_}{o_}{e_} is right-angled at {o_}: the square on {a_}{e_} equals the squares on {a_}{o_}, {o_}{e_}")
    s1 = t.step("lem.sq_of_equal", [eOE], f"{o_}{e_} equals {o_}{a_}, so the squares on them are equal")
    qAE = t.step("ax.subst", [q, s1], f"so the square on {a_}{e_} is twice the square on {a_}{o_}", out=P.sq(o_, e_))
    return {"A": A, "B": B, "O": O, "E": E, "K": K, "rB": rB, "rE": rE, "hB": hB[1], "hEB": hB[0], "qAE": qAE, "eOB": eOB}


def _ii9_foot(t, ap, N, nm, through=None):
    """II.9 at N, a point of OB: the squares on AN, NB together are twice the
    squares on AO, ON. Euclid's figure: NF parallel to OE meeting EB at F, FG
    parallel to AB meeting OE at G, AF joined. `through`: (X, the fact NX
    parallel to OE) when such a line is already drawn; else it is drawn by
    I.31. nm: the names of F, G and of the points naming the parallels (U, V)."""
    A, B, O, E = ap["A"], ap["B"], ap["O"], ap["E"]
    a_, b_, o_, e_, n_ = (x.value["pt"] for x in (A, B, O, E, N))
    f_, g_ = nm["F"], nm["G"]
    m = t.coords
    if through is None:
        hit = _line_meet(m[n_], P.add_at(m[n_], P.sub(m[e_], m[o_]), 1.0), m[e_], m[b_])[0]
        U = free_point(t, "c.I31.line", [N, O, E], nm["U"], f"through {n_} draw {n_}{nm['U']} parallel to {o_}{e_}", avoid=[hit],
                       avoid_lines=[(m[e_], m[b_])])
        pU = pick(U, P.par(n_ + nm["U"], o_ + e_))
        F = line_meet(t, N, U, E, B, f_)
    else:
        # through = (U, NU parallel to OE[, the drawn line's ends when NU
        # lies on a line drawn between other points])
        U, pU = through[:2]
        F = line_meet(t, *(through[2] if len(through) > 2 else (N, U)), E, B, f_)
    u_ = U.value["pt"]
    pNF = t.step("fig.par_on_line", [pU, N, U, F], f"{f_} is on {n_}{u_}, so {n_}{f_} is parallel to {o_}{e_}")
    m = t.coords
    hit = _line_meet(m[f_], P.add_at(m[f_], P.sub(m[b_], m[a_]), 1.0), m[o_], m[e_])[0]
    V = free_point(t, "c.I31.line", [F, A, B], nm["V"], f"through {f_} draw {f_}{nm['V']} parallel to {a_}{b_}", avoid=[hit],
                   avoid_lines=[(m[o_], m[e_])])
    v_ = nm["V"]
    G = line_meet(t, F, V, O, ap["K"], g_)   # OE lies on the drawn OK
    pFG = t.step("fig.par_on_line", [pick(V, P.par(f_ + v_, a_ + b_)), F, V, G], f"{g_} is on {f_}{v_}, so {f_}{g_} is parallel to {a_}{b_}")
    p1 = t.step("fig.par_on_line", [pFG, B, A, O], f"{o_} is on {a_}{b_}, so {b_}{o_} is parallel to {f_}{g_}")
    pON = t.step("fig.par_on_line", [p1, O, B, N], f"{n_} is on {o_}{b_}, so {o_}{n_} is parallel to {f_}{g_}")
    pOG = t.step("fig.par_on_line", [pNF, O, E, G], f"{g_} is on {o_}{e_}, so {o_}{g_} is parallel to {n_}{f_}")
    pg = t.step("def.parallelogram_from", [O, G, F, N, pOG, pON], f"{o_}{g_}{f_}{n_} has its opposite sides parallel: it is a parallelogram")
    k = t.step("I.34", [pg], f"the opposite sides {g_}{f_} and {o_}{n_} of the parallelogram are equal")
    eGF = pick(k, eq([seg(f_, g_)], [seg(n_, o_)]))
    # NF equals NB: the angle at N is right and the angle at B half a right angle
    w = t.step("I.29.ext", [pNF, U, F, ap["K"], E, N, O, B],
               f"{n_}{f_} is parallel to {o_}{e_} and {a_}{b_} falls on them: the exterior angle {b_}{n_}{f_} equals the interior opposite angle {n_}{o_}{e_}")
    w2 = t.step("fig.same_angle", [B, O, E, N], f"{n_} is on {o_}{b_}, so the angle {n_}{o_}{e_} is the angle {b_}{o_}{e_}")
    w = t.step("ax.trans", [w, w2], f"so the angle {b_}{n_}{f_} equals the angle {b_}{o_}{e_}")
    rN = t.step("ax.trans", [w, ap["rB"]], f"which is a right angle")
    b1 = t.step("fig.same_angle", [O, B, E, N], f"{n_} is on {b_}{o_}, so the angle {o_}{b_}{e_} is the angle {n_}{b_}{e_}")
    b2 = t.step("fig.same_angle", [E, B, N, F], f"{f_} is on {b_}{e_}, so the angle {e_}{b_}{n_} is the angle {f_}{b_}{n_}")
    hb = t.step("ax.subst", [ap["hB"], b1], f"put the angle {n_}{b_}{e_} for {o_}{b_}{e_}", out=ang(o_, b_, e_))
    hb = t.step("ax.subst", [hb, b1], "and for the other", out=ang(o_, b_, e_))
    hb = t.step("ax.subst", [hb, b2], f"put the angle {f_}{b_}{n_} for {e_}{b_}{n_}", out=ang(e_, b_, n_))
    hb = t.step("ax.subst", [hb, b2], f"and for the other: twice the angle {n_}{b_}{f_} is a right angle", out=ang(e_, b_, n_))
    s = t.step("I.32.sum", [N, F, B], f"the three angles of the triangle {n_}{f_}{b_} together equal two right angles")
    s = t.step("ax.subst", [s, rN], f"the angle {f_}{n_}{b_} is a right angle", out=ang(b_, n_, f_))
    s = t.step("ax.cancel", [s], f"take a right angle from both: the angles {n_}{f_}{b_}, {n_}{b_}{f_} together make a right angle")
    s = t.step("ax.trans", [s, hb], f"as twice the angle {n_}{b_}{f_} does")
    s = t.step("ax.cancel", [s], f"take the angle {n_}{b_}{f_} from both: the angles {n_}{f_}{b_} and {n_}{b_}{f_} are equal")
    eNF = t.step("I.6", [s], f"so the sides {n_}{f_} and {n_}{b_} opposite them are equal")
    # GF equals GE: the angle at G is right and the angle at E half a right angle
    w = t.step("I.29.ext", [pFG, V, F, A, B, G, O, E],
               f"{g_}{f_} is parallel to {a_}{b_} and {o_}{e_} falls on them: the exterior angle {e_}{g_}{f_} equals the interior opposite angle {g_}{o_}{b_}")
    w2 = t.step("fig.same_angle", [E, O, B, G], f"{g_} is on {o_}{e_}, so the angle {g_}{o_}{b_} is the angle {e_}{o_}{b_}")
    w = t.step("ax.trans", [w, w2], f"so the angle {e_}{g_}{f_} equals the angle {e_}{o_}{b_}")
    rG = t.step("ax.trans", [w, ap["rB"]], "which is a right angle")
    hE = _ii9_half_at_E(t, ap, G, F)
    s = t.step("I.32.sum", [E, G, F], f"the three angles of the triangle {e_}{g_}{f_} together equal two right angles")
    s = t.step("ax.subst", [s, rG], f"the angle {e_}{g_}{f_} is a right angle", out=ang(e_, g_, f_))
    s = t.step("ax.cancel", [s], f"take a right angle from both: the angles {g_}{e_}{f_}, {e_}{f_}{g_} together make a right angle")
    s = t.step("ax.trans", [s, hE], f"as twice the angle {g_}{e_}{f_} does")
    s = t.step("ax.cancel", [s], f"take the angle {g_}{e_}{f_} from both: the angles {e_}{f_}{g_} and {g_}{e_}{f_} are equal")
    eGE = t.step("I.6", [s], f"so the sides {g_}{e_} and {g_}{f_} opposite them are equal")
    # the squares
    q = t.step("I.47", [rG], f"{e_}{g_}{f_} is right-angled at {g_}: the square on {e_}{f_} equals the squares on {e_}{g_}, {g_}{f_}")
    s1 = t.step("lem.sq_of_equal", [eGE], f"{g_}{e_} equals {g_}{f_}, so the squares on them are equal")
    q = t.step("ax.subst", [q, s1], f"so the square on {e_}{f_} is twice the square on {g_}{f_}", out=P.sq(e_, g_))
    s2 = t.step("lem.sq_of_equal", [eGF], f"{g_}{f_} equals {o_}{n_}, so the squares on them are equal")
    q = t.step("ax.subst", [q, s2], f"put the square on {o_}{n_} for the square on {g_}{f_}", out=P.sq(f_, g_))
    qEF = t.step("ax.subst", [q, s2], f"and for the other: the square on {e_}{f_} is twice the square on {o_}{n_}", out=P.sq(f_, g_))
    t.step("g.join", [A, F], f"join {a_}{f_}")
    w = t.step("fig.same_angle", [B, E, A, F], f"{f_} is on {e_}{b_}, so the angle {a_}{e_}{f_} is the angle {a_}{e_}{b_}")
    rAEF = t.step("ax.trans", [w, ap["rE"]], "which is a right angle")
    q = t.step("I.47", [rAEF], f"{a_}{e_}{f_} is right-angled at {e_}: the square on {a_}{f_} equals the squares on {a_}{e_}, {e_}{f_}")
    q = t.step("ax.subst", [q, ap["qAE"]], f"put twice the square on {a_}{o_} for the square on {a_}{e_}", out=P.sq(a_, e_))
    qAF = t.step("ax.subst", [q, qEF], f"and twice the square on {o_}{n_} for the square on {e_}{f_}", out=P.sq(e_, f_))
    w = t.step("I.13", [F, N, A, B], f"{f_}{n_} stands on {a_}{b_}: the angles {f_}{n_}{a_}, {f_}{n_}{b_} together equal two right angles")
    w = t.step("ax.subst", [w, rN], f"the angle {f_}{n_}{b_} is a right angle", out=ang(b_, n_, f_))
    rNA = t.step("ax.cancel", [w], f"take a right angle from both: the angle {a_}{n_}{f_} is a right angle")
    q = t.step("I.47", [rNA], f"{a_}{n_}{f_} is right-angled at {n_}: the square on {a_}{f_} equals the squares on {a_}{n_}, {n_}{f_}")
    s3 = t.step("lem.sq_of_equal", [eNF], f"{n_}{f_} equals {n_}{b_}, so the squares on them are equal")
    q = t.step("ax.subst", [q, s3], f"put the square on {n_}{b_} for the square on {n_}{f_}", out=P.sq(n_, f_))
    return t.step("ax.trans", [q, qAF],
                  f"so the squares on {a_}{n_}, {n_}{b_} together are twice the squares on {a_}{o_}, {o_}{n_} (II.9)")


def _ii9_half_at_E(t, ap, G, F):
    """Twice the angle GEF is a right angle: it is the angle OEB (G on EO, F on EB)."""
    O, E, B = ap["O"], ap["E"], ap["B"]
    o_, e_, b_, g_, f_ = (x.value["pt"] for x in (O, E, B, G, F))
    w1 = t.step("fig.same_angle", [O, E, B, G], f"{g_} is on {e_}{o_}, so the angle {o_}{e_}{b_} is the angle {g_}{e_}{b_}")
    w2 = t.step("fig.same_angle", [B, E, G, F], f"{f_} is on {e_}{b_}, so the angle {b_}{e_}{g_} is the angle {f_}{e_}{g_}")
    h = t.step("ax.subst", [ap["hEB"], w1], f"put the angle {g_}{e_}{b_} for {o_}{e_}{b_}", out=ang(o_, e_, b_))
    h = t.step("ax.subst", [h, w1], "and for the other", out=ang(o_, e_, b_))
    h = t.step("ax.subst", [h, w2], f"put the angle {f_}{e_}{g_} for {b_}{e_}{g_}", out=ang(b_, e_, g_))
    return t.step("ax.subst", [h, w2], f"and for the other: twice the angle {g_}{e_}{f_} is a right angle", out=ang(b_, e_, g_))


def _perp_right_par(t, ap, X, foot):
    """X's perpendicular X-foot on AB (drawn by I.12, foot between O and B):
    the angles at the foot on both sides are right, and X-foot is parallel to
    OE (I.28, the exterior angle at the foot equal to the interior opposite
    angle at O, both right). Returns (right at A side, right at B side, par)."""
    A, B, O, E = ap["A"], ap["B"], ap["O"], ap["E"]
    a_, b_, o_, e_, x_, n_ = (r.value["pt"] for r in (A, B, O, E, X, foot))
    rA = pick(foot, eq([ang(x_, n_, a_)], ["R"]))
    t.step("g.join", [X, foot], f"join {x_}{n_}")
    w = t.step("I.13", [X, foot, A, B], f"{x_}{n_} stands on {a_}{b_}: the angles {x_}{n_}{a_}, {x_}{n_}{b_} together equal two right angles")
    w = t.step("ax.subst", [w, rA], f"the angle {x_}{n_}{a_} is a right angle", out=ang(x_, n_, a_))
    rB = t.step("ax.cancel", [w], f"take a right angle from both: the angle {x_}{n_}{b_} is a right angle")
    w = t.step("fig.same_angle", [B, O, E, foot], f"{n_} is on {o_}{b_}, so the angle {n_}{o_}{e_} is the angle {b_}{o_}{e_}")
    w = t.step("ax.trans", [w, ap["rB"]], "which is a right angle")
    e = t.step("ax.trans", [rB, w], f"the exterior angle {b_}{n_}{x_} and the interior opposite angle {n_}{o_}{e_} are both right, so they are equal")
    p = t.step("I.28.ext", [e, foot, X, O, E, foot, O, B],
               f"{a_}{b_} falls on {n_}{x_} and {o_}{e_} making the exterior angle {b_}{n_}{x_} equal to the interior opposite angle {n_}{o_}{e_}: {n_}{x_} is parallel to {o_}{e_}")
    return rA, rB, p


def _sq_apollonius(t, ap, X, foot, ii9, nm, rights):
    """The squares on XA, XB together are twice the squares on AO, OX, X a point
    whose foot on AB is `foot` (between O and B), from II.9 at the foot (ii9:
    the squares on A-foot, foot-B twice those on AO, O-foot) and I.47 three times."""
    A, B, O = ap["A"], ap["B"], ap["O"]
    a_, b_, o_, x_, n_ = (r.value["pt"] for r in (A, B, O, X, foot))
    rA, rB = rights
    q1 = t.step("I.47", [rA], f"{x_}{n_}{a_} is right-angled at {n_}: the square on {x_}{a_} equals the squares on {x_}{n_}, {n_}{a_}")
    q2 = t.step("I.47", [rB], f"{x_}{n_}{b_} is right-angled at {n_}: the square on {x_}{b_} equals the squares on {x_}{n_}, {n_}{b_}")
    w = t.step("fig.same_angle", [A, foot, X, O], f"{o_} is on {n_}{a_}, so the angle {a_}{n_}{x_} is the angle {o_}{n_}{x_}")
    rO = t.step("ax.trans", [w, rA], "which is a right angle")
    t.step("g.join", [X, O], f"join {x_}{o_}")
    q3 = t.step("I.47", [rO], f"{x_}{n_}{o_} is right-angled at {n_}: the square on {x_}{o_} equals the squares on {x_}{n_}, {n_}{o_}")
    s = t.step("ax.add", [q1, q2], f"the squares on {x_}{a_}, {x_}{b_} together equal twice the square on {x_}{n_} with the squares on {a_}{n_}, {n_}{b_}",
               result=eq([P.sq(x_, a_), P.sq(x_, b_)], [P.sq(x_, n_), P.sq(x_, n_), P.sq(a_, n_), P.sq(n_, b_)]))
    s = t.step("ax.subst", [s, ii9], f"put twice the squares on {a_}{o_}, {o_}{n_} for the squares on {a_}{n_}, {n_}{b_}",
               result=eq([P.sq(x_, a_), P.sq(x_, b_)], [P.sq(x_, n_), P.sq(x_, n_), P.sq(a_, o_), P.sq(a_, o_), P.sq(o_, n_), P.sq(o_, n_)]))
    d = t.step("ax.doubles", [q3], f"doubles of equals: twice the square on {x_}{o_} is twice the squares on {x_}{n_}, {n_}{o_}")
    return t.step("ax.subst", [s, d], f"so the squares on {x_}{a_}, {x_}{b_} together are twice the squares on {a_}{o_}, {o_}{x_}",
                  result=eq([P.sq(x_, a_), P.sq(x_, b_)], [P.sq(a_, o_), P.sq(a_, o_), P.sq(o_, x_), P.sq(o_, x_)]))


# ---------------------------------------------------------------- squares_sum_constant_circle

@solver("squares_sum_constant_circle")
def squares_sum_constant_circle(params):
    """SHEF-1904-09 7b: P and Q two points whose squares on their distances
    from A and B have the same sum (the constant): they are equally distant
    from O, the middle of AB, so the locus is a circle about O. Each sum is
    twice the squares on AO and on the distance from O (Apollonius, from II.9
    at the foot of the perpendicular, Euclid's figure); take twice the square
    on AO from both, halve, and equal squares stand on equal lines."""
    L, r = params["AB"], params["OP"]
    tp, tq = math.radians(params["P_deg"]), math.radians(params["Q_deg"])
    O0 = (L / 2, 0)
    g = place([("A", (0, 0)), ("B", (L, 0)), ("P", (O0[0] + r * math.cos(tp), r * math.sin(tp))),
               ("Q", (O0[0] + r * math.cos(tq), r * math.sin(tq)))], params["turn_deg"])
    g.update(segs("AB", "PA", "PB", "QA", "QB"))
    g.update(h1=eq([P.sq("P", "A"), P.sq("P", "B")], [P.sq("Q", "A"), P.sq("Q", "B")]))
    t, (A, B, Pp, Q) = setup(g, "A", "B", "P", "Q")
    O = t.tool("c.I10", [A, B], "O", "bisect AB at O")
    eAO = pick(O, eq([seg("A", "O")], [seg("O", "B")]))
    ap = _ii9_apex(t, A, B, O, eAO, {"K": "K", "E": "E"})
    N = t.tool("c.I12", [Pp, A, B], "N", "from P draw PN perpendicular to AB")
    M = t.tool("c.I12", [Q, A, B], "M", "from Q draw QM perpendicular to AB")
    kN = _perp_right_par(t, ap, Pp, N)
    iN = _ii9_foot(t, ap, N, {"F": "F", "G": "G", "V": "V"}, through=(Pp, kN[2]))
    kM = _perp_right_par(t, ap, Q, M)
    iM = _ii9_foot(t, ap, M, {"F": "H", "G": "L", "V": "X"}, through=(Q, kM[2]))
    sP = _sq_apollonius(t, ap, Pp, N, iN, {}, kN[:2])
    sQ = _sq_apollonius(t, ap, Q, M, iM, {}, kM[:2])
    w = t.step("ax.trans", [sP, t.g("h1")], "the squares on PA, PB together equal the squares on QA, QB: so twice the squares on AO, OP equal the squares on QA, QB")
    w = t.step("ax.trans", [w, sQ], "which are twice the squares on AO, OQ")
    w = t.step("ax.cancel", [w], "take twice the square on AO from both: twice the square on OP equals twice the square on OQ")
    w = t.step("ax.halves", [w], "halves of equals are equal: the square on OP equals the square on OQ")
    t.step("lem.equal_squares", [w], "equal squares stand on equal straight lines: OP equals OQ, so P is on the circle about O through Q")
    return g, [("apollonius_by_II9", t)]


# ---------------------------------------------------------------- square_diagonal_less_than_rectangle

@solver("square_diagonal_less_than_rectangle")
def square_diagonal_less_than_rectangle(params):
    """LON-M-1894-01 5b: in Euclid's II.14 figure (the rectangle BCDE with BE
    the greater side, EF equal to ED on BE produced, G the middle of BF, H on
    DE produced with GH equal to GB) the square on EH equals the rectangle;
    its diagonal is less than the rectangle's diagonal BD. The square on BD is
    the squares on BE, EF (I.47), twice those on BG, GE (II.9 at E, Euclid's
    figure, the parallel at E being EH); the square on BG is those on GE, EH
    (I.47), and twice the square on EH is the square on the square's diagonal:
    so the square on BD is that square with four times the square on GE."""
    a, b = params["BE"], params["ED"]
    gx = (b - a) / 2
    g = place([("E", (0, 0)), ("B", (-a, 0)), ("C", (-a, -b)), ("D", (0, -b)), ("F", (b, 0)),
               ("G", (gx, 0)), ("H", (0, math.sqrt(a * b)))], params["turn_deg"])
    g.update(segs("BC", "CD", "BF", "DH", "GH"))
    g.update(h1=["pg", P.fig_name("pg", "BCDE")], h2=eq([ang("B", "E", "D")], ["R"]),
             h3=eq([seg("E", "F")], [seg("E", "D")]), h4=eq([seg("B", "G")], [seg("G", "F")]),
             h5=eq([seg("G", "H")], [seg("G", "B")]), h6=gt([seg("B", "E")], [seg("E", "D")]),
             l1=P.norm(["line", "BGF"]), l2=P.norm(["line", "BEF"]), l3=P.norm(["line", "DEH"]))
    t, (B, D, Ee, F, G, H) = setup(g, "B", "D", "E", "F", "G", "H")
    ap = _ii9_apex(t, B, F, G, t.g("h4"), {"K": "K", "E": "L"})
    # EH is at right angles to BF, so it is parallel to GL (I.28)
    w = t.step("I.15", [B, F, D, H, Ee], "BF and DH cut at E: the vertical angles BED, FEH are equal")
    rF = t.step("ax.trans", [w, t.g("h2")], "and BED is a right angle, so FEH is a right angle")
    w = t.step("fig.same_angle", [F, G, ap["E"], Ee], "E is on GF, so the angle EGL is the angle FGL")
    w = t.step("ax.trans", [w, ap["rB"]], "which is a right angle")
    e = t.step("ax.trans", [rF, w], "the exterior angle FEH and the interior opposite angle EGL are both right, so they are equal")
    pEH = t.step("I.28.ext", [e, Ee, H, G, ap["E"], Ee, G, F],
                 "BF falls on EH and GL making the exterior angle FEH equal to the interior opposite angle EGL: EH is parallel to GL")
    ii9 = _ii9_foot(t, ap, Ee, {"F": "M", "G": "N", "V": "P"}, through=(H, pEH, (D, H)))
    # the rectangle's diagonal
    t.step("g.join", [B, D], "join BD")
    q = t.step("I.47", [t.g("h2")], "BED is right-angled at E: the square on BD equals the squares on BE, ED")
    s = t.step("lem.sq_of_equal", [t.g("h3")], "EF equals ED, so the squares on them are equal")
    q = t.step("ax.subst", [q, s], "put the square on EF for the square on ED", out=P.sq("E", "D"))
    q = t.step("ax.trans", [q, ii9], "so the square on BD is twice the squares on BG, GE")
    # the square on BG is the squares on GE, EH
    w = t.step("I.13", [B, Ee, D, H], "BE stands on DH: the angles BED, BEH together equal two right angles")
    w = t.step("ax.subst", [w, t.g("h2")], "the angle BED is a right angle", out=ang("B", "E", "D"))
    w = t.step("ax.cancel", [w], "take a right angle from both: the angle BEH is a right angle")
    w2 = t.step("fig.same_angle", [B, Ee, H, G], "G is on EB, so the angle GEH is the angle BEH")
    rG = t.step("ax.trans", [w2, w], "which is a right angle")
    w = t.step("I.47", [rG], "GEH is right-angled at E: the square on GH equals the squares on GE, EH")
    s = t.step("lem.sq_of_equal", [t.g("h5")], "GH equals GB, so the squares on them are equal")
    w = t.step("ax.subst", [w, s], "so the square on GB equals the squares on GE, EH", out=P.sq("G", "H"))
    w = t.step("ax.doubles", [w], "doubles of equals: twice the square on BG is twice the squares on GE, EH")
    q = t.step("ax.subst", [q, w], "so the square on BD is twice the square on EH with four times the square on GE",
               result=eq([P.sq("B", "D")], [P.sq("E", "H"), P.sq("E", "H")] + [P.sq("E", "G")] * 4))
    # the square on EH and its diagonal
    sq = t.tool("c.I46", [Ee, H], "XY", "on EH describe the square EHXY, the square equal to the rectangle (II.14)")
    for x, y in (("H", "X"), ("X", "Y")):      # EY lies on BF, already drawn
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", "EHXY")])
    rH = t.step("def.square", [sqf], "EHXY is a square, so its angle EHX is a right angle", result=eq([ang("E", "H", "X")], ["R"]))
    eHX = t.step("def.square", [sqf], "HX equals HE, sides of the square", result=eq([seg("E", "H")], [seg("H", "X")]))
    t.step("g.join", [Ee, t.points["X"]], "join EX, the diagonal of the square")
    d = t.step("I.47", [rH], "EHX is right-angled at H: the square on EX equals the squares on EH, HX")
    s = t.step("lem.sq_of_equal", [eHX], "HX equals HE, so the squares on them are equal")
    d = t.step("ax.subst", [d, s], "so the square on EX is twice the square on EH", out=P.sq("H", "X"))
    q = t.step("ax.subst", [q, d], "so the square on BD is the square on EX with four times the square on GE",
               result=eq([P.sq("B", "D")], [P.sq("E", "X")] + [P.sq("E", "G")] * 4))
    w = t.step("ax.whole_part_sum", [q], "the whole is greater than its part: the square on BD is greater than the square on EX")
    t.step("lem.sq_greater", [pick(w, gt([P.sq("B", "D")], [P.sq("E", "X")]))], "the greater square stands on the greater straight line: the diagonal BD of the rectangle is greater than the diagonal EX of the square")
    return g, [("ii9_at_E", t)]
