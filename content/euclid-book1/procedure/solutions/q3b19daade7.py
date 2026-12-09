KIND = "relation"

# Given: the circle with centre O drawn through B; AB and AC touch it at B and C; M and N bisect AB and AC;
# the chord PQ produced beyond P meets MN produced beyond M at R. Asked: the angle RAP equals the angle AQR.
# The square on RA is the square on RO less the square on the radius (MN is at right angles to AO, and M is as
# far from A as from B); the circle through A, P, Q (centre E, on the perpendiculars on the middles of PQ and
# AQ) then has the square on RE equal to the squares on RA, AE, so RA is at right angles to EA (I.48); and
# the isosceles triangles EAP, EAQ, EPQ give the angle RAP equal to the angle AQP.


def solve():
    r, k = 0.17, 2.2
    O0 = (0.0, 0.0)
    th = math.acos(1 / k)
    A0, B0, C0 = (0.0, k), (math.sin(th), math.cos(th)), (-math.sin(th), math.cos(th))
    M0, N0 = ((A0[0] + B0[0]) / 2, (A0[1] + B0[1]) / 2), ((A0[0] + C0[0]) / 2, (A0[1] + C0[1]) / 2)
    R0 = (1.0, M0[1])
    d = (math.cos(math.radians(240)), math.sin(math.radians(240)))
    b_, c_ = P.dot(R0, d), P.dot(R0, R0) - 1
    s1, s2 = -b_ - math.sqrt(b_ * b_ - c_), -b_ + math.sqrt(b_ * b_ - c_)
    P0, Q0 = (R0[0] + s1 * d[0], R0[1] + s1 * d[1]), (R0[0] + s2 * d[0], R0[1] + s2 * d[1])
    pts = [("O", O0), ("A", A0), ("B", B0), ("C", C0), ("M", M0), ("N", N0), ("R", R0), ("P", P0), ("Q", Q0)]
    g = place([(n, (0.5 + r * x, 0.3 + r * y)) for n, (x, y) in pts], 9)
    kO = {"circle": ["O", "B"]}
    for n in "CPQ":
        g[n] = dict(g[n], on=[kO])
    g.update(segs("AB", "AC", "NR", "QR"))
    g.update(kO=kO, l1=P.line_fact("A", "M", "B"), l2=P.line_fact("A", "N", "C"), l3=P.line_fact("N", "M", "R"),
             l4=P.line_fact("R", "P", "Q"),
             h1=["touch", "OB", "BA"], h2=["touch", "OB", "CA"],
             h3=eq([seg("A", "M")], [seg("M", "B")]), h4=eq([seg("A", "N")], [seg("N", "C")]),
             goal=eq([ang("R", "A", "P")], [ang("A", "Q", "R")]))
    t, (O, A, B, C, M, N, R, Pp, Q) = setup(g, *"OABCMNRPQ")
    sq = P.sq
    # AB equals AC, and the angles BAO, CAO are equal
    tB = s5_tangent_right(t, t.g("kO"), O, B, B, A, A, t.g("h1"), "AB touches the circle at B, so OB is at right angles to it")
    rC = t.step("def.circle", [t.g("kO"), O, B, C], "C is on the circle: OC equals OB")
    tC = s5_tangent_right(t, t.g("kO"), O, B, C, A, A, t.g("h2"), "AC touches the circle at C, so OC is at right angles to it", radius=rC)
    t.step("g.join", [O, A], "join OA")
    q1 = t.step("I.47", [tB], "OBA is right-angled at B: the square on OA equals the squares on OB, BA")
    q2 = t.step("I.47", [tC], "OCA is right-angled at C: the square on OA equals the squares on OC, CA")
    x = t.step("ax.trans", [q1, q2], "so the squares on OB, BA together equal the squares on OC, CA together")
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [rC], "OC equals OB, so the squares on them are equal")],
               "put the square on OB for the square on OC", out=sq("O", "C"))
    x = t.step("ax.cancel", [x], "take the square on OB from both: the squares on BA and CA are equal")
    eAB = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: AB equals AC")
    cAO = t.step("ax.common", [A, O], "AO is common to the triangles ABO and ACO")
    aA = t.step("I.8", [eAB, cAO, rC], "AB, AO equal AC, AO and the bases OB, OC are equal: the angles BAO and CAO are equal")
    # AM equals AN
    x = t.step("fig.seg_sum", [A, M, B], "M is on AB: AB is AM and MB together")
    x = t.step("ax.subst", [x, t.g("h3")], "MB equals AM: AB is twice AM", out=seg("B", "M"))
    y = t.step("fig.seg_sum", [A, N, C], "N is on AC: AC is AN and NC together")
    y = t.step("ax.subst", [y, t.g("h4")], "NC equals AN: AC is twice AN", out=seg("C", "N"))
    x = t.step("ax.trans", [x, eAB], "AB equals AC: so twice AM equals AC")
    x = t.step("ax.trans", [x, y], "and AC is twice AN")
    eAM = t.step("ax.halves", [x], "halves of equals are equal: AM equals AN")
    # MN cuts AO at right angles at K
    K = line_meet(t, M, N, A, O, "K")
    x = t.step("fig.same_angle", [B, A, O, M], "M is on AB, so the angle OAB is the angle OAM")
    x = t.step("ax.trans", [aA, x], "so the angle OAM equals the angle CAO")
    y = t.step("fig.same_angle", [C, A, O, N], "N is on AC, so the angle OAC is the angle OAN")
    x = t.step("ax.trans", [x, y], "and so equals the angle OAN")
    y = t.step("fig.same_angle", [O, A, M, K], "K is on AO, so the angle MAO is the angle MAK")
    x = t.step("ax.subst", [x, y], "so the angle MAK equals the angle OAN", out=ang("M", "A", "O"))
    y = t.step("fig.same_angle", [O, A, N, K], "and the angle NAO is the angle NAK")
    x = t.step("ax.subst", [x, y], "so the angles MAK and NAK are equal", out=ang("N", "A", "O"))
    cAK = t.step("ax.common", [A, K], "AK is common to the triangles AKM and AKN")
    x = t.step("I.4", [eAM, cAK, x], "MA, AK equal NA, AK and contain equal angles: the triangles AKM and AKN are equal in every respect")
    rK = t.step("def.right", [pick(x, eq([ang("A", "K", "M")], [ang("A", "K", "N")])), M, K, N, A],
                "AK stands on MN making the adjacent angles AKM, AKN equal: each is a right angle")
    rAKM = pick(rK, eq([ang("A", "K", "M")], ["R"]))
    # the square on RO is the squares on RA and the radius
    x = t.step("I.13", [M, K, A, O], "MK stands on the straight line AO: the angles MKA, MKO together equal two right angles")
    x = t.step("ax.subst", [x, rAKM], "the angle MKA is a right angle", out=ang("A", "K", "M"))
    rOKM = t.step("ax.cancel", [x], "take a right angle from both: the angle MKO is a right angle")
    x = t.step("fig.same_angle", [M, K, A, R], "R is on KM produced, so the angle AKR is the angle AKM")
    rAKR = t.step("ax.trans", [rAKM, x], "so the angle AKR is a right angle")
    x = t.step("fig.same_angle", [M, K, O, R], "and the angle OKR is the angle OKM")
    rOKR = t.step("ax.trans", [rOKM, x], "so the angle OKR is a right angle")
    x = t.step("fig.same_angle", [A, B, O, M], "M is on BA, so the angle OBM is the angle OBA")
    rOBM = t.step("ax.trans", [tB, x], "so the angle OBM is a right angle")
    for a_, b_ in (("O", "M"), ("A", "R"), ("O", "R")):
        t.step("g.join", [t.points[a_], t.points[b_]], f"join {a_}{b_}")
    qMA = t.step("I.47", [rAKM], "AKM is right-angled at K: the square on AM equals the squares on AK, KM")
    qMO = t.step("I.47", [rOKM], "OKM is right-angled at K: the square on OM equals the squares on OK, KM")
    qRA = t.step("I.47", [rAKR], "AKR is right-angled at K: the square on AR equals the squares on AK, KR")
    qRO = t.step("I.47", [rOKR], "OKR is right-angled at K: the square on OR equals the squares on OK, KR")
    qOB = t.step("I.47", [rOBM], "OBM is right-angled at B: the square on OM equals the squares on OB, BM")
    x = t.step("ax.trans", [qMO, qOB], "so the squares on OK, KM together equal the squares on OB, BM together")
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [t.g("h3")], "AM equals MB, so the squares on them are equal")],
               "put the square on AM for the square on MB", out=sq("B", "M"))
    x = t.step("ax.subst", [x, qMA], "put the squares on AK, KM for the square on AM", out=sq("A", "M"))
    x = t.step("ax.cancel", [x], "take the square on KM from both: the square on OK equals the squares on AK, OB")
    x = t.step("ax.subst", [qRO, x], "put the squares on AK, OB for the square on OK: the square on OR equals the squares on AK, KR, OB",
               out=sq("O", "K"))
    sRO = t.step("ax.subst", [x, qRA], "the squares on AK, KR are the square on AR: the square on OR equals the squares on AR, OB",
                 out=sq("A", "K"))
    # H bisects PQ, and OH is at right angles to it
    H = t.tool("c.I10", [Pp, Q], "H", "bisect the chord PQ at H")
    for a_ in "PQH":
        t.step("g.join", [O, t.points[a_]], f"join O{a_}")
    rP = t.step("def.circle", [t.g("kO"), O, B, Pp], "P is on the circle: OP equals OB")
    rQ = t.step("def.circle", [t.g("kO"), O, B, Q], "Q is on the circle: OQ equals OB")
    ePQ = t.step("ax.trans", [rP, rQ], "so OP equals OQ")
    cOF = t.step("ax.common", [O, H], "OH is common to the triangles OHP and OHQ")
    x = t.step("I.8", [pick(H, H.value["facts"][0]), cOF, ePQ], "PH, HO equal QH, HO and the bases OP, OQ are equal: the angles OHP and OHQ are equal")
    x = t.step("def.right", [x, Pp, H, Q, O], "OH stands on PQ making the adjacent angles OHP, OHQ equal: each is a right angle")
    rOFP, rOFQ = pick(x, eq([ang("O", "H", "P")], ["R"])), pick(x, eq([ang("O", "H", "Q")], ["R"]))
    x = t.step("fig.same_angle", [Pp, H, O, R], "R is on HP produced, so the angle OHR is the angle OHP")
    rOFR = t.step("ax.trans", [rOFP, x], "so the angle OHR is a right angle")
    qOR = t.step("I.47", [rOFR], "OHR is right-angled at H: the square on OR equals the squares on OH, HR")
    qOP = t.step("I.47", [rOFP], "OHP is right-angled at H: the square on OP equals the squares on OH, HP")
    x = t.step("ax.trans", [qOR, sRO], "so the squares on OH, HR together equal the squares on AR, OB together")
    y = t.step("lem.sq_of_equal", [rP], "OP equals OB, so the squares on them are equal")
    x = t.step("ax.subst", [x, y], "put the square on OP for the square on OB", out=sq("B", "O"))
    x = t.step("ax.subst", [x, qOP], "put the squares on OH, HP for the square on OP", out=sq("O", "P"))
    sRF = t.step("ax.cancel", [x], "take the square on OH from both: the square on HR equals the squares on AR, HP")
    # E, the centre of the circle through A, P, Q: on FO produced and on the perpendicular on the middle of AQ
    t.step("g.join", [A, Q], "join AQ")
    G = t.tool("c.I10", [A, Q], "G", "bisect AQ at G")
    m = t.coords
    E0 = _s7_circumcentre(m["A"], m["P"], m["Q"])
    left = P.cross(P.sub(m["Q"], m["A"]), P.sub(E0, m["G"])) > 0
    S = free_point(t, "c.I11", [G, A, Q] if left else [G, Q, A], "S", "at G draw GS at right angles to AQ", past=[E0])
    E = line_meet(t, G, S, H, O, "E")
    for a_ in "AQP":
        t.step("g.join", [E, t.points[a_]], f"join E{a_}")
    # EA, EQ, EP are equal
    x = t.step("fig.same_angle", [S, G, Q, E], "E is on GS, so the angle QGE is the angle QGS")
    rQGE = t.step("ax.trans", [pick(S, S.value["facts"][0]), x], "so the angle QGE is a right angle")
    x = t.step("I.13", [E, G, A, Q], "EG stands on the straight line AQ: the angles EGA, EGQ together equal two right angles")
    x = t.step("ax.subst", [x, rQGE], "the angle EGQ is a right angle", out=ang("E", "G", "Q"))
    rAGE = t.step("ax.cancel", [x], "take a right angle from both: the angle EGA is a right angle")
    x = t.step("ax.trans", [rAGE, rQGE], "so the angles AGE and QGE are equal")
    cGE = t.step("ax.common", [G, E], "GE is common to the triangles AGE and QGE")
    x = t.step("I.4", [pick(G, G.value["facts"][0]), cGE, x], "AG, GE equal QG, GE and contain equal angles: the triangles AGE and QGE are equal in every respect")
    eAE = pick(x, eq([seg("A", "E")], [seg("E", "Q")]))
    x = t.step("fig.same_angle", [O, H, Pp, E], "E is on HO produced, so the angle EHP is the angle OHP")
    rEFP = t.step("ax.trans", [rOFP, x], "so the angle EHP is a right angle")
    x = t.step("fig.same_angle", [O, H, Q, E], "and the angle EHQ is the angle OHQ")
    rEFQ = t.step("ax.trans", [rOFQ, x], "so the angle EHQ is a right angle")
    x = t.step("ax.trans", [rEFP, rEFQ], "so the angles PHE and QHE are equal")
    cFE = t.step("ax.common", [H, E], "HE is common to the triangles PHE and QHE")
    x = t.step("I.4", [pick(H, H.value["facts"][0]), cFE, x], "PH, HE equal QH, HE and contain equal angles: the triangles PHE and QHE are equal in every respect")
    ePE = pick(x, eq([seg("E", "P")], [seg("E", "Q")]))
    eAP = t.step("ax.trans", [eAE, ePE], "EA and EP both equal EQ: EA equals EP")
    # RA is at right angles to EA
    x = t.step("fig.same_angle", [O, H, R, E], "E is on HO produced, so the angle EHR is the angle OHR")
    rEFR = t.step("ax.trans", [rOFR, x], "so the angle EHR is a right angle")
    t.step("g.join", [R, E], "join RE")
    qRE = t.step("I.47", [rEFR], "EHR is right-angled at H: the square on ER equals the squares on EH, HR")
    qPE = t.step("I.47", [rEFP], "EHP is right-angled at H: the square on EP equals the squares on EH, HP")
    x = t.step("ax.subst", [qRE, sRF], "put the squares on AR, HP for the square on HR", out=sq("H", "R"))
    x = t.step("ax.subst", [x, qPE], "the squares on EH, HP are the square on EP: the square on ER equals the squares on AR, EP",
               out=sq("E", "H"))
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [eAP], "EA equals EP, so the squares on them are equal")],
               "put the square on EA for the square on EP: the square on ER equals the squares on RA, AE", out=sq("E", "P"))
    rRAE = t.step("I.48", [x], "the square on ER equals the squares on RA, AE: the angle RAE is a right angle")
    # the angle RAP equals the angle AQP
    t.step("g.join", [A, Pp], "join AP")
    i1 = t.step("I.5", [eAP], "EA equals EP, so the angles EAP and EPA are equal")
    i2 = t.step("I.5", [eAE], "EA equals EQ, so the angles EAQ and EQA are equal")
    i3 = t.step("I.5", [ePE], "EP equals EQ, so the angles EPQ and EQP are equal")
    x = t.step("I.32.sum", [A, Pp, Q], "the three angles of the triangle APQ together equal two right angles")
    y = t.step("fig.ang_sum", [A, Pp, Q, E], "PE lies inside the angle APQ, so that angle is made up of APE and EPQ")
    x = t.step("ax.subst", [x, y], "put the angles APE, EPQ for the angle APQ", out=ang("A", "P", "Q"))
    x = t.step("ax.subst", [x, i1], "put the angle EAP for its equal EPA", out=ang("A", "P", "E"))
    x = t.step("ax.subst", [x, i3], "put the angle EQP for its equal EPQ", out=ang("E", "P", "Q"))
    y1 = t.step("fig.ang_sum", [Pp, A, E, Q], "AQ lies inside the angle PAE, so that angle is made up of PAQ and QAE")
    x = t.step("ax.subst", [x, y1], "put the angles PAQ, QAE for the angle EAP", out=ang("E", "A", "P"))
    y2 = t.step("fig.ang_sum", [Pp, Q, E, A], "QA lies inside the angle PQE, so that angle is made up of PQA and AQE")
    x = t.step("ax.subst", [x, y2], "put the angles PQA, AQE for the angle EQP", out=ang("E", "Q", "P"))
    x = t.step("ax.subst", [x, i2], "put the angle EAQ for its equal EQA: two right angles are twice the angles PAQ, QAE, AQP together",
               out=ang("A", "Q", "E"))
    x = t.step("ax.halves", [x], "halves of equals: a right angle is the angles PAQ, QAE, AQP together")
    x = t.step("ax.subst", [x, y1], "the angles PAQ, QAE make up the angle PAE: a right angle is the angles PAE, AQP together",
               out=ang("P", "A", "Q"))
    y = t.step("fig.ang_sum", [R, A, E, Pp], "AP lies inside the angle RAE, so that angle is made up of RAP and PAE")
    y = t.step("ax.subst", [y, rRAE], "the angle RAE is a right angle: a right angle is the angles RAP, PAE together", out=ang("R", "A", "E"))
    x = t.step("ax.trans", [y, x], "so the angles RAP, PAE together equal the angles PAE, AQP together")
    x = t.step("ax.cancel", [x], "take the angle PAE from both: the angle RAP equals the angle AQP")
    y = t.step("fig.same_angle", [Pp, Q, A, R], "R is on QP produced, so the angle AQR is the angle AQP")
    t.step("ax.trans", [x, y], "so the angle RAP equals the angle AQR")
    return g, [("square_on_the_tangent", t)]


def _s7_circumcentre(a, b, c):
    """The point equally distant from a, b, c (where the perpendiculars on the middles of the sides meet)."""
    ax, ay = a
    bx, by = b
    cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy)
