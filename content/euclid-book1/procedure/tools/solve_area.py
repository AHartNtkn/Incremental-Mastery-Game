# The area group's families (note 134 C2-C3: a full trace for each key the
# screen's sketches use that no trace had): Book II Defs. 1 and 2, I.35, I.41,
# I.43, c.I42, c.I44, c.I45, c.I46. Run by solve.py in its own namespace
# (solver, P, Trace and the helpers there).


# ---------------------------------------------------------------- parallelogram_rectangle_base_altitude

@solver("parallelogram_rectangle_base_altitude")
def pg_rectangle(params):
    ab, ad, th, turn = params["AB"], params["AD"], math.radians(params["angle_A_deg"]), params["turn_deg"]
    D0 = (ad * math.cos(th), ad * math.sin(th))
    pts = [("A", (0, 0)), ("B", (ab, 0)), ("C", (ab + D0[0], D0[1])), ("D", D0), ("F", (0, D0[1]))]
    g = place(pts, turn)
    # DC is drawn as far as F where F lies beyond D or beyond C
    far = "D" if D0[0] > 0 else ("C" if -D0[0] > ab else None)
    g.update(segs("AB", "BC", "CD", "DA", "AF", *([far + "F"] if far else [])))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=eq([ang("B", "A", "F")], ["R"]))
    t, (A, B, C, D, F) = setup(g, "A", "B", "C", "D", "F")
    m = t.coords
    # the parallel to AF through B meets the straight line DC at G
    k0 = P.WANT["c.I31.line"]([B.value, A.value, F.value], "K")[0]
    hit = _line_meet(m["B"], k0, m["D"], m["C"])[0]
    K = free_point(t, "c.I31.line", [B, A, F], "K", "through B draw BK parallel to AF", avoid=[hit],
                   avoid_lines=[(m["D"], m["C"])])
    G = line_meet(t, B, K, D, C, "G")
    pBG = t.step("fig.par_on_line", [pick(K, P.par("BK", "AF")), B, K, G], "G is on the parallel through B, so BG is parallel to AF")
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of the parallelogram are parallel",
                 result=P.par("AB", "CD"))
    pg2 = t.step("def.parallelogram_from", [A, B, G, F, pAB, pBG],
                 "AB is parallel to FG, which is on DC, and AF to BG: ABGF is a parallelogram")
    r = t.step("def.II.1", [pg2, t.g("h2")],
               "the angle FAB of the parallelogram ABGF is a right angle, so ABGF is the rectangle contained by AB and AF")
    c = t.step("ax.common", [A, B], "AB is the base of both parallelograms")
    e = t.step("I.35", i36(t, [c, pAB, t.g("h1"), pg2, A, B, C, D, A, B, G, F]),
               "the parallelograms ABCD and ABGF are on the same base AB and between the same parallels AB and DC: they are equal")
    t.step("ax.trans", [e, r], "so the parallelogram ABCD equals the rectangle contained by its base AB and its altitude AF")
    return g, [("same_base_rectangle", t)]


# ---------------------------------------------------------------- shared steps

def square_is_pg(t, h, nm, R, pars=False):
    """The square h (named nm, its corners in order) is a parallelogram: its
    interior angles on one side make two right angles (I.28) for each pair of
    opposite sides, then the definition. Returns the step stating it."""
    a, b, c, d = nm
    right = {}

    def r(X, Y, Z):
        k = ang(X, Y, Z)
        if k not in right:
            right[k] = t.step("def.square", [h], f"{nm} is a square, so its angle {X}{Y}{Z} is a right angle", result=eq([k], ["R"]))
        return right[k]
    s1, s2, s3 = r(d, a, b), r(a, b, c), r(b, c, d)
    s4 = t.step("ax.add", [s1, s2], f"the angles {d}{a}{b} and {a}{b}{c} together make two right angles",
                result=eq(["R", "R"], [ang(a, b, c), ang(b, a, d)]))
    p1 = t.step("I.28.int", [s4, R[a], R[d], R[b], R[c], R[a], R[b]],
                f"{a}{b} falls on {a}{d} and {b}{c} making the interior angles on one side two right angles: {a}{d} is parallel to {b}{c}")
    s6 = t.step("ax.add", [s2, s3], f"the angles {a}{b}{c} and {b}{c}{d} together make two right angles", side=["R", "R"])
    p2 = t.step("I.28.int", [s6, R[b], R[a], R[c], R[d], R[b], R[c]],
                f"{b}{c} falls on {b}{a} and {c}{d} making the interior angles on one side two right angles: {a}{b} is parallel to {d}{c}")
    pg = t.step("def.parallelogram_from", [R[a], R[b], R[c], R[d], p2, p1],
                f"both pairs of opposite sides of {nm} are parallel, so it is a parallelogram")
    return (pg, right, (p1, p2)) if pars else (pg, right)


# ---------------------------------------------------------------- square_equal_to_gnomon

