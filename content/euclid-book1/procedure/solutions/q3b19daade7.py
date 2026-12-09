KIND = "relation"

# Given: the circle with centre O drawn through B; AB and AC touch it at B and C; M and N bisect AB and AC;
# the chord PQ produced meets MN produced at D (the statement's R; R names the right angle here). Asked: the
# angle DAP equals the angle AQD.
# The square on DA is the square on DO less the square on the radius (MN is at right angles to AO, and M is
# as far from A as from B), which is the square on DH less the square on HP, H the middle of PQ. The circle
# through A, P, Q (centre E, where the straight lines at right angles to PQ and AQ at their middle points
# meet) then has the square on DE equal to the squares on DA, AE, so DA is at right angles to EA (I.48); the
# isosceles triangles on the radii EA, EP, EQ give the angles.
# Three figures, as D lies beyond P or beyond Q and the angle AQP is acute or obtuse (with D beyond P the
# angle AQP is never obtuse: it equals the angle DAP, and were DAP obtuse, DP would be greater than DA, whose
# square is the rectangle DP, DQ). D is taken on the side of AO on which M lies; on the other side the
# figure is this one with B, M and C, N named the other way. (The angle AQP right, the angle PAQ or APQ
# right, D on AO: special positions the statement does not give.)

FIGS = {"beyond P": (2.1325598263383982, 1.294729467649066, 3.7422526436916685, "P"),
        "beyond Q, AQP acute": (1.7530748780499643, 1.1705689304753562, 3.621862127066398, "Q"),
        "beyond Q, AQP obtuse": (2.1325598263383982, 1.294729467649066, 3.7422526436916685, "Q")}


def _s7_points(k, xD, phi, near):
    """The figure about the unit circle with centre O: A at distance k from O, D on MN at xD from AO, the
    chord through D in the direction phi; `near` names the end of the chord nearer D."""
    c = 1 / k
    s = math.sqrt(1 - c * c)
    A, B, C = (0.0, k), (s, c), (-s, c)
    M, N = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    D = (xD, M[1])
    d = (math.cos(phi), math.sin(phi))
    b, cc = D[0] * d[0] + D[1] * d[1], D[0] ** 2 + D[1] ** 2 - 1
    t1, t2 = -b - math.sqrt(b * b - cc), -b + math.sqrt(b * b - cc)
    p1, p2 = (D[0] + t1 * d[0], D[1] + t1 * d[1]), (D[0] + t2 * d[0], D[1] + t2 * d[1])
    n, f = (p1, p2) if abs(t1) < abs(t2) else (p2, p1)
    Pp, Q = (n, f) if near == "P" else (f, n)
    return [("O", (0.0, 0.0)), ("A", A), ("B", B), ("C", C), ("M", M), ("N", N), ("D", D), ("P", Pp), ("Q", Q)]


def _s7_circumcentre(a, b, c):
    """The point equally distant from a, b, c (where the perpendiculars on the middles of the sides meet)."""
    ax, ay = a
    bx, by = b
    cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy)


