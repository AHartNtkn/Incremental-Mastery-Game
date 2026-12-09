KIND = "construction"

# Given the base BC, the altitude UV and the sum (or difference) GL of the sides, the triangle ABC is wanted.
# M bisects BC and D is the foot of the altitude AD. For the sum, with S half the sum, the line MD is found from
# the right triangle whose hypotenuse is S and one leg half the base, then the leg cut off by the altitude; the
# rectangle cut off by the perpendiculars (a lemma) gives MD, and II.7 and II.4 (each proved from Book I as a
# lemma) with I.47 show AB and AC together equal GL. For the difference the same lemma is used the other way
# round, with S half the difference as a leg. Each place the foot can fall (within the base, beyond C) is its own
# trace, B by a letter swap; the boundary cases (isosceles for the sum, right-angled at C for either) state their
# boundary as a given. Whether the data admit a triangle is not asked and is not proved.

B0, C0 = (0.15, 0.3), (0.75, 0.3)

PLAN_SUM = (["the general construction", "the triangle isosceles", "the triangle right-angled at C"],
            "whether the square on the given sum equals the square on the base with four times the square on the altitude (the triangle "
            "sought is then isosceles, its altitude standing at the middle of the base), or with twice the rectangle contained by the sum "
            "and the altitude (it is then right-angled at an end of the base, C by a letter swap, the altitude being a side); else the general construction")
PLAN_DIFF = (["the general construction", "the triangle right-angled at C"],
             "whether the square on the given difference with twice the rectangle contained by the difference and the altitude equals the "
             "square on the base (the triangle sought is then right-angled at an end of the base, C by a letter swap, the altitude being a "
             "side); else the general construction")


def _given(apex, case):
    """Given lines: the base BC, the altitude UV and the sum (or difference) GL of the sides, read off the apex the
    data belong to."""
    h = abs(apex[1] - B0[1])
    ab, ac = math.dist(apex, B0), math.dist(apex, C0)
    s = ab + ac if case.startswith("sum") else ab - ac
    g = {"B": pt("B", *B0), "C": pt("C", *C0), "U": pt("U", 0.1, 0.12), "V": pt("V", 0.1 + h, 0.12),
         "G": pt("G", 0.1, 0.04), "L": pt("L", 0.1 + s, 0.04)}
    g.update(segs("BC", "UV", "GL"))
    return g


def _circle_line(m, c, r, a, q):
    """Where the circle about c with radius r meets the ray from a through q."""
    A_, Q_, C_ = m[a], m[q], m[c]
    d = (Q_[0] - A_[0], Q_[1] - A_[1])
    L = math.hypot(*d)
    d = (d[0] / L, d[1] / L)
    w = (A_[0] - C_[0], A_[1] - C_[1])
    b = d[0] * w[0] + d[1] * w[1]
    k = -b + math.sqrt(b * b - (w[0] ** 2 + w[1] ** 2 - r * r))
    return (A_[0] + k * d[0], A_[1] + k * d[1])


def _right_from(t, X, V, W, Y, rX, reason):
    """rX: the angle X V W is right, Y on VW (on the ray from V through W): the angle X V Y is right."""
    x, v, w, y = (r.value["pt"] for r in (X, V, W, Y))
    s = t.step("fig.same_angle", [W, V, X, Y], f"{y} is on {v}{w}, so the angle {x}{v}{w} is the angle {x}{v}{y}")
    return t.step("ax.trans", [rX, s], reason)


