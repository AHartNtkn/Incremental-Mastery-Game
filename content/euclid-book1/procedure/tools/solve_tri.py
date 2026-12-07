"""Group "tri": full traces for witnesses of the pick keys on triangles' areas
(=:t and >:t; note 134 C3, note 54 C1-C3). solve.py runs this file in its
own namespace, so solver, P, Trace, pt, setup, segs, place, pick,
free_point, parallel_meet and the term helpers are its own."""


def _tri_parallel(t, X, A, B, name, reason):
    """Through X draw (and draw out) the straight line XK parallel to AB, so
    that triangles with their common vertex X stand between the same
    parallels (the convention of midpoints_line_parallel). Returns the fact."""
    K = free_point(t, "c.I31.line", [X, A, B], name, reason)
    Xn, An, Bn = (r.value["pt"] for r in (X, A, B))
    t.step("g.join", [X, K], f"draw the parallel {Xn}{name}")
    return pick(K, P.par(Xn + name, An + Bn))


# ---------------------------------------------------------------- trapezium_diagonal_triangles

@solver("trapezium_diagonal_triangles")
def trapezium_diagonal_triangles(params):
    ab, dc, h, off = params["AB"], params["DC"], params["height"], params["D_offset"]
    A0, B0, D0, C0 = (0, 0), (ab, 0), (off, h), (off + dc, h)
    O0 = _line_meet(A0, C0, B0, D0)[0]
    g = place([("A", A0), ("B", B0), ("C", C0), ("D", D0), ("O", O0)], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD"))
    g.update(h1=P.par("AB", "CD"), goal=eq([tri("A", "O", "D")], [tri("B", "O", "C")]))
    t, (A, B, C, D, O) = setup(g, *"ABCDO")
    k = t.step("I.37", [t.g("h1"), A, B, D, C],
               "the triangles ABD and ABC are on the same base AB and between the same parallels AB and DC: they are equal")
    w1 = t.step("fig.area_split_tri", [A, B, D, O], "O is on BD: the triangle ABD is made up of ABO and AOD")
    w2 = t.step("fig.area_split_tri", [B, A, C, O], "O is on AC: the triangle ABC is made up of ABO and BOC")
    s = t.step("ax.subst", [k, w1], "put ABO and AOD for the triangle ABD", out=tri("A", "B", "D"))
    s = t.step("ax.subst", [s, w2], "put ABO and BOC for the triangle ABC: ABO with AOD equals ABO with BOC",
               out=tri("A", "B", "C"))
    t.step("ax.cancel", [s], "take the common triangle ABO from both: the triangles AOD and BOC are equal")
    return g, [("same_base", t)]


# ---------------------------------------------------------------- trapezium_middle_triangles

@solver("trapezium_middle_triangles")
def trapezium_middle_triangles(params):
    bc, ad, h, off = params["BC"], params["AD"], params["height"], params["A_offset"]
    B0, C0, A0, D0 = (0, 0), (bc, 0), (off, h), (off + ad, h)
    E0 = _line_meet(A0, C0, B0, D0)[0]
    F0 = (bc / 2, 0)
    g = place([("A", A0), ("B", B0), ("C", C0), ("D", D0), ("E", E0), ("F", F0)], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD", "EF", "AF", "DF"))
    g.update(h1=P.par("AD", "BC"), h2=eq([seg("B", "F")], [seg("F", "C")]),
             goal=eq([tri("A", "E", "F")], [tri("D", "E", "F")]))
    t, (A, B, C, D, Ee, F) = setup(g, *"ABCDEF")
    k = t.step("I.37", [t.g("h1"), B, C, A, D],
               "the triangles ABC and DBC are on the same base BC and between the same parallels AD and BC: they are equal")
    a1 = t.step("I.38", [t.g("h2"), t.g("h1"), B, F, F, C, A, A],
                "BF equals FC, on one straight line, and A is on the parallel AD: the triangles ABF and AFC are equal")
    d1 = t.step("I.38", [t.g("h2"), t.g("h1"), B, F, F, C, D, D],
                "BF equals FC, on one straight line, and D is on the parallel AD: the triangles DBF and DFC are equal")
    wa = t.step("fig.area_split_tri", [A, B, C, F], "F is on BC: the triangle ABC is made up of ABF and AFC")
    wd = t.step("fig.area_split_tri", [D, B, C, F], "F is on BC: the triangle DBC is made up of DBF and DFC")
    wa = t.step("ax.subst", [wa, a1], "put AFC for its equal ABF: the triangle ABC is twice AFC", out=tri("A", "B", "F"))
    wd = t.step("ax.subst", [wd, d1], "put DFB for its equal DFC: the triangle DBC is twice DFB", out=tri("D", "F", "C"))
    s = t.step("ax.subst", [k, wa], "put twice AFC for the triangle ABC", out=tri("A", "B", "C"))
    s = t.step("ax.subst", [s, wd], "put twice DFB for the triangle DBC: twice AFC equals twice DFB", out=tri("B", "C", "D"))
    h = t.step("ax.halves", [s], "halves of equals are equal: the triangles AFC and DFB are equal")
    fE = _tri_parallel(t, Ee, B, C, "K", "through E draw a straight line parallel to BC, so that EBF and EFC lie between the same parallels")
    e1 = t.step("I.38", [t.g("h2"), fE, B, F, F, C, Ee, Ee],
                "BF equals FC, on one straight line, and E is on the parallel to BC: the triangles EBF and EFC are equal")
    w1 = t.step("fig.area_split_tri", [F, A, C, Ee], "E is on AC: the triangle AFC is made up of AFE and EFC")
    w2 = t.step("fig.area_split_tri", [F, D, B, Ee], "E is on DB: the triangle DFB is made up of DFE and EFB")
    s = t.step("ax.subst", [h, w1], "put AFE and EFC for the triangle AFC", out=tri("A", "C", "F"))
    s = t.step("ax.subst", [s, w2], "put DFE and EFB for the triangle DFB: AFE with EFC equals DFE with EFB",
               out=tri("B", "D", "F"))
    t.step("ax.subtract", [s, e1], "take the equal triangles EFC and EFB away: the triangles AEF and DEF are equal")
    return g, [("halves", t)]


# ---------------------------------------------------------------- vertex_twice_as_far_triangle_double

@solver("vertex_twice_as_far_triangle_double")
def vertex_twice_as_far(params):
    bc, ef, ea, th = params["BC"], params["E_frac"], params["EA"], math.radians(params["angle_deg"])
    E0 = (ef * bc, 0)
    A0 = (E0[0] + ea * math.cos(th), ea * math.sin(th))
    D0 = ((E0[0] + A0[0]) / 2, A0[1] / 2)
    g = place([("A", A0), ("B", (0, 0)), ("C", (bc, 0)), ("D", D0), ("E", E0)], params["turn_deg"])
    g.update(segs("AB", "AC", "BC", "BD", "CD", "AE"))
    g.update(h1=eq([seg("A", "E")], [seg("D", "E"), seg("D", "E")]),
             goal=eq([tri("A", "B", "C")], [tri("B", "C", "D"), tri("B", "C", "D")]))
    t, (A, B, C, D, Ee) = setup(g, *"ABCDE")
    w = t.step("fig.seg_sum", [A, D, Ee], "D is on AE, so AE is made up of AD and DE")
    s = t.step("ax.trans", [w, t.g("h1")], "both equal AE: AD with DE equals twice DE")
    eAD = t.step("ax.cancel", [s], "take DE from both: AD equals DE")
    fB = _tri_parallel(t, B, A, Ee, "K", "through B draw a straight line parallel to AE, so that BAD and BDE lie between the same parallels")
    fC = _tri_parallel(t, C, A, Ee, "L", "through C draw a straight line parallel to AE, so that CAD and CDE lie between the same parallels")
    k1 = t.step("I.38", [eAD, fB, A, D, D, Ee, B, B],
                "AD equals DE, on one straight line, and B is on the parallel to AE: the triangles BAD and BDE are equal")
    k2 = t.step("I.38", [eAD, fC, A, D, D, Ee, C, C],
                "AD equals DE, on one straight line, and C is on the parallel to AE: the triangles CAD and CDE are equal")
    w1 = t.step("fig.area_split_tri", [B, A, Ee, D], "D is on AE: the triangle BAE is made up of BAD and BDE")
    w2 = t.step("fig.area_split_tri", [C, A, Ee, D], "D is on AE: the triangle CAE is made up of CAD and CDE")
    w3 = t.step("fig.area_split_tri", [A, B, C, Ee], "E is on BC: the triangle ABC is made up of ABE and AEC")
    w4 = t.step("fig.area_split_tri", [D, B, C, Ee], "E is on BC: the triangle DBC is made up of DBE and DEC")
    x1 = t.step("ax.subst", [w1, k1], "put BDE for its equal BAD: the triangle BAE is twice BDE", out=tri("A", "B", "D"))
    x2 = t.step("ax.subst", [w2, k2], "put CDE for its equal CAD: the triangle CAE is twice CDE", out=tri("A", "C", "D"))
    x = t.step("ax.subst", [w3, x1], "put twice BDE for ABE", out=tri("A", "B", "E"))
    x = t.step("ax.subst", [x, x2], "put twice CDE for AEC: the triangle ABC is twice DBE with twice DEC", out=tri("A", "C", "E"))
    d = t.step("ax.doubles", [w4], "doubles of equals are equal: twice DBC is twice DBE with twice DEC")
    t.step("ax.trans", [x, d], "both are twice DBE with twice DEC: the triangle ABC is double the triangle DBC")
    return g, [("halves_of_the_line", t)]


# ---------------------------------------------------------------- parallelogram_inner_triangle_less

@solver("parallelogram_inner_triangle_less")
def parallelogram_inner_triangle(params):
    ab, ad, th = params["AB"], params["AD"], math.radians(params["angle_A_deg"])
    D0 = (ad * math.cos(th), ad * math.sin(th))
    C0 = (ab + D0[0], D0[1])
    p_, q_ = params["P_frac"], params["Q_frac"]
    P0 = (ab + p_ * D0[0], p_ * D0[1])
    Q0 = (C0[0] + q_ * (D0[0] - C0[0]), C0[1])
    g = place([("A", (0, 0)), ("B", (ab, 0)), ("C", C0), ("D", D0), ("P", P0), ("Q", Q0)], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "BD", "AP", "AQ", "PQ"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], goal=gt([tri("A", "B", "D")], [tri("A", "P", "Q")]))
    def through_p(t, A, B, C, D, Pp, Q):
        pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of the parallelogram are parallel",
                     result=P.par("AB", "CD"))
        t.step("g.join", [B, Q], "join BQ")
        k = t.step("I.37", [pAB, A, B, D, Q],
                   "the triangles ABD and ABQ are on the same base AB and between the same parallels AB and DC: they are equal")
        X, fX, _ = parallel_meet(t, Pp, A, Q, A, B, "X", "sAB", line_reason="through P draw a straight line parallel to AQ")
        t.step("g.join", [Q, X], "join QX")
        k2 = t.step("I.37", [fX, A, Q, Pp, X],
                    "the triangles AQP and AQX are on the same base AQ and between the same parallels AQ and XP: they are equal")
        w = t.step("fig.area_split_tri", [Q, A, B, X], "X is on AB: the triangle QAB is made up of QAX and QXB")
        v = t.step("ax.whole_part_sum", [w], "the whole triangle ABQ is greater than its part AQX")
        v = t.step("ax.trans_unequal", [pick(v, gt([tri("A", "B", "Q")], [tri("A", "Q", "X")])), k2],
                   "AQX equals APQ, so the triangle ABQ is greater than APQ")
        t.step("ax.trans_unequal", [v, k], "ABQ equals ABD, so the triangle ABD is greater than APQ")

    def through_q(t, A, B, C, D, Pp, Q):
        pAD = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AD and BC of the parallelogram are parallel",
                     result=P.par("AD", "BC"))
        t.step("g.join", [D, Pp], "join DP")
        k = t.step("I.37", [pAD, A, D, B, Pp],
                   "the triangles ADB and ADP are on the same base AD and between the same parallels AD and BC: they are equal")
        Y, fY, _ = parallel_meet(t, Q, A, Pp, A, D, "Y", "sAD", line_reason="through Q draw a straight line parallel to AP")
        t.step("g.join", [Pp, Y], "join PY")
        k2 = t.step("I.37", [fY, A, Pp, Q, Y],
                    "the triangles APQ and APY are on the same base AP and between the same parallels AP and YQ: they are equal")
        w = t.step("fig.area_split_tri", [Pp, A, D, Y], "Y is on AD: the triangle PAD is made up of PAY and PYD")
        v = t.step("ax.whole_part_sum", [w], "the whole triangle ADP is greater than its part APY")
        v = t.step("ax.trans_unequal", [pick(v, gt([tri("A", "D", "P")], [tri("A", "P", "Y")])), k2],
                   "APY equals APQ, so the triangle ADP is greater than APQ")
        t.step("ax.trans_unequal", [v, k], "ADP equals ADB, so the triangle ABD is greater than APQ")

    # The method's free choice (note 64 J6): the parallel through P, or else through Q, whichever first
    # keeps every reading clear of the margin
    for name, method in (("same_base", through_p), ("same_base_at_q", through_q)):
        t, pts_ = setup(g, *"ABCDPQ")
        try:
            method(t, *pts_)
        except ValueError as err:
            if "within the margin" not in str(err) or method is through_q:
                raise
            continue
        return g, [(name, t)]