def _trace(cfg):
    k, xD, phi, near = FIGS[cfg]
    pts = _s7_points(k, xD, phi, near)
    xs = [p[0] for _, p in pts] + [0.0]
    ys = [p[1] for _, p in pts]
    r = 0.8 / max(max(xs) - min(xs), max(ys) - min(ys))
    g = place([(n, (0.1 + r * (x - min(xs)), 0.1 + r * (y - min(ys)))) for n, (x, y) in pts], 9)
    kO = {"circle": ["O", "B"]}
    for n in "CPQ":
        g[n] = dict(g[n], on=[kO])
    far = "Q" if near == "P" else "P"
    g.update(segs("AB", "AC", "ND", "D" + far))
    g.update(kO=kO, l1=P.line_fact("A", "M", "B"), l2=P.line_fact("A", "N", "C"), l3=P.line_fact("N", "M", "D"),
             l4=P.line_fact("D", near, far),
             h1=["touch", "OB", "BA"], h2=["touch", "OB", "CA"],
             h3=eq([seg("A", "M")], [seg("M", "B")]), h4=eq([seg("A", "N")], [seg("N", "C")]),
             goal=eq([ang("D", "A", "P")], [ang("A", "Q", "D")]))
    t, (O, A, B, C, M, N, D, Pp, Q) = setup(g, *"OABCMNDPQ")
    sq = P.sq
    t.step("rec.ray", [Pp, Q, D], "D lies on QP produced beyond P" if near == "P" else "D lies on PQ produced beyond Q",
           decision=(["same", "opposite"], "whether the chord produced meets MN beyond P or beyond Q"))
    # AB equals AC, and the angles BAO, CAO are equal
    tB = tangent_at_right_angles_to_radius(t, t.g("kO"), O, B, B, A, A, t.g("h1"), "AB touches the circle at B, so OB is at right angles to it")
    rC = t.step("def.circle", [t.g("kO"), O, B, C], "C is on the circle: OC equals OB")
    tC = tangent_at_right_angles_to_radius(t, t.g("kO"), O, B, C, A, A, t.g("h2"), "AC touches the circle at C, so OC is at right angles to it", radius=rC)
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
    # the square on DO is the squares on DA and the radius
    x = t.step("I.13", [M, K, A, O], "MK stands on the straight line AO: the angles MKA, MKO together equal two right angles")
    x = t.step("ax.subst", [x, rAKM], "the angle MKA is a right angle", out=ang("A", "K", "M"))
    rOKM = t.step("ax.cancel", [x], "take a right angle from both: the angle MKO is a right angle")
    x = t.step("fig.same_angle", [M, K, A, D], "D is on KM, so the angle AKD is the angle AKM")
    rAKD = t.step("ax.trans", [rAKM, x], "so the angle AKD is a right angle")
    x = t.step("fig.same_angle", [M, K, O, D], "and the angle OKD is the angle OKM")
    rOKD = t.step("ax.trans", [rOKM, x], "so the angle OKD is a right angle")
    x = t.step("fig.same_angle", [A, B, O, M], "M is on BA, so the angle OBM is the angle OBA")
    rOBM = t.step("ax.trans", [tB, x], "so the angle OBM is a right angle")
    for a_, b_ in (("O", "M"), ("A", "D"), ("O", "D")):
        t.step("g.join", [t.points[a_], t.points[b_]], f"join {a_}{b_}")
    qMA = t.step("I.47", [rAKM], "AKM is right-angled at K: the square on AM equals the squares on AK, KM")
    qMO = t.step("I.47", [rOKM], "OKM is right-angled at K: the square on OM equals the squares on OK, KM")
    qDA = t.step("I.47", [rAKD], "AKD is right-angled at K: the square on AD equals the squares on AK, KD")
    qDO = t.step("I.47", [rOKD], "OKD is right-angled at K: the square on OD equals the squares on OK, KD")
    qOB = t.step("I.47", [rOBM], "OBM is right-angled at B: the square on OM equals the squares on OB, BM")
    x = t.step("ax.trans", [qMO, qOB], "so the squares on OK, KM together equal the squares on OB, BM together")
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [t.g("h3")], "AM equals MB, so the squares on them are equal")],
               "put the square on AM for the square on MB", out=sq("B", "M"))
    x = t.step("ax.subst", [x, qMA], "put the squares on AK, KM for the square on AM", out=sq("A", "M"))
    x = t.step("ax.cancel", [x], "take the square on KM from both: the square on OK equals the squares on AK, OB")
    x = t.step("ax.subst", [qDO, x], "put the squares on AK, OB for the square on OK: the square on OD equals the squares on AK, KD, OB",
               out=sq("O", "K"))
    sDO = t.step("ax.subst", [x, qDA], "the squares on AK, KD are the square on AD: the square on OD equals the squares on AD, OB",
                 out=sq("A", "K"))
    # H bisects PQ, and OH is at right angles to it
    H = t.tool("c.I10", [Pp, Q], "H", "bisect the chord PQ at H")
    eH = pick(H, H.value["facts"][0])
    for a_ in "PQH":
        t.step("g.join", [O, t.points[a_]], f"join O{a_}")
    rP = t.step("def.circle", [t.g("kO"), O, B, Pp], "P is on the circle: OP equals OB")
    rQ = t.step("def.circle", [t.g("kO"), O, B, Q], "Q is on the circle: OQ equals OB")
    ePQ = t.step("ax.trans", [rP, rQ], "so OP equals OQ")
    cOH = t.step("ax.common", [O, H], "OH is common to the triangles OHP and OHQ")
    x = t.step("I.8", [eH, cOH, ePQ], "PH, HO equal QH, HO and the bases OP, OQ are equal: the angles OHP and OHQ are equal")
    x = t.step("def.right", [x, Pp, H, Q, O], "OH stands on PQ making the adjacent angles OHP, OHQ equal: each is a right angle")
    rOHP, rOHQ = pick(x, eq([ang("O", "H", "P")], ["R"])), pick(x, eq([ang("O", "H", "Q")], ["R"]))
    Nr, rOHN = (Pp, rOHP) if near == "P" else (Q, rOHQ)
    x = t.step("fig.same_angle", [Nr, H, O, D], f"D is on H{near} produced, so the angle OHD is the angle OH{near}")
    rOHD = t.step("ax.trans", [rOHN, x], "so the angle OHD is a right angle")
    qOD = t.step("I.47", [rOHD], "OHD is right-angled at H: the square on OD equals the squares on OH, HD")
    qOP = t.step("I.47", [rOHP], "OHP is right-angled at H: the square on OP equals the squares on OH, HP")
    x = t.step("ax.trans", [qOD, sDO], "so the squares on OH, HD together equal the squares on AD, OB together")
    y = t.step("lem.sq_of_equal", [rP], "OP equals OB, so the squares on them are equal")
    x = t.step("ax.subst", [x, y], "put the square on OP for the square on OB", out=sq("B", "O"))
    x = t.step("ax.subst", [x, qOP], "put the squares on OH, HP for the square on OP", out=sq("O", "P"))
    sHD = t.step("ax.cancel", [x], "take the square on OH from both: the square on HD equals the squares on AD, HP")
    # E, the centre of the circle through A, P, Q: where the straight lines at right angles to AQ and PQ at
    # their middle points meet
    t.step("g.join", [A, Q], "join AQ")
    G = t.tool("c.I10", [A, Q], "G", "bisect AQ at G")
    m = t.coords
    E0 = _s7_circumcentre(m["A"], m["P"], m["Q"])
    left = P.cross(P.sub(m["Q"], m["A"]), P.sub(E0, m["G"])) > 0
    S = free_point(t, "c.I11", [G, A, Q] if left else [G, Q, A], "S", "at G draw GS at right angles to AQ", past=[E0])
    left = P.cross(P.sub(m["Q"], m["P"]), P.sub(E0, m["H"])) > 0
    L = free_point(t, "c.I11", [H, Pp, Q] if left else [H, Q, Pp], "L", "at H draw HL at right angles to PQ", past=[E0])
    E = line_meet(t, G, S, H, L, "E")
    for a_ in "AQP":
        t.step("g.join", [E, t.points[a_]], f"join E{a_}")
    # EA, EQ, EP are equal
    def foot_right(F_, X_, a, b):
        """F_X_ is drawn at right angles to the straight line ab at F_ (I.11), and E is on F_X_: returns the
        steps concluding the angles E F_ a and E F_ b right."""
        fact = X_
        Fn, Xn = F_.value["pt"], X_.value["pt"]
        an_, bn_ = a.value["pt"], b.value["pt"]
        rr = pick(fact, P.facts_of(fact.value)[0])
        known = [x for x in (an_, bn_) if eq([ang(Xn, Fn, x)], ["R"]) == P.facts_of(rr.value)[0]][0]
        kr, other = (a, b) if known == an_ else (b, a)
        on = other.value["pt"]
        x = t.step("fig.same_angle", [X_, F_, kr, E], f"E is on {Fn}{Xn}, so the angle {known}{Fn}E is the angle {known}{Fn}{Xn}")
        r1 = t.step("ax.trans", [rr, x], f"so the angle {known}{Fn}E is a right angle")
        x = t.step("I.13", [E, F_, kr, other], f"E{Fn} stands on the straight line {an_}{bn_}: the angles E{Fn}{known}, E{Fn}{on} together equal two right angles")
        x = t.step("ax.subst", [x, r1], f"the angle E{Fn}{known} is a right angle", out=ang("E", Fn, known))
        r2 = t.step("ax.cancel", [x], f"take a right angle from both: the angle E{Fn}{on} is a right angle")
        return (r1, r2) if kr is a else (r2, r1)
    rAGE, rQGE = foot_right(G, S, A, Q)
    x = t.step("ax.trans", [rAGE, rQGE], "so the angles AGE and QGE are equal")
    cGE = t.step("ax.common", [G, E], "GE is common to the triangles AGE and QGE")
    x = t.step("I.4", [pick(G, G.value["facts"][0]), cGE, x], "AG, GE equal QG, GE and contain equal angles: the triangles AGE and QGE are equal in every respect")
    eAE = pick(x, eq([seg("A", "E")], [seg("E", "Q")]))
    rEHP, rEHQ = foot_right(H, L, Pp, Q)
    x = t.step("ax.trans", [rEHP, rEHQ], "so the angles PHE and QHE are equal")
    cHE = t.step("ax.common", [H, E], "HE is common to the triangles PHE and QHE")
    x = t.step("I.4", [eH, cHE, x], "PH, HE equal QH, HE and contain equal angles: the triangles PHE and QHE are equal in every respect")
    ePE = pick(x, eq([seg("E", "P")], [seg("E", "Q")]))
    eAP = t.step("ax.trans", [eAE, ePE], "EA and EP both equal EQ: EA equals EP")
    # DA is at right angles to EA
    rEHN = rEHP if near == "P" else rEHQ
    x = t.step("fig.same_angle", [Nr, H, E, D], f"D is on H{near} produced, so the angle EHD is the angle EH{near}")
    rEHD = t.step("ax.trans", [rEHN, x], "so the angle EHD is a right angle")
    t.step("g.join", [D, E], "join DE")
    qDE = t.step("I.47", [rEHD], "EHD is right-angled at H: the square on ED equals the squares on EH, HD")
    qPE = t.step("I.47", [rEHP], "EHP is right-angled at H: the square on EP equals the squares on EH, HP")
    x = t.step("ax.subst", [qDE, sHD], "put the squares on AD, HP for the square on HD", out=sq("D", "H"))
    x = t.step("ax.subst", [x, qPE], "the squares on EH, HP are the square on EP: the square on ED equals the squares on AD, EP",
               out=sq("E", "H"))
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [eAP], "EA equals EP, so the squares on them are equal")],
               "put the square on EA for the square on EP: the square on ED equals the squares on DA, AE", out=sq("E", "P"))
    rDAE = t.step("I.48", [x], "the square on ED equals the squares on DA, AE: the angle DAE is a right angle")
    # the angles
    t.step("g.join", [A, Pp], "join AP")
    if cfg == "beyond P" or cfg == "beyond Q, AQP acute":
        # the angle AQP is acute: the angle AEP at the centre is double it, and with the two angles EAP, EPA
        # of the isosceles triangle AEP it makes two right angles
        kE = t.step("g.circle", [E, A], "with centre E and distance EA describe the circle through A, P, Q")
        onP = t.step("def.circle", [kE, E, A, Pp, eAP], "EP equals EA: P is on the circle")
        onQ = t.step("def.circle", [kE, E, A, Q, eAE], "EQ equals EA: Q is on the circle")
        dbl = angle_at_centre_double_angle_at_circumference(t, kE, E, A, Q, A, Pp, ons={"P": onP, "Q": onQ},
                                        reason="the angle AEP at the centre is double the angle AQP at the circumference on the same base AP")
        i1 = t.step("I.5", [eAP], "EA equals EP, so the angles EAP and EPA are equal")
        x = t.step("I.32.sum", [A, E, Pp], "the three angles of the triangle AEP together equal two right angles")
        x = t.step("ax.subst", [x, i1], "put the angle EAP for its equal EPA", out=ang("A", "P", "E"))
        x = t.step("ax.subst", [x, dbl], "put twice the angle AQP for the angle AEP", out=ang("A", "E", "P"))
        sumQ = t.step("ax.halves", [x], "halves of equals: the angles AQP, EAP together are a right angle")
        if cfg == "beyond P":
            y = t.step("fig.ang_sum", [D, A, E, Pp], "AP lies within the angle DAE, so that angle is made up of DAP and PAE")
            y = t.step("ax.subst", [y, rDAE], "the angle DAE is a right angle: the angles DAP, PAE together are a right angle", out=ang("D", "A", "E"))
            x = t.step("ax.trans", [y, sumQ], "so the angles DAP, PAE together equal the angles AQP, EAP together")
            x = t.step("ax.cancel", [x], "take the angle PAE from both: the angle DAP equals the angle AQP")
            y = t.step("fig.same_angle", [Pp, Q, A, D], "D is on QP produced, so the angle AQD is the angle AQP")
            t.step("ax.trans", [x, y], "so the angle DAP equals the angle AQD")
        else:
            w = t.step("rec.between", [A, D, Pp, E], "AE lies within the angle DAP: the angle AQP is acute",
                       decision=(["AE", "AP"], "whether AE lies within the angle DAP or AP within the angle DAE: the angle AQP acute or obtuse"))
            y = t.step("fig.ang_sum", [D, A, Pp, E], "AE lies within the angle DAP, so that angle is made up of DAE and EAP")
            y = t.step("ax.subst", [y, rDAE], "the angle DAE is a right angle: the angle DAP is a right angle and the angle EAP together", out=ang("D", "A", "E"))
            x = t.step("I.13", [A, Q, D, Pp], "AQ stands on the straight line DP: the angles AQD, AQP together equal two right angles")
            x = t.step("ax.subst", [x, sumQ], "one right angle is the angles AQP, EAP together: the angles AQD, AQP together equal a right angle and the angles AQP, EAP", out="R")
            x = t.step("ax.cancel", [x], "take the angle AQP from both: the angle AQD equals a right angle and the angle EAP together")
            t.step("ax.trans", [y, x], "so the angle DAP equals the angle AQD")
    else:
        w = t.step("rec.between", [A, D, Pp, E], "AP lies within the angle DAE: the angle AQP is obtuse",
                   decision=(["AE", "AP"], "whether AE lies within the angle DAP or AP within the angle DAE: the angle AQP acute or obtuse"))
        # the angle AQP is obtuse: E lies beyond AP from Q, and the isosceles triangles on EA, EP, EQ make the
        # angles AQD, EAP together a right angle
        i1 = t.step("I.5", [eAP], "EA equals EP, so the angles EAP and EPA are equal")
        i2 = t.step("I.5", [eAE], "EA equals EQ, so the angles EAQ and EQA are equal")
        i3 = t.step("I.5", [ePE], "EP equals EQ, so the angles EPQ and EQP are equal")
        x = t.step("fig.ang_sum", [A, Q, Pp, E], "QE lies within the angle AQP, so that angle is made up of AQE and EQP")
        x = t.step("ax.subst", [x, i2], "put the angle EAQ for its equal AQE", out=ang("A", "Q", "E"))
        x = t.step("ax.subst", [x, i3], "put the angle EPQ for its equal EQP", out=ang("E", "Q", "P"))
        y = t.step("fig.ang_sum", [E, A, Q, Pp], "AP lies within the angle EAQ, so that angle is made up of EAP and PAQ")
        x = t.step("ax.subst", [x, y], "put the angles EAP, PAQ for the angle EAQ", out=ang("E", "A", "Q"))
        y = t.step("fig.ang_sum", [E, Pp, Q, A], "PA lies within the angle EPQ, so that angle is made up of EPA and APQ")
        x = t.step("ax.subst", [x, y], "put the angles EPA, APQ for the angle EPQ", out=ang("E", "P", "Q"))
        x = t.step("ax.subst", [x, i1], "put the angle EAP for its equal EPA: the angle AQP is twice the angle EAP with the angles PAQ, APQ",
                   out=ang("A", "P", "E"))
        y = t.step("I.32.ext", [A, Pp, Q, D], "PQ of the triangle APQ is produced to D: the exterior angle AQD equals the angles PAQ, APQ together")
        x = t.step("ax.subst", [x, y], "put the angle AQD for the angles PAQ, APQ: the angle AQP is twice the angle EAP with the angle AQD",
                   out=ang("P", "A", "Q"))
        y = t.step("I.13", [A, Q, D, Pp], "AQ stands on the straight line DP: the angles AQD, AQP together equal two right angles")
        y = t.step("ax.subst", [y, x], "put twice the angle EAP and the angle AQD for the angle AQP: twice the angles AQD, EAP together equal two right angles",
                   out=ang("A", "Q", "P"))
        y = t.step("ax.halves", [y], "halves of equals: the angles AQD, EAP together are a right angle")
        z = t.step("fig.ang_sum", [D, A, E, Pp], "AP lies within the angle DAE, so that angle is made up of DAP and PAE")
        z = t.step("ax.subst", [z, rDAE], "the angle DAE is a right angle: the angles DAP, PAE together are a right angle", out=ang("D", "A", "E"))
        x = t.step("ax.trans", [y, z], "so the angles AQD, EAP together equal the angles DAP, PAE together")
        t.step("ax.cancel", [x], "take the angle EAP from both: the angle DAP equals the angle AQD")
    return g, t


def solve():
    out = [_trace(c) for c in FIGS]
    return out[0][0], [("square_on_the_tangent", t) for _, t in out]