def _sum_general(apex, case):
    within = case == "sum_within"
    g = _given(apex, case)
    t, (B, C, U, V, G, L) = setup(g, *"BCUVGL")
    m = t.coords
    t.plan(PLAN_SUM[0], "the general construction", PLAN_SUM[1],
           "the square on the sum GL equals the square on the base neither with four times the square on the altitude nor with twice "
           "the rectangle GL, UV: the general construction")
    M = t.tool("c.I10", [B, C], "M", "bisect the base BC at M")
    O = t.tool("c.I10", [G, L], "O", "bisect the sum GL at O: GO and OL are each half the sum")
    E = t.tool("c.I2", [M, O, L], "E", "at the point M place a straight line ME equal to OL, half the sum")
    kE = t.step("g.circle", [M, E], "with centre M and distance ME describe a circle")
    r = math.dist(m["M"], m["E"])
    up = P.WANT["c.I11"]([C.value, M.value, C.value], "T")[0]
    p0 = _circle_line({**m, "T": up}, "M", r, "C", "T")
    T = free_point(t, "c.I11", [C, M, C], "T", "at C draw CT at right angles to the base", avoid=[p0], past=[p0])
    sCT = t.step("g.join", [C, T], "join CT")
    P_ = t.step("g.mark", [kE, sCT, M, E, C, T], "mark P, where CT cuts the circle: MP is half the sum",
                result=pt("P", *p0))
    rayMP = t.produce(M, P_, "produce MP beyond P")
    H = t.tool("c.I3", [rayMP, M, P_, U, V], "H", "from MP produced cut off PH equal to the altitude UV")
    K = free_point(t, "c.I11", [H, P_, M], "K", "at H draw HK at right angles to MH, on the side of C")
    sHK = t.step("g.join", [H, K], "join HK")
    kP = t.step("g.circle", [P_, C], "with centre P and distance PC describe a circle")
    Z = t.step("g.mark", [sHK, kP, H, K, P_, C], "mark Z, where HK cuts this circle",
               result=pt("Z", *_circle_line(m, "P", math.dist(m["P"], m["C"]), "H", "K")))
    D, pZD, _ = parallel_to_meet(t, Z, P_, M, B, C, "through Z draw a straight line parallel to PM", name="D")
    a0 = (m["D"][0], m["D"][1] + math.dist(m["U"], m["V"]))
    X = free_point(t, "c.I11", [D, B, C], "X", "at D draw DX at right angles to the base", avoid=[a0], past=[a0])
    sDX = t.step("g.join", [D, X], "join DX")
    Q = t.tool("c.I2", [D, U, V], "Q", "at the point D place a straight line DQ equal to the altitude UV")
    kQ = t.step("g.circle", [D, Q], "with centre D and distance DQ describe a circle")
    A = t.step("g.mark", [sDX, kQ, D, X, D, Q], "mark A, where DX cuts this circle", result=pt("A", *a0))
    t.step("g.join", [A, B], "join AB")
    t.step("g.join", [A, C], "join AC: ABC is the triangle sought")
    one = lambda r: pick(r, P.facts_of(r.value)[0])
    # the proof: Y the foot of the perpendicular from D on MP, J on PM produced with MJ equal to MY
    Y = t.tool("c.I12", [D, M, P_], "Y", "from D let fall a perpendicular on MP, with its foot Y")
    rayPM = t.produce(P_, M, "produce PM beyond M")
    J = t.tool("c.I3", [rayPM, P_, M, M, Y], "J", "from PM produced cut off MJ equal to MY: PJ is PM and MY together, PY is PM less MY")
    k3 = squares_on_whole_and_part(t, P_, Y, M, "PM is cut at Y: the squares on PM, MY together equal twice the rectangle PM, MY with the square on PY")
    t.step("g.join", [D, Y], "join DY")
    S = P.sq
    # the right angles the construction made
    rMCP = _right_from(t, M, C, T, P_, one(T), "P is on CT: the angle MCP is a right angle")
    rPHZ = _right_from(t, P_, H, K, Z, one(K), "Z is on HK: the angle PHZ is a right angle")
    rDYM = one(Y)
    rADB = _right_from(t, B, D, X, A, one(X), "A is on DX: the angle BDA is a right angle")
    eAD = t.step("def.circle", [kQ, D, Q, A], "A is on the circle with centre D through Q: DA equals DQ")
    eAD = t.step("ax.trans", [eAD, one(Q)], "and DQ equals UV: DA equals the altitude UV")
    if within:
        a = t.step("I.13", [A, D, B, C], "AD stands on BC: the angles ADB, ADC together equal two right angles")
        a = t.step("ax.subst", [a, rADB], "the angle ADB is a right angle", out=ang("A", "D", "B"))
        rADC = t.step("ax.cancel", [a], "take one right angle from both: the angle ADC is a right angle")
    else:
        rADC = _right_from(t, A, D, B, C, rADB, "C is on DB: the angle ADC is a right angle")
    # ZHYD is a parallelogram: HZ equals YD
    a = t.step("I.13", [D, Y, M, P_], "DY stands on MP: the angles DYM, DYP together equal two right angles")
    a = t.step("ax.subst", [a, rDYM], "the angle DYM is a right angle", out=ang("D", "Y", "M"))
    rDYP = t.step("ax.cancel", [a], "take one right angle from both: the angle DYP is a right angle")
    rHYD = _right_from(t, D, Y, P_, H, rDYP, "H is on YP produced: the angle HYD is a right angle")
    rZHY = _right_from(t, Z, H, P_, Y, rPHZ, "Y is on HP: the angle ZHY is a right angle")
    a = t.step("ax.add", [rZHY, rHYD], "the interior angles ZHY, HYD together equal two right angles", side=["R", "R"])
    pHZ = t.step("I.28", [a, H, Z, Y, D, H, Y], "so HZ is parallel to YD")
    pg = t.step("def.parallelogram_from", [Z, H, Y, D, pHZ, pZD], "ZHYD has its opposite sides parallel: it is a parallelogram")
    i34 = t.step("I.34", [pg], "the opposite sides of the parallelogram ZHYD are equal")
    eHZ = conclusion_naming(i34, seg("H", "Z"))
    # the square on MP with the square on MY is the squares on MC, MD and the altitude
    x = t.step("I.47", [rMCP], "the triangle MCP is right-angled at C: the square on MP equals the squares on MC, CP")
    c1 = t.step("def.circle", [kP, P_, C, Z], "Z is on the circle with centre P through C: PZ equals PC")
    c1 = t.step("lem.sq_of_equal", [c1], "so the squares on PC, PZ are equal")
    x = t.step("ax.subst", [x, c1], "put the square on PZ for the square on PC", out=S("C", "P"))
    c2 = t.step("I.47", [rPHZ], "the triangle PHZ is right-angled at H: the square on PZ equals the squares on PH, HZ")
    x = t.step("ax.subst", [x, c2], "put the squares on PH, HZ for the square on PZ", out=S("P", "Z"))
    c3 = t.step("lem.sq_of_equal", [eHZ], "HZ equals YD, so the squares on them are equal")
    x = t.step("ax.subst", [x, c3], "put the square on DY for the square on HZ", out=S("H", "Z"))
    eh = t.step("ax.trans", [one(H), eAD], "PH and DA each equal the altitude UV: PH equals DA")
    c4 = t.step("lem.sq_of_equal", [eh], "so the squares on PH, DA are equal")
    x = t.step("ax.subst", [x, c4], "put the square on AD for the square on PH", out=S("H", "P"))
    c5 = t.step("ax.common_square", [M, Y], "the square on MY is common")
    x = t.step("ax.add", [x, c5], "add the square on MY to each",
               result=eq([S("M", "P"), S("M", "Y")], [S("C", "M"), S("A", "D"), S("D", "Y"), S("M", "Y")]))
    c6 = t.step("I.47", [rDYM], "the triangle DYM is right-angled at Y: the square on DM equals the squares on DY, YM")
    k1 = t.step("ax.subst", [x, c6], "put the square on DM for the squares on DY, YM: the squares on MP, MY together equal the squares on MC, AD, DM",
                out=S("D", "Y"))
    # the rectangles MD, MC and MP, MY are equal
    sqP = square_out(t, "M", "P", "D")
    sqD = square_out(t, "M", "D", "P")
    k2 = rectangles_cut_off_by_perpendiculars(t, M, P_, D, C, Y, rMCP, rDYM, sqP, sqD,
                                              "the perpendiculars PC, DY cut off at M the rectangles MD, MC and MP, MY: they are equal")
    # AC equals PY
    x = t.step("ax.trans", [k3, k1], "so twice the rectangle PM, MY with the square on PY equals the squares on MC, AD, DM")
    if within:
        k4 = squares_on_whole_and_part(t, C, D, M, "MC is cut at D: the squares on CM, MD together equal twice the rectangle CM, MD with the square on CD")
    else:
        k4 = squares_on_whole_and_part(t, D, C, M, "MD is cut at C: the squares on DM, MC together equal twice the rectangle DM, MC with the square on CD")
    y = t.step("ax.add", [k4, t.step("ax.common_square", [A, D], "the square on AD is common")], "add the square on AD to each",
               result=eq([S("C", "M"), S("D", "M"), S("A", "D")], [P.rect("C", "M", "D", "M"), P.rect("C", "M", "D", "M"), S("C", "D"), S("A", "D")]))
    c7 = t.step("I.47", [rADC], "the triangle ADC is right-angled at D: the square on AC equals the squares on AD, DC")
    y = t.step("ax.subst", [y, c7], "put the square on AC for the squares on AD, DC", out=S("C", "D"))
    x = t.step("ax.trans", [x, y], "so twice the rectangle PM, MY with the square on PY equals twice the rectangle CM, MD with the square on AC")
    k2d = t.step("ax.doubles", [k2], "doubles of equals: twice the rectangle MD, MC equals twice the rectangle MP, MY")
    x = t.step("ax.subst", [x, k2d], "put twice the rectangle MP, MY for twice the rectangle CM, MD",
               out=P.rect("C", "M", "D", "M"))
    x = t.step("ax.cancel", [x], "take twice the rectangle MP, MY from both: the square on PY equals the square on AC")
    eAC = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: PY equals AC")
    # AB equals PJ
    eJ = one(J)
    half = one(M)
    k5 = square_on_line_cut(t, P_, M, J, "PJ is cut at M: the square on PJ equals the squares on PM, MJ with twice the rectangle PM, MJ")
    x = t.step("ax.subst", [k5, t.step("lem.sq_of_equal", [eJ], "MJ equals MY, so the squares on them are equal")],
               "put the square on MY for the square on MJ", out=S("J", "M"))
    r1 = rectangles_contained_by_equal_straight_lines_equal(t, P_, M, M, J, None, eJ, "MJ equals MY: the rectangle PM, MJ equals the rectangle PM, MY")
    x = t.step("ax.subst", [x, t.step("ax.doubles", [r1], "and their doubles are equal")],
               "put twice the rectangle PM, MY for twice the rectangle PM, MJ", out=P.rect("P", "M", "M", "J"))
    x = t.step("ax.subst", [x, k1], "put the squares on MC, AD, DM for the squares on MP, MY", out=S("M", "P"))
    x = t.step("ax.subst", [x, k2d], "put twice the rectangle MD, MC for twice the rectangle MP, MY", out=P.rect("M", "P", "M", "Y"))
    k6 = square_on_line_cut(t, B, M, D, "BD is cut at M: the square on BD equals the squares on BM, MD with twice the rectangle BM, MD")
    r2 = rectangles_contained_by_equal_straight_lines_equal(t, B, M, M, D, half, None, "BM equals MC: the rectangle BM, MD equals the rectangle CM, MD")
    y = t.step("ax.subst", [k6, t.step("ax.doubles", [r2], "and their doubles are equal")],
               "put twice the rectangle CM, MD for twice the rectangle BM, MD", out=P.rect("B", "M", "M", "D"))
    y = t.step("ax.subst", [y, t.step("lem.sq_of_equal", [half], "BM equals MC, so the squares on them are equal")],
               "put the square on MC for the square on BM", out=S("B", "M"))
    c8 = t.step("I.47", [rADB], "the triangle ADB is right-angled at D: the square on AB equals the squares on AD, DB")
    z = t.step("ax.subst", [c8, y], "put the squares on MC, MD with twice the rectangle CM, MD for the square on BD", out=S("B", "D"))
    x = t.step("ax.trans", [x, z], "so the square on PJ equals the square on AB")
    eAB = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: PJ equals AB")
    # AB, AC together equal the sum
    x = t.step("ax.add", [eAB, eAC], "so AB, AC together equal PJ, PY together",
               result=eq([seg("A", "B"), seg("A", "C")], [seg("J", "P"), seg("P", "Y")]))
    y = t.step("fig.seg_sum", [P_, M, J], "M is on PJ: PJ is PM and MJ together")
    x = t.step("ax.subst", [x, y], "put PM, MJ for PJ", out=seg("J", "P"))
    x = t.step("ax.subst", [x, eJ], "MJ equals MY", out=seg("J", "M"))
    y = t.step("fig.seg_sum", [M, Y, P_], "Y is on MP: MP is MY and YP together")
    x = t.step("ax.subst", [x, y], "MY and YP together are MP: so AB, AC together are twice MP", out=seg("M", "Y"))
    y = t.step("def.circle", [kE, M, E, P_], "P is on the circle with centre M through E: MP equals ME")
    y = t.step("ax.trans", [y, one(E)], "and ME equals OL: MP equals OL")
    x = t.step("ax.subst", [x, y], "put OL for MP", out=seg("M", "P"))
    x = t.step("ax.subst", [x, y], "put OL for MP in its other place", out=seg("M", "P"))
    y = t.step("fig.seg_sum", [G, O, L], "O is on GL: GL is GO and OL together")
    y = t.step("ax.subst", [y, one(O)], "GO equals OL: GL is twice OL", out=seg("G", "O"))
    t.step("ax.trans", [x, y], "so AB, AC together equal GL, the given sum")
    g["goal"] = [eq([seg("A", "B"), seg("A", "C")], [seg("G", "L")]), eq([ang("A", "D", "B")], ["R"]),
                 eq([seg("A", "D")], [seg("U", "V")])]
    return g, t