# ---------------------------------------------------------------- rhombus_greatest_given_diagonals

@solver("rhombus_greatest_given_diagonals")
def rhombus_greatest(params):
    ab, ad, th = params["AB"], params["AD"], math.radians(params["angle_A_deg"])
    D0 = (ad * math.cos(th), ad * math.sin(th))
    C0 = (ab + D0[0], D0[1])
    g = place([("A", (0, 0)), ("B", (ab, 0)), ("C", C0), ("D", D0), ("O", (C0[0] / 2, C0[1] / 2))], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")])
    t, (A, B, C, D, O) = setup(g, *"ABCDO")
    m = t.coords
    # the diagonals of the parallelogram bisect one another
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of the parallelogram are parallel",
                 result=P.par("AB", "CD"))
    k34 = t.step("I.34", [t.g("h1")], "the opposite sides of the parallelogram are equal, and the diameter BD bisects it")
    a1 = t.step("I.29.alt", [pAB, B, A, C, D, A, C], "AC falls on the parallels AB and DC: the alternate angles BAC and ACD are equal")
    a2 = t.step("I.29.alt", [pAB, A, B, D, C, B, D], "BD falls on the parallels AB and DC: the alternate angles ABD and BDC are equal")
    s1 = t.step("fig.same_angle", [C, A, B, O], "O is on AC, so the angle BAO is the angle BAC")
    s2 = t.step("fig.same_angle", [A, C, D, O], "O is on CA, so the angle OCD is the angle ACD")
    s3 = t.step("fig.same_angle", [D, B, A, O], "O is on BD, so the angle ABO is the angle ABD")
    s4 = t.step("fig.same_angle", [B, D, C, O], "O is on DB, so the angle ODC is the angle BDC")
    x1 = t.step("ax.trans", [s1, a1], "so the angle BAO equals the angle ACD")
    x1 = t.step("ax.trans", [x1, s2], "and so equals the angle OCD")
    x2 = t.step("ax.trans", [s3, a2], "so the angle ABO equals the angle BDC")
    x2 = t.step("ax.trans", [x2, s4], "and so equals the angle ODC")
    k = t.step("I.26", [x1, x2, pick(k34, eq([seg("A", "B")], [seg("C", "D")])), A, B, O, C, D, O],
               "the triangles AOB and COD have the angles at A and C equal, the angles at B and D equal, and the sides AB, CD between them equal: so AO equals CO and BO equals DO")
    eAC = pick(k, eq([seg("A", "O")], [seg("C", "O")]))
    eBD = pick(k, eq([seg("B", "O")], [seg("D", "O")]))
    # the rhombus on the diagonal BD whose other diagonal is AC: through O at
    # right angles to BD, OA taken each way
    left = P.side(m["A"], m["B"], m["D"]) > 0
    K = free_point(t, "c.I11", [O, D, B] if left else [O, B, D], "K", "at O draw OK at right angles to BD")
    m = t.coords
    u = P.sub(m["K"], m["O"])
    r = math.dist(m["O"], m["A"]) / math.hypot(*u)
    E_at = (m["O"][0] - r * u[0], m["O"][1] - r * u[1])
    F_at = (m["O"][0] + r * u[0], m["O"][1] + r * u[1])
    circ = t.step("g.circle", [O, A], "with centre O and radius OA describe a circle")
    marks = {}
    for nm, at in (("F", F_at), ("E", E_at)):
        o = line_through(t, O, K, at)
        ends = o.value.get("seg") or o.value.get("ray")
        marks[nm] = t.step("g.mark", [circ, o, O, A] + [t.points[c] for c in ends],
                           f"mark {nm} where the circle meets the straight line through O at right angles to BD", result=pt(nm, *at))
    E, F = marks["E"], marks["F"]
    eOE = t.step("def.circle", [circ, O, A, E], "OE is drawn from the centre to the circle, so it equals OA")
    eOF = t.step("def.circle", [circ, O, A, F], "OF is drawn from the centre to the circle, so it equals OA")
    for x, y in (("E", "B"), ("E", "D"), ("F", "B"), ("F", "D")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    # the right angles at O
    rK = pick(K, eq([ang("B", "O", "K")], ["R"])) if not left else pick(K, eq([ang("D", "O", "K")], ["R"]))
    X = "B" if not left else "D"
    Y = "D" if X == "B" else "B"
    q1 = t.step("I.13", [K, O, t.points[Y], t.points[X]], f"KO stands on BD: the angles KO{Y} and KO{X} together equal two right angles")
    q1 = t.step("ax.subst", [q1, rK], f"the angle KO{X} is a right angle", out=ang(X, "O", "K"))
    rKY = t.step("ax.cancel", [q1], f"take one right angle from both: the angle KO{Y} is a right angle")
    rKO = {X: rK, Y: rKY}
    rF = {}
    for Z in "BD":
        sa = t.step("fig.same_angle", [K, O, t.points[Z], F], f"F is on OK, so the angle {Z}OF is the angle {Z}OK")
        rF[Z] = t.step("ax.trans", [sa, rKO[Z]], f"so the angle {Z}OF is a right angle")
    rE = {}
    for Z, W in (("B", "D"), ("D", "B")):
        v = t.step("I.15", [t.points[Z], t.points[W], E, F, O], f"BD and EF cut at O: the vertical angles {Z}OE and {W}OF are equal")
        rE[Z] = t.step("ax.trans", [v, rF[W]], f"so the angle {Z}OE is a right angle")
    eEF = t.step("ax.trans", [eOE, eOF], "OE and OF both equal OA, so OE equals OF")
    cOB = t.step("ax.common", [O, B], "OB is common to the triangles EOB and FOB")
    cOD = t.step("ax.common", [O, D], "OD is common to the triangles EOD and FOD")
    cOE = t.step("ax.common", [O, E], "OE is common to the triangles EOB and EOD")
    aB = t.step("ax.trans", [rE["B"], rF["B"]], "the angles BOE and BOF are right angles, so they are equal")
    aD = t.step("ax.trans", [rE["D"], rF["D"]], "the angles DOE and DOF are right angles, so they are equal")
    aE = t.step("ax.trans", [rE["B"], rE["D"]], "the angles BOE and DOE are right angles, so they are equal")
    kB = t.step("I.4", [eEF, cOB, aB], "OE, OB equal OF, OB and contain equal angles: EB equals FB, and the triangles EOB and FOB are equal")
    kD = t.step("I.4", [eEF, cOD, aD], "OE, OD equal OF, OD and contain equal angles: ED equals FD, and the triangles EOD and FOD are equal")
    kE = t.step("I.4", [eBD, cOE, aE], "OB, OE equal OD, OE and contain equal angles: EB equals ED")
    # its diagonal EF equals AC
    w = t.step("fig.seg_sum", [E, O, F], "O is on EF, so EF is made up of EO and OF")
    w = t.step("ax.subst", [w, eOE], "put OA for its equal OE", out=seg("E", "O"))
    w = t.step("ax.subst", [w, eOF], "put OA for its equal OF: EF is twice OA", out=seg("F", "O"))
    w2 = t.step("fig.seg_sum", [A, O, C], "O is on AC, so AC is made up of AO and OC")
    w2 = t.step("ax.subst", [w2, eAC], "put AO for its equal OC: AC is twice AO", out=seg("C", "O"))
    dEF = t.step("ax.trans", [w, w2], "both are twice OA: EF equals AC")
    # the triangle EBD is greater than ABD
    G, fG, _ = parallel_meet(t, A, B, D, K, O, "G", "sKO", line_reason="through A draw a straight line parallel to BD")
    t.step("g.join", [B, G], "join BG")
    t.step("g.join", [D, G], "join DG")
    k1 = t.step("I.37", [fG, B, D, A, G],
                "the triangles ABD and GBD are on the same base BD and between the same parallels BD and AG: they are equal")
    wE = t.step("fig.area_split_tri", [E, B, D, O], "O is on BD: the triangle EBD is made up of EBO and EOD")
    wB = t.step("fig.area_split_tri", [B, O, E, G], "G is on OE: the triangle BOE is made up of BOG and BGE")
    wD = t.step("fig.area_split_tri", [D, O, E, G], "G is on OE: the triangle DOE is made up of DOG and DGE")
    wG = t.step("fig.area_split_tri", [G, B, D, O], "O is on BD: the triangle GBD is made up of GBO and GOD")
    x = t.step("ax.subst", [wE, wB], "put BOG and BGE for BOE", out=tri("B", "E", "O"))
    x = t.step("ax.subst", [x, wD], "put DOG and DGE for DOE", out=tri("D", "E", "O"))
    x = t.step("ax.subst", [x, wG], "put GBD for GBO and GOD: EBD is GBD with BGE and DGE", out=tri("B", "G", "O"))
    v = t.step("ax.whole_part_sum", [x], "the whole triangle EBD is greater than its part GBD")
    v = t.step("ax.trans_unequal", [pick(v, gt([tri("B", "D", "E")], [tri("B", "D", "G")])), k1],
               "GBD equals ABD, so the triangle EBD is greater than ABD")
    # the rhombus is double EBD, the parallelogram double ABD
    hP = t.step("fig.area_split", [A, B, C, D, B, D], "the diameter BD cuts ABCD into ABD and BCD")
    hP = t.step("ax.subst", [hP, pick(k34, eq([tri("A", "B", "D")], [tri("B", "C", "D")]))],
                "put ABD for its equal BCD: the parallelogram is double ABD", out=tri("B", "C", "D"))
    hR = t.step("fig.area_split", [E, B, F, D, B, D], "the diameter BD cuts EBFD into EBD and FBD")
    wF = t.step("fig.area_split_tri", [F, B, D, O], "O is on BD: the triangle FBD is made up of FBO and FOD")
    y = t.step("ax.add", [pick(kB, eq([tri("B", "E", "O")], [tri("B", "F", "O")])), pick(kD, eq([tri("D", "E", "O")], [tri("D", "F", "O")]))],
               "add the equals: EOB and EOD together equal FOB and FOD together", side=[tri("B", "E", "O"), tri("D", "E", "O")])
    y = t.step("ax.trans", [wE, y], "EBD is EOB with EOD, which equal FOB with FOD")
    y = t.step("ax.trans", [y, wF], "which make FBD: the triangles EBD and FBD are equal")
    hR = t.step("ax.subst", [hR, y], "put EBD for its equal FBD: the rhombus is double EBD", out=tri("B", "D", "F"))
    z = t.step("ax.add_unequal", [v, v], "the doubles of unequals: twice EBD is greater than twice ABD")
    z = t.step("ax.subst", [z, hR], "put the rhombus EBFD for twice EBD", out=tri("B", "D", "E"))
    z = t.step("ax.subst", [z, hP], "put the parallelogram ABCD for twice ABD: EBFD is greater than ABCD", out=tri("A", "B", "D"))
    t.step("g.state", [pick(kB, eq([seg("B", "E")], [seg("B", "F")])), pick(kD, eq([seg("D", "E")], [seg("D", "F")])),
                       pick(kE, eq([seg("B", "E")], [seg("D", "E")])), dEF, z],
           "EBFD has its four sides equal, so it is a rhombus, and its diagonals BD and EF equal those of ABCD; and it is greater than the parallelogram ABCD")
    return g, [("triangles_on_the_diagonal", t)]