@solver("square_equal_to_gnomon")
def square_gnomon(params):
    s = params["side"]
    h_ = s / 2
    pts = [("A", (0, 0)), ("B", (s, 0)), ("C", (s, s)), ("D", (0, s)), ("E", (h_, 0)), ("F", (s, h_)),
           ("G", (h_, s)), ("H", (0, h_)), ("K", (h_, h_))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "EG", "HF"))
    g.update(h1=["sq", "ABCD"], h2=["sq", "AEKH"], h3=["sq", P.fig_name("sq", "EBFK")],
             h4=["sq", P.fig_name("sq", "KFCG")], h5=["sq", P.fig_name("sq", "HKGD")])
    t, refs = setup(g, *"ABCDEFGHK")
    R = dict(zip("ABCDEFGHK", refs))
    A, B, C, D, Ee, F, G, H, K = refs
    # the three parallelograms of the gnomon's definition
    pABCD, _ = square_is_pg(t, t.g("h1"), "ABCD", R)
    pAEKH, rA = square_is_pg(t, t.g("h2"), "AEKH", R)
    pCFKG, _ = square_is_pg(t, t.g("h4"), "CFKG", R)
    # the square is the square taken away with the gnomon
    w1 = t.step("fig.area_split", [A, B, C, D, Ee, G], "EG cuts the square ABCD into AEGD and EBCG")
    w2 = t.step("fig.area_split", [A, Ee, G, D, H, K], "HK cuts AEGD into AEKH and HKGD")
    w3 = t.step("fig.area_split", [Ee, B, C, G, K, F], "KF cuts EBCG into EBFK and KFCG")
    w = t.step("ax.subst", [w1, w2], "put AEKH and HKGD for AEGD", out=P.quad(*"AEGD"))
    w = t.step("ax.subst", [w, w3], "put EBFK and KFCG for EBCG: ABCD is the four squares", out=P.quad(*"EBCG"))
    gn = t.step("def.II.2", [pABCD, pAEKH, pCFKG, A, B, C, D, Ee, F, G, H, K],
                "what remains when AEKH is taken away is the parallelogram KFCG about the diameter AC with the complements EBFK and HKGD: the gnomon")
    w = t.step("ax.subst", [w, gn], "put the gnomon for its three parts: the square ABCD is AEKH with the gnomon",
               out=P.quad(*"KFCG"))
    f1 = t.step("lem.square_figure", [t.g("h1"), A, B], "the figure ABCD is the square on AB")
    f2 = t.step("lem.square_figure", [t.g("h2"), A, Ee], "the figure AEKH is the square on AE")
    w = t.step("ax.subst", [w, f1], "the square ABCD is the square on AB", out=P.quad(*"ABCD"))
    w = t.step("ax.subst", [w, f2], "and AEKH the square on AE: the square on AB is the square on AE with the gnomon",
               out=P.quad(*"AEKH"))
    # a right-angled triangle with the hypotenuse AB and the side AE
    circ = t.step("g.circle", [A, B], "with centre A and radius AB describe a circle")
    m = t.coords
    at = (m["E"][0] + (m["G"][0] - m["E"][0]) * 3 ** 0.5 / 2, m["E"][1] + (m["G"][1] - m["E"][1]) * 3 ** 0.5 / 2)
    Pp = t.step("g.mark", [circ, t.g("sEG"), A, B, Ee, G], "mark P where the circle meets EG", result=pt("P", *at))
    eAP = t.step("def.circle", [circ, A, B, Pp], "AP is drawn from the centre to the circle, so it equals AB")
    a1 = t.step("fig.same_angle", [K, Ee, A, Pp], "P is on EK produced through K, so the angle AEP is the angle AEK")
    rE = t.step("ax.trans", [a1, rA[ang("A", "E", "K")]], "so the angle AEP is a right angle")
    t.step("g.join", [A, Pp], "join AP")
    q = t.step("I.47", [rE], "AEP is right-angled at E: the square on AP equals the squares on AE and EP")
    sq_ = t.step("lem.sq_of_equal", [eAP], "AP equals AB, so the squares on them are equal")
    q = t.step("ax.subst", [q, sq_], "put the square on AB for the square on AP", out=P.sq("A", "P"))
    q = t.step("ax.trans", [w, q], "both equal the square on AB: the square on AE with the gnomon equals the squares on AE and EP")
    q = t.step("ax.cancel", [q], "take the square on AE from both: the gnomon equals the square on EP")
    sq = t.tool("c.I46", [Ee, Pp], "LM", "on EP describe the square EPLM")
    for x, y in (("P", "L"), ("L", "M"), ("M", "E")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    f3 = t.step("lem.square_figure", [pick(sq, ["sq", P.fig_name("sq", "EPLM")]), Ee, Pp], "the figure EPLM is the square on EP")
    e = t.step("ax.trans", [q, f3], "both equal the square on EP: the square EPLM equals the gnomon")
    t.step("g.state", [pick(sq, ["sq", P.fig_name("sq", "EPLM")]), e], "so EPLM is a square, and it is equal to the gnomon")
    return g, [("right_angled_triangle", t)]


# ---------------------------------------------------------------- rectangle_on_line_equal_to_figure

@solver("rectangle_on_line_equal_to_figure")
def rectangle_on_line(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABCDPQ"}
    g.update(segs("AB", "BC", "CD", "DA", "PQ"))
    t, (A, B, C, D, Pp, Q) = setup(g, *"ABCDPQ")
    K = free_point(t, "c.I11", [Pp, Pp, Q], "K", "at P draw PK at right angles to PQ, to give a right angle")
    t.step("g.join", [Pp, K], "join PK")
    r = t.tool("c.I45", [Pp, Q, K, Pp, Q, A, B, C, D], "XY",
               "to the straight line PQ apply, in the right angle KPQ, the parallelogram PQXY equal to the figure ABCD")
    for x, y in (("Q", "X"), ("X", "Y"), ("Y", "P")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    pg = pick(r, ["pg", P.fig_name("pg", "PQXY")])
    e = pick(r, eq([P.quad(*"PQXY")], [P.quad(*"ABCD")]))
    a = t.step("ax.trans", [pick(r, eq([ang("P", "Q", "X")], [ang("K", "P", "Q")])), pick(K, eq([ang("Q", "P", "K")], ["R"]))],
               "its angle PQX equals the right angle KPQ, so it is a right angle")
    t.step("g.state", [pg, a, e], "so PQXY is a rectangular parallelogram on PQ, and it is equal to the figure ABCD")
    return g, [("apply_in_right_angle", t)]


# ---------------------------------------------------------------- triangle_on_base_equal_to_triangle

@solver("triangle_on_base_equal_to_triangle")
def triangle_on_base(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABCPQ"}
    g.update(segs("AB", "BC", "CA", "PQ"))
    t, (A, B, C, Pp, Q) = setup(g, *"ABCPQ")
    M = t.tool("c.I10", [Pp, Q], "M", "bisect PQ at M")
    r = t.tool("c.I44", [Pp, M, A, B, C, A, B, C], "XY",
               "to the straight line PM apply, in the angle ABC, the parallelogram PMXY equal to the triangle ABC")
    pg = pick(r, ["pg", P.fig_name("pg", "PMXY")])
    X, Y = t.points["X"], t.points["Y"]
    t.step("g.join", [M, X], "join MX")
    t.step("g.join", [X, Y], "join XY")
    t.step("g.join", [Y, Pp], "join YP")
    t.step("g.join", [Pp, X], "join PX")
    t.step("g.join", [Q, X], "join QX")
    pXY = t.step("def.parallelogram", [pg], "the opposite sides PM and XY of the parallelogram are parallel", result=P.par("MP", "XY"))
    d = t.step("I.41", [pXY, pg, Pp, M, X, t.points["Y"], X],
               "the parallelogram PMXY and the triangle PMX are on the same base PM and between the same parallels PM and XY: the parallelogram is double of the triangle")
    e = t.step("I.38", [pick(M, eq([seg("P", "M")], [seg("M", "Q")])), pXY, Pp, M, M, Q, X, X],
               "the triangles PMX and MQX are on the equal bases PM and MQ in one straight line and between the same parallels: they are equal")
    w = t.step("fig.area_split_tri", [X, Pp, Q, M], "M is on PQ: the triangle PQX is made up of PMX and MQX")
    w = t.step("ax.subst", [w, e], "put PMX for its equal MQX: the triangle PQX is double of PMX", out=tri("M", "Q", "X"))
    w = t.step("ax.trans", [d, w], "both are double of the triangle PMX: the triangle PQX equals the parallelogram PMXY")
    t.step("ax.trans", [w, pick(r, eq([P.quad(*"PMXY")], [tri("A", "B", "C")]))],
           "and the parallelogram equals the triangle ABC: so the triangle PQX on the base PQ equals the triangle ABC")
    return g, [("half_base_parallelogram", t)]


# ---------------------------------------------------------------- rectangle_equal_to_triangle

@solver("rectangle_equal_to_triangle")
def rectangle_triangle(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABC"}
    g.update(segs("AB", "BC", "CA"))
    t, (A, B, C) = setup(g, "A", "B", "C")
    K = free_point(t, "c.I11", [B, B, C], "K", "at B draw BK at right angles to BC, to give a right angle")
    t.step("g.join", [B, K], "join BK")
    r = t.tool("c.I42", [A, B, C, K, B, C], "EFG",
               "in the right angle KBC construct the parallelogram FECG equal to the triangle ABC (E the middle of BC, F on the parallel to BC through A)")
    pg = pick(r, ["pg", P.fig_name("pg", "FECG")])
    e = pick(r, eq([P.quad(*"FECG")], [tri("A", "B", "C")]))
    for x, y in (("E", "F"), ("F", "G"), ("G", "C")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    a = t.step("ax.trans", [pick(r, eq([ang("C", "E", "F")], [ang("K", "B", "C")])), pick(K, eq([ang("C", "B", "K")], ["R"]))],
               "its angle CEF equals the right angle KBC, so it is a right angle")
    t.step("g.state", [pg, a, e], "so FECG is a rectangular parallelogram, and it is equal to the triangle ABC")
    return g, [("in_right_angle", t)]


# ---------------------------------------------------------------- triangles_parallel_through_diagonal

@solver("triangles_parallel_through_diagonal")
def triangles_through_diagonal(params):
    ab, ad, th, k_ = params["AB"], params["AD"], math.radians(params["angle_A_deg"]), params["K_frac"]
    D0 = (ad * math.cos(th), ad * math.sin(th))
    C0 = (ab + D0[0], D0[1])
    K0 = (k_ * C0[0], k_ * C0[1])
    pts = [("A", (0, 0)), ("B", (ab, 0)), ("C", C0), ("D", D0), ("H", (k_ * D0[0], k_ * D0[1])), ("K", K0),
           ("L", (ab + k_ * D0[0], k_ * D0[1]))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "AC", "HL"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=P.par("AB", "HL"))
    t, refs = setup(g, *"ABCDHKL")
    A, B, C, D, H, K, L = refs
    m = t.coords
    pAD = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AD and BC of the parallelogram are parallel", result=P.par("AD", "BC"))
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of the parallelogram are parallel", result=P.par("AB", "CD"))
    # through K the parallel to AD, meeting AB at E and DC at F
    hits = [_line_meet(m["K"], P.add_at(m["K"], P.sub(m["D"], m["A"]), 1.0), m[x], m[y])[0] for x, y in (("A", "B"), ("D", "C"))]
    M = free_point(t, "c.I31.line", [K, A, D], "M", "through K draw KM parallel to AD", avoid=hits,
                   avoid_lines=[(m["A"], m["B"]), (m["D"], m["C"])])
    E = line_meet(t, K, M, A, B, "E")
    F = line_meet(t, K, M, D, C, "F")
    pKM = pick(M, P.par("KM", "AD"))
    pEK = t.step("fig.par_on_line", [pKM, K, M, E], "E is on the parallel through K, so EK is parallel to AD")
    pEF = t.step("fig.par_on_line", [pEK, E, K, F], "F is on EK produced, so EF is parallel to AD")
    pEB = t.step("I.30", i30(t, pEK, pAD), "EK and BC are both parallel to AD, so they are parallel to one another")
    pHD = t.step("I.30", i30(t, t.g("h2"), pAB), "HL and DC are both parallel to AB, so they are parallel to one another")
    q1 = t.step("def.parallelogram_from", [A, E, K, H, t.g("h2"), pEK], "AE is parallel to HK and AH to EK: AEKH is a parallelogram")
    q2 = t.step("def.parallelogram_from", [K, L, C, F, pHD, pEB], "KL is parallel to FC and KF to LC: KLCF is a parallelogram")
    q3 = t.step("def.parallelogram_from", [A, B, L, H, t.g("h2"), pAD], "AB is parallel to HL and AH to BL: ABLH is a parallelogram")
    q4 = t.step("def.parallelogram_from", [A, E, F, D, pAB, pEF], "AE is parallel to DF and AD to EF: AEFD is a parallelogram")
    c = t.step("I.43", [t.g("h1"), q1, q2, A, B, C, D, E, L, F, H, K],
               "AEKH and KLCF are the parallelograms about the diameter AC of ABCD: their complements EBLK and HKFD are equal")
    w1 = t.step("fig.area_split", [A, B, L, H, E, K], "EK cuts ABLH into AEKH and EBLK")
    w2 = t.step("fig.area_split", [A, E, F, D, K, H], "HK cuts AEFD into AEKH and HKFD")
    w = t.step("ax.subst", [w1, c], "put HKFD for its equal EBLK: ABLH is AEKH with HKFD", out=P.quad(*"EBLK"))
    w = t.step("ax.trans", [w, w2], "both are AEKH with HKFD: the parallelograms ABLH and AEFD are equal")
    d1 = t.step("I.41", [pAD, q3, H, A, B, L, L],
                "the parallelogram HABL and the triangle HAL are on the same base HA and between the same parallels AD and BC: the parallelogram is double of the triangle")
    d2 = t.step("I.41", [pEF, q4, D, A, E, F, K],
                "the parallelogram DAEF and the triangle DAK are on the same base DA and between the same parallels AD and EF: the parallelogram is double of the triangle")
    t.step("g.join", [A, L], "join AL")
    t.step("g.join", [D, K], "join DK")
    w = t.step("ax.trans", [d1, w], "so the triangle AHL twice equals the parallelogram AEFD")
    w = t.step("ax.trans", [w, d2], "which is the triangle AKD twice")
    t.step("ax.halves", [w], "halves of equals are equal: the triangle AHL equals the triangle AKD")
    return g, [("complements", t)]


# ---------------------------------------------------------------- right_angle_from_mean_rectangle

@solver("right_angle_from_mean_rectangle")
def right_angle_from_rectangle(params):
    bd, dc = params["BD"], params["DC"]
    h = math.sqrt(bd * dc)
    pts = [("A", (bd, h)), ("B", (0, 0)), ("C", (bd + dc, 0)), ("D", (bd, 0))]
    g = place([(k, (x - (bd + dc) / 2 + 0.5, y + 0.55)) for k, (x, y) in pts], params["turn_deg"])
    g.update(segs("AB", "AC", "BC", "AD"))
    g.update(h1=eq([ang("A", "D", "B")], ["R"]), h2=eq([ang("A", "D", "C")], ["R"]),
             h3=eq([P.rect("B", "D", "D", "C")], ["S:AD"]))
    t, refs = setup(g, *"ABCD")
    A, B, C, D = refs
    R = dict(zip("ABCD", refs))
    m = t.coords
    q1 = t.step("I.47", [t.g("h1")], "ADB is right-angled at D: the square on AB equals the squares on AD and DB")
    q2 = t.step("I.47", [t.g("h2")], "ADC is right-angled at D: the square on AC equals the squares on AD and DC")
    # Book II.4 for BC cut at D, proved by Book I
    sq = t.tool("c.I46", [C, B], "XY", "on CB describe the square CBXY, on the side away from A")
    X, Y = t.points["X"], t.points["Y"]
    R.update(X=X, Y=Y)
    for x, y in (("B", "X"), ("X", "Y"), ("Y", "C")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", "CBXY")])
    pgS, right, (pBX, pBC) = square_is_pg(t, sqf, "CBXY", R, pars=True)
    eBX = t.step("def.square", [sqf], "the sides CB and BX of the square are equal", result=eq([seg("B", "C")], [seg("B", "X")]))
    t.step("g.join", [X, C], "join the diameter XC")
    # through D the parallel to BX, meeting XC at G and XY at F
    dv = P.sub(m["X"], m["B"])
    far = P.add_at(m["D"], dv, 1.0)
    hits = [_line_meet(m["D"], far, m[x], m[y])[0] for x, y in (("X", "C"), ("X", "Y"))]
    M = free_point(t, "c.I31.line", [D, B, X], "M", "through D draw DM parallel to BX", avoid=hits,
                   avoid_lines=[(m["X"], m["C"]), (m["X"], m["Y"])])
    G = line_meet(t, D, M, X, C, "G")
    F = line_meet(t, D, M, X, Y, "F")
    R.update(G=G, F=F)
    pDM = pick(M, P.par("DM", "BX"))
    pDG = t.step("fig.par_on_line", [pDM, D, M, G], "G is on the parallel through D, so DG is parallel to BX")
    pDF = t.step("fig.par_on_line", [pDM, D, M, F], "F is on the parallel through D, so DF is parallel to BX")
    # through G the parallel to BC, meeting BX at H and CY at K
    m = t.coords
    far = P.add_at(m["G"], P.sub(m["C"], m["B"]), 1.0)
    hits = [_line_meet(m["G"], far, m[x], m[y])[0] for x, y in (("B", "X"), ("C", "Y"))]
    N = free_point(t, "c.I31.line", [G, B, C], "N", "through G draw GN parallel to BC", avoid=hits,
                   avoid_lines=[(m["B"], m["X"]), (m["C"], m["Y"])])
    H = line_meet(t, G, N, B, X, "H")
    K = line_meet(t, G, N, C, Y, "K")
    R.update(H=H, K=K)
    pGN = pick(N, P.par("BC", "GN"))
    pGH = t.step("fig.par_on_line", [pGN, G, N, H], "H is on the parallel through G, so GH is parallel to BC")
    pGK = t.step("fig.par_on_line", [pGN, G, N, K], "K is on the parallel through G, so GK is parallel to BC")
    # the angles at the base of the isosceles triangle XBC
    b5 = t.step("I.5", [eBX], "BC equals BX, so the angles BCX and BXC at the base of the triangle BCX are equal")
    # DG equals DC
    x1 = t.step("I.29.ext", [pDG, G, D, X, B, G, X, C],
                "DG is parallel to BX and CX falls on them: the exterior angle CGD equals the interior opposite angle GXB")
    x2 = t.step("fig.same_angle", [G, X, B, C], "G is on XC, so the angle GXB is the angle CXB")
    x3 = t.step("fig.same_angle", [G, C, D, X], "G is on CX, so the angle DCG is the angle DCX")
    x4 = t.step("fig.same_angle", [D, C, X, B], "D is on CB, so the angle DCX is the angle BCX")
    w = t.step("ax.trans", [x1, x2], "so the angle CGD equals the angle CXB")
    w = t.step("ax.trans", [w, b5], "which equals the angle BCX")
    w = t.step("ax.trans", [w, x4], "which is the angle DCX")
    w = t.step("ax.trans", [w, x3], "which is the angle DCG: the angles CGD and DCG are equal")
    eDG = t.step("I.6", [w], "the angles DGC and DCG of the triangle DGC are equal, so the sides opposite them, DC and DG, are equal")
    # HG equals HX
    y1 = t.step("I.29.ext", [pGH, G, H, C, B, G, C, X],
                "GH is parallel to BC and XC falls on them: the exterior angle XGH equals the interior opposite angle GCB")
    y2 = t.step("fig.same_angle", [G, C, B, X], "G is on CX, so the angle GCB is the angle XCB")
    y3 = t.step("fig.same_angle", [H, X, C, B], "H is on XB, so the angle CXH is the angle CXB")
    y4 = t.step("fig.same_angle", [G, X, H, C], "G is on XC, so the angle HXG is the angle HXC")
    w = t.step("ax.trans", [y1, y2], "so the angle XGH equals the angle XCB")
    w = t.step("ax.trans", [w, b5], "which equals the angle BXC")
    w = t.step("ax.trans", [w, y3], "which is the angle HXC")
    w = t.step("ax.trans", [w, y4], "which is the angle HXG: the angles XGH and HXG are equal")
    eHG = t.step("I.6", [w], "the angles XGH and GXH of the triangle GHX are equal, so the sides opposite them, HX and HG, are equal")
    # the four parallelograms
    pDGc = t.step("I.30", i30(t, pDG, pBX), "DG and CY are both parallel to BX, so they are parallel to one another")
    pGHy = t.step("I.30", i30(t, pGH, pBC), "GH and XY are both parallel to BC, so they are parallel to one another")
    gC = t.step("def.parallelogram_from", [D, G, K, C, pDGc, pGK], "DG is parallel to CK and GK to DC: DGKC is a parallelogram")
    gX = t.step("def.parallelogram_from", [H, X, F, G, pDF, pGHy], "HX is parallel to GF and HG to XF: HXFG is a parallelogram")
    gB = t.step("def.parallelogram_from", [B, D, G, H, pGH, pDG], "BD is parallel to HG and BH to DG: BDGH is a parallelogram")
    oC = t.step("I.34", [gC], "the opposite sides and angles of the parallelogram DGKC are equal")
    oX = t.step("I.34", [gX], "the opposite sides and angles of the parallelogram HXFG are equal")
    oB = t.step("I.34", [gB], "the opposite sides of the parallelogram BDGH are equal")
    # DGKC is the square on DC
    z1 = t.step("I.29.ext", [pDG, D, G, B, X, D, B, C],
                "DG is parallel to BX and CB falls on them: the exterior angle CDG equals the interior opposite angle DBX")
    z2 = t.step("fig.same_angle", [D, B, X, C], "D is on BC, so the angle DBX is the angle CBX")
    rD = t.step("ax.trans", [t.step("ax.trans", [z1, z2], "so the angle CDG equals the angle CBX"), right[ang("C", "B", "X")]],
                "which is a right angle")
    z3 = t.step("fig.same_angle", [D, C, Y, B], "D is on CB, so the angle DCY is the angle BCY")
    z4 = t.step("fig.same_angle", [K, C, D, Y], "K is on CY, so the angle DCK is the angle DCY")
    rC = t.step("ax.trans", [t.step("ax.trans", [z4, z3], "so the angle DCK is the angle BCY"), right[ang("Y", "C", "B")]],
                "which is a right angle")
    rG = t.step("ax.trans", [pick(oC, eq([ang("D", "G", "K")], [ang("K", "C", "D")])), rC], "the angle DGK equals its opposite angle KCD, a right angle")
    rK = t.step("ax.trans", [pick(oC, eq([ang("G", "K", "C")], [ang("C", "D", "G")])), rD], "the angle GKC equals its opposite angle CDG, a right angle")
    sC = t.step("def.square_from", [D, G, K, C, eDG, pick(oC, eq([seg("C", "D")], [seg("G", "K")])),
                                    pick(oC, eq([seg("C", "K")], [seg("D", "G")])), rD, rG, rK, rC],
                "DGKC has its four sides equal and its four angles right: it is a square")
    fC = t.step("lem.square_figure", [sC, D, C], "the figure DGKC is the square on DC")
    # HXFG is the square on HG
    u1 = t.step("fig.same_angle", [H, X, Y, B], "H is on XB, so the angle HXY is the angle BXY")
    u2 = t.step("fig.same_angle", [F, X, H, Y], "F is on XY, so the angle HXF is the angle HXY")
    rX = t.step("ax.trans", [t.step("ax.trans", [u2, u1], "so the angle HXF is the angle BXY"), right[ang("B", "X", "Y")]],
                "which is a right angle")
    v1 = t.step("I.29.ext", [pGH, H, G, B, C, H, B, X],
                "HG is parallel to BC and XB falls on them: the exterior angle XHG equals the interior opposite angle HBC")
    v2 = t.step("fig.same_angle", [H, B, C, X], "H is on BX, so the angle HBC is the angle XBC")
    rH = t.step("ax.trans", [t.step("ax.trans", [v1, v2], "so the angle XHG equals the angle XBC"), right[ang("C", "B", "X")]],
                "which is a right angle")
    rF = t.step("ax.trans", [pick(oX, eq([ang("X", "F", "G")], [ang("G", "H", "X")])), rH], "the angle XFG equals its opposite angle GHX, a right angle")
    rGx = t.step("ax.trans", [pick(oX, eq([ang("F", "G", "H")], [ang("H", "X", "F")])), rX], "the angle FGH equals its opposite angle HXF, a right angle")
    sX = t.step("def.square_from", [H, X, F, G, eHG, pick(oX, eq([seg("F", "G")], [seg("H", "X")])),
                                    pick(oX, eq([seg("F", "X")], [seg("G", "H")])), rH, rX, rF, rGx],
                "HXFG has its four sides equal and its four angles right: it is a square")
    fX = t.step("lem.square_figure", [sX, H, G], "the figure HXFG is the square on HG")
    eBD = pick(oB, eq([seg("B", "D")], [seg("G", "H")]))
    sBD = t.step("lem.sq_of_equal", [eBD], "HG equals BD, so the squares on them are equal")
    # the complements are each the rectangle BD, DC
    c1 = z2
    c2 = t.step("fig.same_angle", [H, B, D, X], "H is on BX, so the angle DBH is the angle DBX")
    rB = t.step("ax.trans", [t.step("ax.trans", [c2, c1], "so the angle DBH is the angle CBX"), right[ang("C", "B", "X")]],
                "which is a right angle")
    r1 = t.step("def.II.1", [gB, rB], "BDGH is right-angled at B: it is the rectangle contained by BD and BH")
    eBH = t.step("ax.trans", [pick(oB, eq([seg("B", "H")], [seg("D", "G")])), eDG], "BH equals DG, which equals DC")
    cBD = t.step("ax.common", [B, D], "BD is a side of both rectangles")
    r2 = t.step("lem.rect_of_equal", [cBD, eBH], "BD is BD and BH equals DC: the rectangle BD, BH is the rectangle BD, DC",
                result=eq([P.rect("B", "D", "B", "H")], [P.rect("B", "D", "D", "C")]))
    cpl = t.step("I.43", [pgS, gC, gX, C, Y, X, B, K, F, H, D, G],
                 "DGKC and HXFG are the parallelograms about the diameter CX of the square: their complements GKYF and BDGH are equal")
    # the square on BC is made up of the four figures
    w1 = t.step("fig.area_split", [C, B, X, Y, D, F], "DF cuts the square CBXY into CDFY and DBXF")
    w2 = t.step("fig.area_split", [D, B, X, F, H, G], "HG cuts DBXF into DBHG and HXFG")
    w3 = t.step("fig.area_split", [C, D, F, Y, G, K], "GK cuts CDFY into CDGK and GFYK")
    w = t.step("ax.subst", [w1, w2], "put DBHG and HXFG for DBXF", out=P.quad(*"DBXF"))
    w = t.step("ax.subst", [w, w3], "put CDGK and GFYK for CDFY: the square CBXY is the four figures", out=P.quad(*"CDFY"))
    w = t.step("ax.subst", [w, fC], "put the square on DC for DGKC", out=P.quad(*"DGKC"))
    w = t.step("ax.subst", [w, fX], "put the square on HG for HXFG", out=P.quad(*"HXFG"))
    w = t.step("ax.subst", [w, sBD], "put the square on BD for the square on HG", out="S:GH")
    w = t.step("ax.subst", [w, cpl], "put BDGH for its equal GFYK", out=P.quad(*"GFYK"))
    w = t.step("ax.subst", [w, r1], "put the rectangle BD, BH for BDGH", out=P.quad(*"BDGH"))
    w = t.step("ax.subst", [w, r1], "and for the other BDGH", out=P.quad(*"BDGH"))
    w = t.step("ax.subst", [w, r2], "put the rectangle BD, DC for the rectangle BD, BH", out=P.rect("B", "D", "B", "H"))
    w = t.step("ax.subst", [w, r2], "and for the other", out=P.rect("B", "D", "B", "H"))
    fB = t.step("lem.square_figure", [sqf, C, B], "the figure CBXY is the square on CB")
    w = t.step("ax.subst", [w, fB], "the square on BC equals the squares on BD, DC with twice the rectangle BD, DC",
               out=P.quad(*"CBXY"))
    # with the rectangle BD, DC equal to the square on AD
    w = t.step("ax.subst", [w, t.g("h3")], "put the square on AD for the rectangle BD, DC", out=P.rect("B", "D", "D", "C"))
    w = t.step("ax.subst", [w, t.g("h3")], "and for the other: the square on BC is the squares on BD, DC and twice the square on AD",
               out=P.rect("B", "D", "D", "C"))
    s = t.step("ax.add", [q1, q2], "the squares on AB and AC together are the squares on BD, DC and twice the square on AD",
               result=eq(["S:AB", "S:AC"], ["S:AD", "S:AD", "S:BD", "S:CD"]))
    s = t.step("ax.trans", [w, s], "so the square on BC equals the squares on AB and AC")
    t.step("I.48", [s], "the square on BC equals the squares on BA and AC: the angle BAC is a right angle")
    return g, [("square_on_the_base", t)]


# ---------------------------------------------------------------- twice_as_far_on_the_line

@solver("twice_as_far_on_the_line")
def twice_as_far(params):
    """HARV-1901-09/3, the direct direction of the locus: AF on AC equal to AB
    and FE equal to AF, L the middle of BE; a point P of AL produced is twice
    as far from AB as from AC. Areas (I.38) give the triangle ABP equal to AEP,
    the triangle ABP is carried to AFR on AC (I.4), the double of PN is NQ,
    and the triangles AFR, FEQ, equal and on equal bases, are between the
    same parallels (I.40)."""
    b, c, th, p = params["AB"], params["AC"], math.radians(params["angle_A_deg"]), params["P_beyond_L"]
    pts = [("A", (0.1, 0.1)), ("B", (0.1 + b, 0.1)), ("C", (0.1 + c * math.cos(th), 0.1 + c * math.sin(th)))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "AC"))
    t, (A, B, C) = setup(g, "A", "B", "C")
    m = t.coords
    # the line through A on which the points lie: AF = AB, FE = AF, L the middle of BE
    circ = t.step("g.circle", [A, B], "with centre A and radius AB describe a circle")
    u = P.sub(m["C"], m["A"])
    u = (u[0] / math.hypot(*u), u[1] / math.hypot(*u))
    F = t.step("g.mark", [circ, t.g("sAC"), A, B, A, C], "mark F where the circle meets AC",
               result=pt("F", *P.add_at(m["A"], u, b)))
    eAF = t.step("def.circle", [circ, A, B, F], "AF is drawn from the centre to the circle, so it equals AB")
    ray = t.produce(A, C, "produce AC beyond C")
    circ2 = t.step("g.circle", [F, A], "with centre F and radius FA describe a circle")
    E = t.step("g.mark", [circ2, ray, F, A, A, C], "mark E where it meets AC produced",
               result=pt("E", *P.add_at(m["A"], u, 2 * b)))
    eFE = t.step("def.circle", [circ2, F, A, E], "FE is drawn from the centre to the circle, so it equals FA")
    t.step("g.join", [B, E], "join BE")
    L = t.tool("c.I10", [B, E], "L", "bisect BE at L")
    m = t.coords
    ray2 = t.produce(A, L, "produce AL beyond L")
    Pp = t.step("g.point", [ray2, A, L], "take any point P on AL produced",
                result=pt("P", *P.add_at(m["L"], P.sub(m["L"], m["A"]), p * P.dist(m["A"], m["L"]))))
    # its distances from the two lines
    M = t.tool("c.I12", [Pp, A, B], "M", "from P draw PM perpendicular to AB")
    draw_line(t, A, B, t.coords["M"])
    t.step("g.join", [Pp, M], "join PM")
    N = t.tool("c.I12", [Pp, A, C], "N", "from P draw PN perpendicular to AC")
    t.step("g.join", [Pp, N], "join PN")
    m = t.coords
    R_ = {"A": A, "B": B, "C": C, "E": E, "F": F, "L": L, "P": Pp, "M": M, "N": N}

    def parallel(through, a, b_, name, why):
        return free_point(t, "c.I31.line", [through, a, b_], name, why,
                          avoid_lines=[(t.coords[a.value["pt"]], t.coords[b_.value["pt"]])])

    eBL = pick(L, eq([seg("B", "L")], [seg("E", "L")]))
    # the triangles ABP and AEP are equal
    H = parallel(A, B, E, "H", "through A draw AH parallel to BE")
    t.step("g.join", [A, H], "join AH")
    s1 = t.step("I.38", [eBL, pick(H, P.par("AH", "BE")), B, L, L, E, A, A, H],
                "BL equals LE, in one straight line, and A is on the parallel AH: the triangles ABL and AEL are equal")
    K = parallel(Pp, B, E, "K", "through P draw PK parallel to BE")
    t.step("g.join", [Pp, K], "join PK")
    s2 = t.step("I.38", [eBL, pick(K, P.par("BE", "KP")), B, L, L, E, Pp, Pp, K],
                "BL equals LE, in one straight line, and P is on the parallel PK: the triangles BLP and ELP are equal")
    t.step("g.join", [B, Pp], "join BP")
    t.step("g.join", [E, Pp], "join EP")
    w1 = t.step("fig.area_split_tri", [B, A, Pp, L], "L is on AP: the triangle ABP is made up of ABL and BLP")
    w2 = t.step("fig.area_split_tri", [E, A, Pp, L], "L is on AP: the triangle AEP is made up of AEL and ELP")
    w = t.step("ax.subst", [w1, s1], "put AEL for its equal ABL", out=tri("A", "B", "L"))
    w = t.step("ax.subst", [w, s2], "put ELP for its equal BLP", out=tri("B", "L", "P"))
    eABP = t.step("ax.trans", [w, w2], "both are AEL with ELP: the triangles ABP and AEP are equal")
    # the triangle AEP is twice FEP
    eAFE = eFE
    T = parallel(Pp, A, C, "T", "through P draw PT parallel to AC")
    t.step("g.join", [Pp, T], "join PT")
    t.step("g.join", [F, Pp], "join FP")
    s3 = t.step("I.38", [eAFE, pick(T, P.par("AC", "PT")), A, F, F, E, Pp, Pp, T, C],
                "AF equals FE, in one straight line, and P is on the parallel PT: the triangles AFP and FEP are equal")
    w3 = t.step("fig.area_split_tri", [Pp, A, E, F], "F is on AE: the triangle AEP is made up of AFP and FEP")
    w = t.step("ax.subst", [w3, s3], "put FEP for its equal AFP: the triangle AEP is twice FEP", out=tri("A", "F", "P"))
    # NQ the double of NP
    ray3 = t.produce(N, Pp, "produce NP beyond P")
    Q = t.tool("c.I3", [ray3, N, Pp, N, Pp], "Q", "from NP produced cut off PQ equal to NP")
    R_["Q"] = Q
    ePQ = pick(Q, eq([seg("P", "Q")], [seg("N", "P")]))
    U = parallel(F, N, Q, "U", "through F draw FU parallel to NQ")
    t.step("g.join", [F, U], "join FU")
    V = parallel(E, N, Q, "V", "through E draw EV parallel to NQ")
    t.step("g.join", [E, V], "join EV")
    t.step("g.join", [F, Q], "join FQ")
    t.step("g.join", [E, Q], "join EQ")
    s4 = t.step("I.38", [ePQ, pick(U, P.par("FU", "NQ")), N, Pp, Pp, Q, F, F, U],
                "NP equals PQ, in one straight line, and F is on the parallel FU: the triangles FNP and FPQ are equal")
    s5 = t.step("I.38", [ePQ, pick(V, P.par("EV", "NQ")), N, Pp, Pp, Q, E, E, V],
                "NP equals PQ, in one straight line, and E is on the parallel EV: the triangles ENP and EPQ are equal")
    v1 = t.step("fig.area_split_tri", [Q, F, E, N], "N is on FE: the triangle FEQ is made up of FNQ and ENQ")
    v2 = t.step("fig.area_split_tri", [F, N, Q, Pp], "P is on NQ: the triangle FNQ is made up of FNP and FPQ")
    v3 = t.step("fig.area_split_tri", [E, N, Q, Pp], "P is on NQ: the triangle ENQ is made up of ENP and EPQ")
    v4 = t.step("fig.area_split_tri", [Pp, F, E, N], "N is on FE: the triangle FEP is made up of FNP and ENP")
    x = t.step("ax.subst", [v1, v2], "put FNP and FPQ for FNQ", out=tri("F", "N", "Q"))
    x = t.step("ax.subst", [x, v3], "put ENP and EPQ for ENQ", out=tri("E", "N", "Q"))
    x = t.step("ax.subst", [x, s4], "put FNP for its equal FPQ", out=tri("F", "P", "Q"))
    x = t.step("ax.subst", [x, s5], "put ENP for its equal EPQ: the triangle FEQ is twice FNP and twice ENP", out=tri("E", "P", "Q"))
    w = t.step("ax.subst", [w, v4], "put FNP and ENP for FEP", out=tri("E", "F", "P"))
    w = t.step("ax.subst", [w, v4], "and for the other FEP: the triangle AEP is twice FNP and twice ENP", out=tri("E", "F", "P"))
    eQ = t.step("ax.trans", [x, w], "so the triangle FEQ equals the triangle AEP")
    # the triangle ABP carried to AC: AFR
    W = free_point(t, "c.I23", [A, F, B, A, Pp], "W", "at A on AF make the angle FAW equal to the angle BAP, on the side of AC on which B is")
    m = t.coords
    ray4 = t.produce(A, W, "produce AW beyond W")
    circ3 = t.step("g.circle", [A, Pp], "with centre A and radius AP describe a circle")
    uw = P.sub(m["W"], m["A"])
    uw = (uw[0] / math.hypot(*uw), uw[1] / math.hypot(*uw))
    Rr = t.step("g.mark", [circ3, ray4, A, Pp, A, W], "mark R where it meets AW produced",
                result=pt("R", *P.add_at(m["A"], uw, P.dist(m["A"], m["P"]))))
    R_["R"] = Rr
    eAR = t.step("def.circle", [circ3, A, Pp, Rr], "AR is drawn from the centre to the circle, so it equals AP")
    t.step("g.join", [F, Rr], "join FR")
    a1 = t.step("fig.same_angle", [Rr, A, F, W], "R is on AW produced, so the angle FAR is the angle FAW")
    a2 = t.step("ax.trans", [a1, pick(W, eq([ang("W", "A", "F")], [ang("B", "A", "P")]))], "so the angle FAR equals the angle BAP")
    c4 = t.step("I.4", [eAF, eAR, a2], "AB, AP equal AF, AR and contain equal angles: the triangles ABP and AFR are equal in every respect")
    eR = t.step("ax.trans", [pick(c4, eq([tri("A", "B", "P")], [tri("A", "F", "R")])), eABP],
                "the triangle AFR equals ABP, which equals AEP")
    eR = t.step("ax.trans", [eR, eQ], "which equals FEQ: the triangles AFR and FEQ are equal")
    pRQ = t.step("I.40", [eR, eAFE, A, F, F, E, Rr, Q],
                 "the equal triangles AFR and FEQ are on the equal bases AF, FE in one straight line and on the same side: RQ is parallel to AE")
    # RS, the distance of R from AC, is PM and is NQ
    S = t.tool("c.I12", [Rr, A, C], "S", "from R draw RS perpendicular to AC")
    t.step("g.join", [Rr, S], "join RS")
    t.step("g.join", [Rr, Q], "join RQ")
    b1 = t.step("fig.same_angle", [S, A, Rr, F], "S is on AF produced, so the angle RAS is the angle RAF")
    b2 = t.step("fig.same_angle", [M, A, Pp, B], "M is on AB produced, so the angle PAM is the angle PAB")
    b = t.step("ax.trans", [b1, a2], "so the angle RAS equals the angle BAP")
    b = t.step("ax.trans", [b, b2], "which is the angle PAM")
    rS, rM = pick(S, eq([ang("R", "S", "A")], ["R"])), pick(M, eq([ang("P", "M", "A")], ["R"]))
    r = t.step("ax.trans", [rS, rM], "the angles ASR and AMP are right angles, so they are equal")
    c5 = t.step("I.26", [b, r, eAR, A, Rr, S, A, Pp, M],
                "the triangles ARS and APM have two angles equal and the sides AR, AP opposite the right angles equal: RS equals PM")
    d1 = t.step("fig.same_angle", [S, N, Q, A], "S is on NA, so the angle QNS is the angle QNA")
    d2 = t.step("fig.same_angle", [Pp, N, A, Q], "P is on NQ, so the angle ANQ is the angle ANP")
    rN = t.step("ax.trans", [t.step("ax.trans", [d1, d2], "so the angle QNS is the angle ANP"), pick(N, eq([ang("P", "N", "A")], ["R"]))],
                "which is a right angle")
    e = t.step("ax.trans", [rS, rN], "the exterior angle ASR and the interior opposite angle SNQ are both right, so they are equal")
    pRS = t.step("I.28.ext", [e, S, Rr, N, Q, S, N, A],
                 "AN falls on SR and NQ making the exterior angle ASR equal to the interior opposite angle SNQ: SR is parallel to NQ")
    pg = t.step("def.parallelogram_from", [Rr, S, N, Q, pRQ, pRS], "RQ is parallel to SN and RS to QN: RSNQ is a parallelogram")
    o = t.step("I.34", [pg], "the opposite sides of the parallelogram RSNQ are equal")
    f = t.step("fig.seg_sum", [N, Pp, Q], "P is on NQ: NQ is made up of NP and PQ")
    f = t.step("ax.subst", [f, ePQ], "put NP for its equal PQ: NQ is twice NP", out=seg("P", "Q"))
    f = t.step("ax.trans", [pick(o, eq([seg("N", "Q")], [seg("R", "S")])), f], "RS equals NQ, which is twice NP")
    t.step("ax.trans", [c5 if P.facts_of(c5.value) == [eq([seg("M", "P")], [seg("R", "S")])] else pick(c5, eq([seg("M", "P")], [seg("R", "S")])), f],
           "PM equals RS, which is twice PN: P is twice as far from AB as from AC")
    return g, [("equal_triangles_on_equal_bases", t)]