def _circles(m, c1, r1, c2, r2, up=True):
    """Where the circle about c1 with radius r1 meets the circle about c2 with radius r2, on the upper side."""
    p, q = m[c1], m[c2]
    d = math.dist(p, q)
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    y = math.sqrt(max(r1 * r1 - x * x, 0.0))
    e = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    two = [(p[0] + x * e[0] - k * y * e[1], p[1] + x * e[1] + k * y * e[0]) for k in (1, -1)]
    return max(two, key=lambda z: z[1]) if up else min(two, key=lambda z: z[1])


def _difference_general(apex, case):
    within = case == "difference_within"
    g = _given(apex, case)
    t, (B, C, U, V, G, L) = setup(g, *"BCUVGL")
    m = t.coords
    one = lambda r: pick(r, P.facts_of(r.value)[0])
    S = P.sq
    t.plan(PLAN_DIFF[0], "the general construction", PLAN_DIFF[1],
           "the square on the difference GL with twice the rectangle GL, UV does not equal the square on the base: the general construction")
    M = t.tool("c.I10", [B, C], "M", "bisect the base BC at M")
    N = t.tool("c.I10", [M, C], "N", "bisect MC at N")
    kN = t.step("g.circle", [N, M], "with centre N and distance NM describe a circle: it passes through C")
    O = t.tool("c.I10", [G, L], "O", "bisect the difference GL at O: GO and OL are each half the difference")
    E = t.tool("c.I2", [M, O, L], "E", "at the point M place a straight line ME equal to OL, half the difference")
    kE = t.step("g.circle", [M, E], "with centre M and distance ME describe a circle")
    F = t.step("g.mark", [kN, kE, N, M, M, E], "mark F, where the two circles cut one another above the base",
               result=pt("F", *_circles(m, "N", math.dist(m["N"], m["M"]), "M", math.dist(m["M"], m["E"]))),
               free="either point where the circles cut: the same construction on the other side of the base")
    rayMF = t.produce(M, F, "produce MF beyond F")
    W = t.tool("c.I3", [rayMF, M, F, U, V], "W", "from MF produced cut off FW equal to the altitude UV")
    t.step("g.join", [C, W], "join CW")
    r = math.dist(m["C"], m["W"])
    up = P.WANT["c.I11"]([C.value, M.value, C.value], "T")[0]
    k0 = _circle_line({**m, "T": up}, "C", r, "C", "T")
    T = free_point(t, "c.I11", [C, M, C], "T", "at C draw CT at right angles to the base", avoid=[k0], past=[k0])
    sCT = t.step("g.join", [C, T], "join CT")
    kC = t.step("g.circle", [C, W], "with centre C and distance CW describe a circle")
    K = t.step("g.mark", [sCT, kC, C, T, C, W], "mark K, where CT cuts this circle", result=pt("K", *k0))
    # the parallel through K is drawn towards MF: back over the base where the perpendicular from Q will fall within
    # it, onwards where beyond C
    Q, pKQ, _ = parallel_to_meet(t, K, *((C, B) if within else (B, C)), M, F,
                                 "through K draw a straight line parallel to the base, towards MF", name="Q")
    D, pQD, _ = parallel_to_meet(t, Q, K, C, B, C, "through Q draw a straight line parallel to KC", name="D")
    a0 = (m["D"][0], m["D"][1] - math.dist(m["U"], m["V"]))
    lQD = line_through(t, Q, D, a0)
    X = t.tool("c.I2", [D, U, V], "X", "at the point D place a straight line DX equal to the altitude UV")
    kX = t.step("g.circle", [D, X], "with centre D and distance DX describe a circle")
    ends = [t.points[k] for k in (lQD.value.get("seg") or lQD.value.get("ray"))]
    A = t.step("g.mark", [lQD, kX] + ends + [D, X], "mark A, where QD produced across the base cuts this circle", result=pt("A", *a0))
    t.step("g.join", [A, B], "join AB")
    t.step("g.join", [A, C], "join AC: ABC is the triangle sought")
    # the proof: J on QM produced with MJ equal to MF
    rayFM = t.produce(F, M, "produce FM beyond M")
    J = t.tool("c.I3", [rayFM, F, M, M, F], "J", "from QM produced cut off MJ equal to MF: QJ is QM and MF together, QF is QM less MF")
    k3 = squares_on_whole_and_part(t, Q, F, M, "QM is cut at F: the squares on QM, MF together equal twice the rectangle QM, MF with the square on QF")
    t.step("g.join", [F, C], "join FC")
    onC = t.step("def.circle", [kN, N, M, C, one(N)], "NC equals NM: C is on the circle with centre N through M")
    rMFC = angle_in_semicircle_right(t, kN, N, M, C, F, "F is on the circle on the diameter MC: the angle MFC is a right angle",
                                     ons={"C": onC})
    a = t.step("I.13", [C, F, M, W], "CF stands on the straight line MW: the angles CFM, CFW together equal two right angles")
    a = t.step("ax.subst", [a, rMFC], "the angle CFM is a right angle", out=ang("C", "F", "M"))
    rCFW = t.step("ax.cancel", [a], "take one right angle from both: the angle CFW is a right angle")
    # QDCK is a parallelogram, right-angled at C
    rMCK = _right_from(t, M, C, T, K, one(T), "K is on CT: the angle MCK is a right angle")
    pg = t.step("def.parallelogram_from", [Q, D, C, K, pQD, pKQ], "QD is parallel to KC and QK to DC: QDCK is a parallelogram")
    i34 = t.step("I.34", [pg], "the opposite sides of the parallelogram QDCK are equal")
    eQD = conclusion_naming(i34, seg("D", "Q"))
    if within:
        a = t.step("I.29.ext", [pQD, D, Q, C, K, D, C, M],
                   "MC falls on the parallels DQ, CK: the exterior angle MDQ equals the interior opposite angle DCK")
        a = t.step("ax.trans", [a, t.step("fig.same_angle", [M, C, K, D], "D is on CM, so the angle MCK is the angle DCK")],
                   "which is the angle MCK")
        rQDM = t.step("ax.trans", [a, rMCK], "so the angle MDQ is a right angle")
    else:
        a = t.step("I.29.ext", [pQD, C, K, D, Q, C, D, M],
                   "MD falls on the parallels CK, DQ: the exterior angle MCK equals the interior opposite angle CDQ")
        a = t.step("ax.trans", [rMCK, a], "so the angle CDQ is a right angle")
        rQDM = _right_from(t, Q, D, C, M, a, "M is on DC: the angle QDM is a right angle")
    a = t.step("I.13", [B, D, Q, A], "BD stands on the straight line QA: the angles BDQ, BDA together equal two right angles")
    a = t.step("ax.subst", [a, _right_from(t, Q, D, M, B, rQDM, "B is on DM: the angle QDB is a right angle")],
               "the angle BDQ is a right angle", out=ang("B", "D", "Q"))
    rADB = t.step("ax.cancel", [a], "take one right angle from both: the angle ADB is a right angle")
    if within:
        a = t.step("I.13", [A, D, B, C], "AD stands on BC: the angles ADB, ADC together equal two right angles")
        a = t.step("ax.subst", [a, rADB], "the angle ADB is a right angle", out=ang("A", "D", "B"))
        rADC = t.step("ax.cancel", [a], "take one right angle from both: the angle ADC is a right angle")
    else:
        rADC = _right_from(t, A, D, B, C, rADB, "C is on DB: the angle ADC is a right angle")
    eAD = t.step("def.circle", [kX, D, X, A], "A is on the circle with centre D through X: DA equals DX")
    eAD = t.step("ax.trans", [eAD, one(X)], "and DX equals UV: DA equals the altitude UV")
    # the squares on QM, MF together equal the squares on MC, MD and the altitude
    x = t.step("I.47", [rQDM], "the triangle QDM is right-angled at D: the square on QM equals the squares on QD, DM")
    y = t.step("ax.trans", [eQD, t.step("def.circle", [kC, C, W, K], "K is on the circle with centre C through W: CK equals CW")],
               "QD equals CK, which equals CW")
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [y], "so the squares on QD, CW are equal")], "put the square on CW for the square on QD",
               out=S("D", "Q"))
    x = t.step("ax.subst", [x, t.step("I.47", [rCFW], "the triangle CFW is right-angled at F: the square on CW equals the squares on CF, FW")],
               "put the squares on CF, FW for the square on CW", out=S("C", "W"))
    y = t.step("ax.trans", [one(W), eAD], "FW and DA each equal the altitude UV: FW equals DA")
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [y], "so the squares on FW, DA are equal")], "put the square on AD for the square on FW",
               out=S("F", "W"))
    x = t.step("ax.add", [x, t.step("ax.common_square", [M, F], "the square on MF is common")], "add the square on MF to each",
               result=eq([S("M", "Q"), S("F", "M")], [S("D", "M"), S("C", "F"), S("A", "D"), S("F", "M")]))
    k1 = t.step("ax.subst", [x, t.step("I.47", [rMFC], "the triangle MFC is right-angled at F: the square on MC equals the squares on MF, FC")],
                "put the square on MC for the squares on MF, FC: the squares on QM, MF together equal the squares on MC, AD, DM", out=S("C", "F"))
    # the rectangles QM, MF and MC, MD are equal
    sqC = square_out(t, "M", "C", "Q")
    sqQ = square_out(t, "M", "Q", "C")
    k2 = rectangles_cut_off_by_perpendiculars(t, M, C, Q, F, D, rMFC, rQDM, sqC, sqQ,
                                              "the perpendiculars CF, QD cut off at M the rectangles MQ, MF and MC, MD: they are equal")
    k2d = t.step("ax.doubles", [k2], "doubles of equals: twice the rectangle MQ, MF equals twice the rectangle MC, MD")
    # AC equals QF
    x = t.step("ax.trans", [k3, k1], "so twice the rectangle QM, MF with the square on QF equals the squares on MC, AD, DM")
    if within:
        k4 = squares_on_whole_and_part(t, C, D, M, "MC is cut at D: the squares on CM, MD together equal twice the rectangle CM, MD with the square on CD")
    else:
        k4 = squares_on_whole_and_part(t, D, C, M, "MD is cut at C: the squares on DM, MC together equal twice the rectangle DM, MC with the square on CD")
    y = t.step("ax.add", [k4, t.step("ax.common_square", [A, D], "the square on AD is common")], "add the square on AD to each",
               result=eq([S("C", "M"), S("D", "M"), S("A", "D")], [P.rect("C", "M", "D", "M"), P.rect("C", "M", "D", "M"), S("C", "D"), S("A", "D")]))
    c7 = t.step("I.47", [rADC], "the triangle ADC is right-angled at D: the square on AC equals the squares on AD, DC")
    y = t.step("ax.subst", [y, c7], "put the square on AC for the squares on AD, DC", out=S("C", "D"))
    x = t.step("ax.trans", [x, y], "so twice the rectangle QM, MF with the square on QF equals twice the rectangle CM, MD with the square on AC")
    x = t.step("ax.subst", [x, k2d], "put twice the rectangle QM, MF for twice the rectangle CM, MD", out=P.rect("C", "M", "D", "M"))
    x = t.step("ax.cancel", [x], "take twice the rectangle QM, MF from both: the square on QF equals the square on AC")
    eAC = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: QF equals AC")
    # AB equals QJ
    eJ = one(J)
    half = one(M)
    k5 = square_on_line_cut(t, Q, M, J, "QJ is cut at M: the square on QJ equals the squares on QM, MJ with twice the rectangle QM, MJ")
    x = t.step("ax.subst", [k5, t.step("lem.sq_of_equal", [eJ], "MJ equals MF, so the squares on them are equal")],
               "put the square on MF for the square on MJ", out=S("J", "M"))
    r1 = rectangles_contained_by_equal_straight_lines_equal(t, Q, M, M, J, None, eJ, "MJ equals MF: the rectangle QM, MJ equals the rectangle QM, MF")
    x = t.step("ax.subst", [x, t.step("ax.doubles", [r1], "and their doubles are equal")],
               "put twice the rectangle QM, MF for twice the rectangle QM, MJ", out=P.rect("Q", "M", "M", "J"))
    x = t.step("ax.subst", [x, k1], "put the squares on MC, AD, DM for the squares on QM, MF", out=S("M", "Q"))
    x = t.step("ax.subst", [x, k2d], "put twice the rectangle MC, MD for twice the rectangle QM, MF", out=P.rect("M", "Q", "M", "F"))
    k6 = square_on_line_cut(t, B, M, D, "BD is cut at M: the square on BD equals the squares on BM, MD with twice the rectangle BM, MD")
    r2 = rectangles_contained_by_equal_straight_lines_equal(t, B, M, M, D, half, None, "BM equals MC: the rectangle BM, MD equals the rectangle CM, MD")
    y = t.step("ax.subst", [k6, t.step("ax.doubles", [r2], "and their doubles are equal")],
               "put twice the rectangle CM, MD for twice the rectangle BM, MD", out=P.rect("B", "M", "M", "D"))
    y = t.step("ax.subst", [y, t.step("lem.sq_of_equal", [half], "BM equals MC, so the squares on them are equal")],
               "put the square on MC for the square on BM", out=S("B", "M"))
    c8 = t.step("I.47", [rADB], "the triangle ADB is right-angled at D: the square on AB equals the squares on AD, DB")
    z = t.step("ax.subst", [c8, y], "put the squares on MC, MD with twice the rectangle CM, MD for the square on BD", out=S("B", "D"))
    x = t.step("ax.trans", [x, z], "so the square on QJ equals the square on AB")
    eAB = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: QJ equals AB")
    # AB exceeds AC by the difference
    y = t.step("fig.seg_sum", [Q, M, J], "M is on QJ: QJ is QM and MJ together")
    x = t.step("ax.trans", [eAB, y], "so AB is QM and MJ together")
    y = t.step("fig.seg_sum", [Q, F, M], "F is on QM: QM is QF and FM together")
    x = t.step("ax.subst", [x, y], "put QF, FM for QM", out=seg("M", "Q"))
    x = t.step("ax.subst", [x, eAC], "QF equals AC", out=seg("F", "Q"))
    x = t.step("ax.subst", [x, eJ], "MJ equals MF", out=seg("J", "M"))
    y = t.step("def.circle", [kE, M, E, F], "F is on the circle with centre M through E: MF equals ME")
    y = t.step("ax.trans", [y, one(E)], "and ME equals OL: MF equals OL")
    x = t.step("ax.subst", [x, y], "put OL for MF", out=seg("F", "M"))
    x = t.step("ax.subst", [x, y], "put OL for FM in its other place", out=seg("F", "M"))
    y = t.step("fig.seg_sum", [G, O, L], "O is on GL: GL is GO and OL together")
    y = t.step("ax.subst", [y, one(O)], "GO equals OL: GL is twice OL", out=seg("G", "O"))
    t.step("ax.subst", [x, y], "so AB equals AC and GL together: AB exceeds AC by GL, the given difference", out=seg("L", "O"))
    g["goal"] = [eq([seg("A", "B")], [seg("A", "C"), seg("G", "L")]), eq([ang("A", "D", "B")], ["R"]),
                 eq([seg("A", "D")], [seg("U", "V")])]
    t.goal = g["goal"]
    return g, t


def _sum_isosceles():
    """The square on the sum equal to the square on the base with four times the square on the altitude: the sum is
    the side opposite the right angle of the right-angled triangle on the base whose other side is twice the
    altitude, and the middle point of that side is the vertex sought."""
    apex = (0.45, 0.66)
    g = _given(apex, "sum")
    g["h1"] = eq([P.sq("G", "L")], [P.sq("B", "C")] + [P.sq("U", "V")] * 4)
    t, (B, C, U, V, G, L) = setup(g, *"BCUVGL")
    one = lambda r: pick(r, P.facts_of(r.value)[0])
    S = P.sq
    t.plan(PLAN_SUM[0], "the triangle isosceles", PLAN_SUM[1],
           "the square on the sum GL equals the square on the base with four times the square on the altitude: the triangle sought is "
           "isosceles, its altitude standing at the middle of the base")
    m = t.coords
    rayUV = t.produce(U, V, "produce UV beyond V")
    kV = t.step("g.circle", [V, U], "with centre V and distance VU describe a circle")
    Y = t.step("g.mark", [rayUV, kV, U, V, V, U], "mark Y, where UV produced meets it: UY is twice the altitude",
               result=pt("Y", 2 * m["V"][0] - m["U"][0], 2 * m["V"][1] - m["U"][1]))
    eVY = t.step("def.circle", [kV, V, U, Y], "Y is on the circle with centre V through U: VY equals VU")
    X = free_point(t, "c.I11", [B, C, B], "X", "at B draw BX at right angles to the base")
    rayXB = t.produce(X, B, "produce XB beyond B, across the base")
    K = t.tool("c.I3", [rayXB, X, B, U, Y], "K", "from XB produced cut off BK equal to UY")
    t.step("g.join", [C, K], "join CK")
    M = t.tool("c.I10", [B, C], "M", "bisect the base BC at M")
    A = t.tool("c.I10", [C, K], "A", "bisect CK at A")
    t.step("g.join", [A, B], "join AB: ABC is the triangle sought, AM its altitude")
    # CK equals the sum
    a = t.step("I.13", [C, B, X, K], "CB stands on the straight line XK: the angles CBX, CBK together equal two right angles")
    a = t.step("ax.subst", [a, one(X)], "the angle CBX is a right angle", out=ang("C", "B", "X"))
    rCBK = t.step("ax.cancel", [a], "take one right angle from both: the angle CBK is a right angle")
    x = t.step("I.47", [rCBK], "the triangle CBK is right-angled at B: the square on CK equals the squares on CB, BK")
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [one(K)], "BK equals UY, so the squares on them are equal")],
               "put the square on UY for the square on BK", out=S("B", "K"))
    y = square_on_line_four_times_square_on_half(t, U, Y, V, eVY, "V bisects UY: the square on UY is four times the square on UV")
    x = t.step("ax.subst", [x, y], "put four times the square on UV for the square on UY", out=S("U", "Y"))
    x = t.step("ax.trans", [x, t.g("h1")], "so the square on CK equals the square on GL")
    eCK = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: CK equals GL")
    # AM is the altitude
    pMA, hBK = line_joining_middles_of_two_sides_parallel_and_half(
        t, C, B, K, M, A, pick(M, P.facts_of(M.value)[0]), one(A),
        "M and A are the middle points of CB and CK: MA is parallel to BK and half of it")
    y = t.step("fig.seg_sum", [U, V, Y], "V is on UY: UY is UV and VY together")
    y = t.step("ax.subst", [y, eVY], "VY equals UV: UY is twice UV", out=seg("V", "Y"))
    y = t.step("ax.trans", [one(K), y], "so BK is twice UV")
    y = t.step("ax.trans", [hBK, y], "and BK is twice MA: twice MA equals twice UV")
    eAM = t.step("ax.halves", [y], "halves of equals are equal: MA equals the altitude UV")
    a = t.step("I.29.ext", [pMA, M, A, B, K, M, B, C],
               "CB falls on the parallels MA, BK: the exterior angle CMA equals the interior opposite angle MBK")
    a = t.step("ax.trans", [a, t.step("fig.same_angle", [C, B, K, M], "M is on BC, so the angle CBK is the angle MBK")],
               "which is the angle CBK")
    rAMC = t.step("ax.trans", [a, rCBK], "so the angle AMC is a right angle")
    a = t.step("I.13", [A, M, B, C], "AM stands on BC: the angles AMB, AMC together equal two right angles")
    a = t.step("ax.subst", [a, rAMC], "the angle AMC is a right angle", out=ang("A", "M", "C"))
    rAMB = t.step("ax.cancel", [a], "take one right angle from both: the angle AMB is a right angle")
    # AB equals AC, and the two together equal CK
    e = t.step("ax.trans", [rAMB, rAMC], "the angles AMB, AMC are both right angles: they are equal")
    k = t.step("I.4", [one(M), t.step("ax.common", [A, M], "AM is common to the triangles AMB, AMC"), e],
               "BM, MA equal CM, MA and contain equal angles: the triangles AMB, AMC are equal in every respect")
    eAB = pick(k, eq([seg("A", "B")], [seg("A", "C")]))
    x = t.step("fig.seg_sum", [C, A, K], "A is on CK: CK is CA and AK together")
    x = t.step("ax.subst", [x, one(A)], "AK equals CA", out=seg("A", "K"))
    x = t.step("ax.subst", [x, eAB], "and CA equals AB: CK is AB and AC together", out=seg("A", "C"))
    t.step("ax.trans", [x, eCK], "and CK equals GL: AB, AC together equal GL, the given sum")
    t.goal = [eq([seg("A", "B"), seg("A", "C")], [seg("G", "L")]), eq([ang("A", "M", "B")], ["R"]),
              eq([seg("A", "M")], [seg("U", "V")])]
    return g, t


def _right_at_C(case):
    """The angle at C right: the altitude is the side CA."""
    sum_ = case == "sum"
    apex = (0.75, 0.66)
    g = _given(apex, case)
    if sum_:
        g["h1"] = eq([P.sq("G", "L")], [P.sq("B", "C"), P.rect("G", "L", "U", "V"), P.rect("G", "L", "U", "V")])
    else:
        g["h1"] = eq([P.sq("G", "L"), P.rect("G", "L", "U", "V"), P.rect("G", "L", "U", "V")], [P.sq("B", "C")])
    t, (B, C, U, V, G, L) = setup(g, *"BCUVGL")
    m = t.coords
    one = lambda r: pick(r, P.facts_of(r.value)[0])
    S = P.sq
    if sum_:
        t.plan(PLAN_SUM[0], "the triangle right-angled at C", PLAN_SUM[1],
               "the square on the sum GL equals the square on the base with twice the rectangle GL, UV: the triangle sought is right-angled at C, the altitude being the side CA")
    else:
        t.plan(PLAN_DIFF[0], "the triangle right-angled at C", PLAN_DIFF[1],
               "the square on the difference GL with twice the rectangle GL, UV equals the square on the base: the triangle sought is right-angled at C, the altitude being the side CA")
    X = free_point(t, "c.I11", [C, B, C], "X", "at C draw CX at right angles to the base")
    rayXC = t.produce(X, C, "produce XC beyond C, across the base")
    A = t.tool("c.I3", [rayXC, X, C, U, V], "A", "from XC produced cut off CA equal to the altitude UV")
    t.step("g.join", [A, B], "join AB: ABC is the triangle sought")
    a = t.step("I.13", [B, C, X, A], "BC stands on the straight line XA: the angles BCX, BCA together equal two right angles")
    a = t.step("ax.subst", [a, one(X)], "the angle BCX is a right angle", out=ang("B", "C", "X"))
    rACB = t.step("ax.cancel", [a], "take one right angle from both: the angle ACB is a right angle")
    c1 = t.step("I.47", [rACB], "the triangle ACB is right-angled at C: the square on AB equals the squares on AC, CB")
    eCA = one(A)
    if sum_:
        Y = t.tool("c.I2", [L, U, V], "Y", "at the point L place a straight line LY equal to the altitude UV")
        kY = t.step("g.circle", [L, Y], "with centre L and distance LY describe a circle")
        W = t.step("g.mark", [t.g("sGL"), kY, G, L, L, Y], "mark W, where GL cuts this circle",
                   result=pt("W", m["L"][0] - math.dist(m["U"], m["V"]), m["L"][1]))
        eLW = t.step("ax.trans", [t.step("def.circle", [kY, L, Y, W], "W is on the circle with centre L through Y: LW equals LY"), one(Y)],
                     "and LY equals UV: LW equals the altitude UV")
        x = squares_on_whole_and_part(t, G, W, L, "GL is cut at W: the squares on GL, LW together equal twice the rectangle GL, LW with the square on GW")
        r = rectangles_contained_by_equal_straight_lines_equal(t, G, L, L, W, None, eLW, "LW equals UV: the rectangle GL, LW equals the rectangle GL, UV")
        x = t.step("ax.subst", [x, t.step("ax.doubles", [r], "and their doubles are equal")], "put twice the rectangle GL, UV for twice the rectangle GL, LW",
                   out=P.rect("G", "L", "L", "W"))
        x = t.step("ax.subst", [x, t.g("h1")], "put the square on BC with twice the rectangle GL, UV for the square on GL", out=S("G", "L"))
        x = t.step("ax.cancel", [x], "take twice the rectangle GL, UV from both: the squares on BC, LW together equal the square on GW")
        y = t.step("ax.trans", [eLW, eCA], "LW and CA each equal UV: LW equals CA")
        x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [y], "so the squares on LW, CA are equal")], "put the square on CA for the square on LW",
                   out=S("L", "W"))
        x = t.step("ax.trans", [c1, x], "so the square on AB equals the square on GW")
        eAB = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: AB equals GW")
        x = t.step("fig.seg_sum", [G, W, L], "W is on GL: GL is GW and WL together")
        x = t.step("ax.subst", [x, eAB], "put AB for GW", out=seg("G", "W"))
        t.step("ax.subst", [x, y], "and AC for WL: AB, AC together equal GL, the given sum", out=seg("L", "W"))
        t.goal = [eq([seg("A", "B"), seg("A", "C")], [seg("G", "L")]), eq([ang("A", "C", "B")], ["R"]),
                  eq([seg("A", "C")], [seg("U", "V")])]
    else:
        ray = t.produce(G, L, "produce GL beyond L")
        W = t.tool("c.I3", [ray, G, L, U, V], "W", "from GL produced cut off LW equal to the altitude UV")
        eLW = one(W)
        x = square_on_line_cut(t, G, L, W, "GW is cut at L: the square on GW equals the squares on GL, LW with twice the rectangle GL, LW")
        r = rectangles_contained_by_equal_straight_lines_equal(t, G, L, L, W, None, eLW, "LW equals UV: the rectangle GL, LW equals the rectangle GL, UV")
        x = t.step("ax.subst", [x, t.step("ax.doubles", [r], "and their doubles are equal")], "put twice the rectangle GL, UV for twice the rectangle GL, LW",
                   out=P.rect("G", "L", "L", "W"))
        x = t.step("ax.subst", [x, t.g("h1")], "the square on GL with twice the rectangle GL, UV is the square on BC", out=S("G", "L"))
        y = t.step("ax.trans", [eLW, eCA], "LW and CA each equal UV: LW equals CA")
        x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [y], "so the squares on LW, CA are equal")], "put the square on CA for the square on LW",
                   out=S("L", "W"))
        x = t.step("ax.trans", [c1, x], "so the square on AB equals the square on GW")
        eAB = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: AB equals GW")
        x = t.step("fig.seg_sum", [G, L, W], "L is on GW: GW is GL and LW together")
        x = t.step("ax.trans", [eAB, x], "so AB is GL and LW together")
        t.step("ax.subst", [x, y], "and LW equals AC: AB equals AC and GL together, exceeding AC by GL, the given difference", out=seg("L", "W"))
        t.goal = [eq([seg("A", "B")], [seg("A", "C"), seg("G", "L")]), eq([ang("A", "C", "B")], ["R"]),
                  eq([seg("A", "C")], [seg("U", "V")])]
    return g, t


def solve():
    g, t1 = _sum_general((0.6, 0.65), "sum_within")
    _, t2 = _sum_general((0.88, 0.48), "sum_beyond")
    _, t3 = _difference_general((0.55, 0.15), "difference_within")
    _, t4 = _difference_general((0.95, 0.2), "difference_beyond")
    _, t5 = _sum_isosceles()
    _, t6 = _right_at_C("sum")
    _, t7 = _right_at_C("difference")
    return g, [("sum_foot_within_base", t1), ("sum_foot_beyond_C", t2), ("difference_foot_within_base", t3),
               ("difference_foot_beyond_C", t4), ("sum_isosceles", t5), ("sum_right_at_C", t6), ("difference_right_at_C", t7)]
