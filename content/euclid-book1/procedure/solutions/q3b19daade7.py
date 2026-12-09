KIND = "relation"

# Given: the circle with centre O drawn through B; AB and AC touch it at B and C; M and N bisect AB and AC;
# the chord PQ produced meets MN produced at D (the statement's R; R names the right angle here). Asked: the
# angle DAP equals the angle AQD.
# The square on DA is the square on DO less the square on the radius (MN is at right angles to AO, and M is
# as far from A as from B), which is the square on DH less the square on HP, H the middle of PQ. The circle
# through A, P, Q (centre E) then has the square on DE equal to the squares on DA, AE, so DA is at right
# angles to EA (I.48); the isosceles triangles on the radii EA, EP, EQ give the angles.
# Every point of MN is without the circle (the square on its distance from O exceeds the square on the radius
# by the square on its distance from A), so D lies beyond P or beyond Q, never between them. How the steps go
# then turns on that and on the shape of the triangle APQ, which places the centre E: within the angle AQP
# (the triangle acute-angled), beyond QA (APQ obtuse), beyond QP (PAQ obtuse), across AP from Q (AQP obtuse),
# or at the middle of a side (an angle right, stated as a given: the centre is then that middle point, and
# the angle at the centre is double the angle at the circumference by the case of a diameter). With D beyond
# P the angle AQP equals the angle DAP, so it is acute (were DAP right or obtuse, DP would be greater than
# DA, whose square is the rectangle DP, DQ); with D beyond Q the angle APQ is acute likewise. So ten
# configurations of D and the triangle, each its own figure:
#   D beyond P: the triangle APQ acute-angled; APQ obtuse; PAQ obtuse; APQ right; PAQ right;
#   D beyond Q: acute-angled; PAQ obtuse; AQP obtuse; PAQ right; AQP right.
# Three boundaries change the first part of the method, whatever D's side and the triangle's shape, and are
# each written once, stated as a given: D on AO (MN meets AO at D itself, so no K is marked and the square on
# OD comes from the triangles ADM, ODM); PQ through O (O is the middle of PQ, so no H); D at M (the chord
# produced passes through the middle point of AB: the square on OD is the squares on OB, BD at once, and AC,
# MN are not needed). D on AO and PQ through O cannot fall together (PQ would be AO, through A). D is taken
# on the side of AO on which M lies; on the other side the figure is one of these with B, M and C, N named
# the other way. Where P or Q falls at B or C, the trace is one of these with that point named once: the step
# finding OP (or OQ) equal to OB, and the putting of the square on OP for the square on OB, fall away; no
# construction or citation changes, so no trace is written for it.

CONFIGS = [("P", "acute"), ("P", "APQ obtuse"), ("P", "PAQ obtuse"), ("P", "APQ right"), ("P", "PAQ right"),
           ("Q", "acute"), ("Q", "PAQ obtuse"), ("Q", "AQP obtuse"), ("Q", "PAQ right"), ("Q", "AQP right"),
           ("P", "APQ obtuse", "D on AO"), ("P", "acute", "PQ through O"), ("P", "acute", "D at M")]

# each figure: the distance of A from O (the radius one), D's distance from AO along MN, and the direction of
# the chord through D; where an angle of APQ is right, the direction is found between the two bounds given
FIG = {("P", "acute"): (1.6087739293271972, 1.3158356548317633, 0.1466125669066719),
       ("P", "APQ obtuse"): (2.1325598263383982, 1.294729467649066, 3.7422526436916685),
       ("P", "PAQ obtuse"): (1.1733246444722263, 0.3338167797597081, 3.601174918997033),
       ("P", "APQ right"): (1.4949326644281042, 2.405606795174135, ("APQ", 0.58, 0.65)),
       ("P", "PAQ right"): (1.2866935517203473, 0.5208956329173926, ("PAQ", 0.38, 0.41)),
       ("Q", "acute"): (1.7530748780499643, 1.1705689304753562, 3.621862127066398),
       ("Q", "PAQ obtuse"): (1.1733246444722263, 0.3338167797597081, 3.601174918997033),
       ("Q", "AQP obtuse"): (2.1325598263383982, 1.294729467649066, 3.7422526436916685),
       ("Q", "PAQ right"): (1.2866935517203473, 0.5208956329173926, ("PAQ", 0.38, 0.41)),
       ("Q", "AQP right"): (1.4949326644281042, 2.405606795174135, ("AQP", 0.58, 0.65)),
       ("P", "APQ obtuse", "D on AO"): (1.3719871278726365, None, 5.908976466873084),
       ("P", "acute", "PQ through O"): (1.3827911861927027, 2.477375248181603, None),
       ("P", "acute", "D at M"): (1.2349583666840345, None, 0.1442928317684851)}

CENTRE = (["where the straight lines at right angles to two sides at their middle points meet",
           "the middle point of the side opposite the right angle"],
          "whether an angle of the triangle APQ is given right")


def _fig_points(k, xD, phi, near):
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


def _fig_cos(pts, at):
    """The cosine of the angle of the triangle APQ at the vertex `at` names (APQ, PAQ or AQP)."""
    m = dict(pts)
    a, v, b = (m[x] for x in at)
    u, w = P.sub(a, v), P.sub(b, v)
    return (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))


def _fig_right(k, xD, near, at, lo, hi):
    """The direction of the chord, between lo and hi, for which the angle `at` of APQ is right."""
    f = lambda ph: _fig_cos(_fig_points(k, xD, ph, near), at)
    flo = f(lo)
    assert flo * f(hi) < 0
    for _ in range(200):
        mid = (lo + hi) / 2
        if flo * f(mid) <= 0:
            hi = mid
        else:
            lo, flo = mid, f(mid)
    return (lo + hi) / 2


def _figure(near, shape, merge):
    k, xD, phi = FIG[(near, shape, merge)] if merge else FIG[(near, shape)]
    if merge == "D on AO":
        xD = 0.0
    elif merge == "D at M":
        xD = math.sqrt(1 - 1 / k ** 2) / 2
    if isinstance(phi, tuple):
        phi = _fig_right(k, xD, near, *phi)
    elif merge == "PQ through O":
        # the chord through D and the centre
        phi = math.atan2(-(k + 1 / k) / 2, -xD)
    pts = _fig_points(k, xD, phi, near)
    if merge == "D at M":
        pts = [(n, p) for n, p in pts if n != "M"]
    xs = [p[0] for _, p in pts] + [0.0]
    ys = [p[1] for _, p in pts]
    r = 0.8 / max(max(xs) - min(xs), max(ys) - min(ys))
    g = place([(n, (0.1 + r * (x - min(xs)), 0.1 + r * (y - min(ys)))) for n, (x, y) in pts], 9)
    kO = {"circle": ["O", "B"]}
    for n in "CPQ":
        g[n] = dict(g[n], on=[kO])
    far = "Q" if near == "P" else "P"
    g.update(kO=kO, l2=P.line_fact("A", "N", "C"), l4=P.line_fact("D", near, far),
             h1=["touch", "OB", "BA"], h2=["touch", "OB", "CA"], h4=eq([seg("A", "N")], [seg("N", "C")]))
    if merge == "D at M":
        # the boundary, stated: the chord produced passes through the middle point of AB, which is D
        g.update(segs("AB", "AC", "ND", "D" + far))
        g.update(l1=P.line_fact("A", "D", "B"), h3=eq([seg("A", "D")], [seg("D", "B")]))
    else:
        g.update(segs("AB", "AC", "MN" if merge == "D on AO" else "ND", "D" + far))
        g.update(l1=P.line_fact("A", "M", "B"), h3=eq([seg("A", "M")], [seg("M", "B")]),
                 l3=P.line_fact("N", "D", "M") if merge == "D on AO" else P.line_fact("N", "M", "D"))
    if merge == "D on AO":
        # the boundary, stated: D is on AO
        g["l5"] = P.line_fact("A", "D", "O")
    if merge == "PQ through O":
        # the boundary, stated: the chord passes through the centre
        g["l5"] = P.line_fact("P", "O", "Q")
    if shape.endswith("right"):
        # the boundary, stated
        v = shape.split()[0]
        g["h5"] = eq([ang(v[0], v[1], v[2])], ["R"])
    g["goal"] = eq([ang("D", "A", "P")], [ang("A", "Q", "D")])
    return g


def _square_on_DO(t, merge, O, A, B, C, M, N, D):
    """The square on OD equals the squares on AD and the radius OB. Returns the step."""
    sq = P.sq
    tB = tangent_at_right_angles_to_radius(t, t.g("kO"), O, B, B, A, A, t.g("h1"), "AB touches the circle at B, so OB is at right angles to it")
    if merge == "D at M":
        # D is the middle point of AB: the triangle OBD is right-angled at B
        x = t.step("fig.same_angle", [A, B, O, D], "D is on BA, so the angle OBD is the angle OBA")
        rOBD = t.step("ax.trans", [tB, x], "so the angle OBD is a right angle")
        t.step("g.join", [O, D], "join OD")
        qOD = t.step("I.47", [rOBD], "OBD is right-angled at B: the square on OD equals the squares on OB, BD")
        return t.step("ax.subst", [qOD, t.step("lem.sq_of_equal", [t.g("h3")], "AD equals DB, so the squares on them are equal")],
                      "put the square on AD for the square on BD: the square on OD equals the squares on AD, OB", out=sq("B", "D"))
    # AB equals AC, and the angles BAO, CAO are equal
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
    # MN cuts AO at right angles at K (at D itself, where D is on AO)
    if merge == "D on AO":
        K = line_meet(t, M, D, A, O, "K", data=[t.g("l5")])
    else:
        K = line_meet(t, M, N, A, O, "K")
    k = K.value["pt"]
    x = t.step("fig.same_angle", [B, A, O, M], "M is on AB, so the angle OAB is the angle OAM")
    x = t.step("ax.trans", [aA, x], "so the angle OAM equals the angle CAO")
    y = t.step("fig.same_angle", [C, A, O, N], "N is on AC, so the angle OAC is the angle OAN")
    x = t.step("ax.trans", [x, y], "and so equals the angle OAN")
    y = t.step("fig.same_angle", [O, A, M, K], f"{k} is on AO, so the angle MAO is the angle MA{k}")
    x = t.step("ax.subst", [x, y], f"so the angle MA{k} equals the angle OAN", out=ang("M", "A", "O"))
    y = t.step("fig.same_angle", [O, A, N, K], f"and the angle NAO is the angle NA{k}")
    x = t.step("ax.subst", [x, y], f"so the angles MA{k} and NA{k} are equal", out=ang("N", "A", "O"))
    cAK = t.step("ax.common", [A, K], f"A{k} is common to the triangles A{k}M and A{k}N")
    x = t.step("I.4", [eAM, cAK, x], f"MA, A{k} equal NA, A{k} and contain equal angles: the triangles A{k}M and A{k}N are equal in every respect")
    rK = t.step("def.right", [pick(x, eq([ang("A", k, "M")], [ang("A", k, "N")])), M, K, N, A],
                f"A{k} stands on MN making the adjacent angles A{k}M, A{k}N equal: each is a right angle")
    rAKM = pick(rK, eq([ang("A", k, "M")], ["R"]))
    # the square on DO is the squares on DA and the radius
    x = t.step("I.13", [M, K, A, O], f"M{k} stands on the straight line AO: the angles M{k}A, M{k}O together equal two right angles")
    x = t.step("ax.subst", [x, rAKM], f"the angle M{k}A is a right angle", out=ang("A", k, "M"))
    rOKM = t.step("ax.cancel", [x], f"take a right angle from both: the angle M{k}O is a right angle")
    if merge != "D on AO":
        x = t.step("fig.same_angle", [M, K, A, D], "D is on KM, so the angle AKD is the angle AKM")
        rAKD = t.step("ax.trans", [rAKM, x], "so the angle AKD is a right angle")
        x = t.step("fig.same_angle", [M, K, O, D], "and the angle OKD is the angle OKM")
        rOKD = t.step("ax.trans", [rOKM, x], "so the angle OKD is a right angle")
    x = t.step("fig.same_angle", [A, B, O, M], "M is on BA, so the angle OBM is the angle OBA")
    rOBM = t.step("ax.trans", [tB, x], "so the angle OBM is a right angle")
    for a_, b_ in (("O", "M"), ("A", "D"), ("O", "D")):
        if not t.drawn(a_, b_):
            t.step("g.join", [t.points[a_], t.points[b_]], f"join {a_}{b_}")
    qMA = t.step("I.47", [rAKM], f"A{k}M is right-angled at {k}: the square on AM equals the squares on A{k}, {k}M")
    qMO = t.step("I.47", [rOKM], f"O{k}M is right-angled at {k}: the square on OM equals the squares on O{k}, {k}M")
    if merge != "D on AO":
        qDA = t.step("I.47", [rAKD], "AKD is right-angled at K: the square on AD equals the squares on AK, KD")
        qDO = t.step("I.47", [rOKD], "OKD is right-angled at K: the square on OD equals the squares on OK, KD")
    qOB = t.step("I.47", [rOBM], "OBM is right-angled at B: the square on OM equals the squares on OB, BM")
    x = t.step("ax.trans", [qMO, qOB], f"so the squares on O{k}, {k}M together equal the squares on OB, BM together")
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [t.g("h3")], "AM equals MB, so the squares on them are equal")],
               "put the square on AM for the square on MB", out=sq("B", "M"))
    x = t.step("ax.subst", [x, qMA], f"put the squares on A{k}, {k}M for the square on AM", out=sq("A", "M"))
    if merge == "D on AO":
        return t.step("ax.cancel", [x], "take the square on DM from both: the square on OD equals the squares on AD, OB")
    x = t.step("ax.cancel", [x], "take the square on KM from both: the square on OK equals the squares on AK, OB")
    x = t.step("ax.subst", [qDO, x], "put the squares on AK, OB for the square on OK: the square on OD equals the squares on AK, KD, OB",
               out=sq("O", "K"))
    return t.step("ax.subst", [x, qDA], "the squares on AK, KD are the square on AD: the square on OD equals the squares on AD, OB",
                  out=sq("A", "K"))


def _chord(t, near, merge, O, B, D, Pp, Q, sDO):
    """The middle point H of PQ (O itself, where PQ passes through O), PH equal to HQ, and the square on HD
    equal to the squares on AD, HP. Returns (H, PH = HQ, that step)."""
    sq = P.sq
    t.step("rec.on_line", [O, Pp, Q] + ([t.g("l5")] if merge == "PQ through O" else []),
                "PQ passes through the centre O" if merge == "PQ through O" else "PQ does not pass through the centre O",
                decision=(["PQ", "none"], "whether the chord PQ passes through the centre"))
    rP = t.step("def.circle", [t.g("kO"), O, B, Pp], "P is on the circle: OP equals OB")
    rQ = t.step("def.circle", [t.g("kO"), O, B, Q], "Q is on the circle: OQ equals OB")
    ePQ = t.step("ax.trans", [rP, rQ], "so OP equals OQ")
    if merge == "PQ through O":
        # O is the middle point of PQ
        y = t.step("lem.sq_of_equal", [rP], "OP equals OB, so the squares on them are equal")
        sOD = t.step("ax.subst", [sDO, y], "put the square on OP for the square on OB: the square on OD equals the squares on AD, OP",
                     out=sq("B", "O"))
        return O, ePQ, sOD
    # H bisects PQ, and OH is at right angles to it
    H = t.tool("c.I10", [Pp, Q], "H", "bisect the chord PQ at H")
    eH = pick(H, H.value["facts"][0])
    for a_ in "PQH":
        t.step("g.join", [O, t.points[a_]], f"join O{a_}")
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
    return H, eH, t.step("ax.cancel", [x], "take the square on OH from both: the square on HD equals the squares on AD, HP")


def _trace(near, shape, merge=None):
    g = _figure(near, shape, merge)
    t, (O, A, B, C, N, D, Pp, Q) = setup(g, *"OABCNDPQ")
    M = t.g("M") if "M" in g else None
    t.step("rec.ray", [Pp, Q, D], "D lies on QP produced beyond P" if near == "P" else "D lies on PQ produced beyond Q",
           decision=(["same", "opposite"], "whether the chord produced meets MN beyond P or beyond Q"))
    t.step("rec.on_line", [D, A, B] + ([t.g("l1")] if merge == "D at M" else []),
           "D is on AB: it is the middle point of AB" if merge == "D at M" else "D is not on AB",
           decision=(["AB", "none"], "whether the chord produced meets MN at the middle point of AB"))
    sDO = _square_on_DO(t, merge, O, A, B, C, M, N, D)
    H, eH, sHD = _chord(t, near, merge, O, B, D, Pp, Q, sDO)
    # the circle about the triangle APQ, and DA at right angles to the straight line from its centre to A
    if shape == "PAQ right":
        Cn, Ec, eAP, rDAE, kE, ons = _centre_on_PQ(t, A, Pp, Q, D, H, eH, sHD)
    else:
        Cn, Ec, eAP, eAE, ePE, rDAE, kE, ons = _centre(t, near, shape, A, Pp, Q, D, H, eH, sHD)
    # the angles
    if shape == "AQP right":
        x = t.step("fig.same_angle", [Pp, A, D, Ec], "E is on AP, so the angle DAE is the angle DAP")
        x = t.step("ax.trans", [rDAE, x], "so the angle DAP is a right angle")
        y = t.step("I.13", [A, Q, D, Pp], "AQ stands on the straight line DP: the angles AQD, AQP together equal two right angles")
        y = t.step("ax.subst", [y, t.g("h5")], "the angle AQP is a right angle", out=ang("A", "Q", "P"))
        y = t.step("ax.cancel", [y], "take a right angle from both: the angle AQD is a right angle")
        t.step("ax.trans", [x, y], "both are right angles: the angle DAP equals the angle AQD")
        return g, t
    t.step("g.join", [A, Pp], "join AP")
    if near == "Q":
        t.step("rec.between", [A, D, Pp, Ec], f"{'AP lies within the angle DAE: the angle AQP is obtuse' if shape == 'AQP obtuse' else f'A{Cn} lies within the angle DAP: the angle AQP is acute'}",
               decision=([f"A{Cn}", "AP"], f"whether A{Cn} lies within the angle DAP or AP within the angle DA{Cn}: the angle AQP acute or obtuse"))
    if shape == "AQP obtuse":
        _obtuse(t, A, D, Pp, Q, Ec, eAP, eAE, ePE, rDAE)
        return g, t
    # the angle AQP is acute: the angle at the centre on AP is double it, and with the two angles at the base
    # of the isosceles triangle on AP it makes two right angles
    ons = {"P": ons["P"], "Q": ons["Q"]}
    if shape == "PAQ right":
        dbl = angle_at_centre_double_angle_at_circumference_on_diameter(
            t, kE, Ec, A, Q, Pp, A, ons=ons,
            reason="QP is a diameter: the angle PHA at the centre is double the angle PQA at the circumference")
    elif shape == "APQ right":
        dbl = angle_at_centre_double_angle_at_circumference_on_diameter(
            t, kE, Ec, A, Q, A, Pp, ons=ons,
            reason="QA is a diameter: the angle AEP at the centre is double the angle AQP at the circumference")
    else:
        dbl = angle_at_centre_double_angle_at_circumference(
            t, kE, Ec, A, Q, A, Pp, ons=ons,
            reason="the angle AEP at the centre is double the angle AQP at the circumference on the same base AP")
    i1 = t.step("I.5", [eAP], f"{Cn}A equals {Cn}P, so the angles {Cn}AP and {Cn}PA are equal")
    x = t.step("I.32.sum", [A, Ec, Pp], f"the three angles of the triangle A{Cn}P together equal two right angles")
    x = t.step("ax.subst", [x, i1], f"put the angle {Cn}AP for its equal {Cn}PA", out=ang("A", "P", Cn))
    x = t.step("ax.subst", [x, dbl], f"put twice the angle AQP for the angle A{Cn}P", out=ang("A", Cn, "P"))
    sumQ = t.step("ax.halves", [x], f"halves of equals: the angles AQP, {Cn}AP together are a right angle")
    if near == "P":
        y = t.step("fig.ang_sum", [D, A, Ec, Pp], f"AP lies within the angle DA{Cn}, so that angle is made up of DAP and PA{Cn}")
        y = t.step("ax.subst", [y, rDAE], f"the angle DA{Cn} is a right angle: the angles DAP, PA{Cn} together are a right angle", out=ang("D", "A", Cn))
        x = t.step("ax.trans", [y, sumQ], f"so the angles DAP, PA{Cn} together equal the angles AQP, {Cn}AP together")
        x = t.step("ax.cancel", [x], f"take the angle PA{Cn} from both: the angle DAP equals the angle AQP")
        y = t.step("fig.same_angle", [Pp, Q, A, D], "D is on QP produced, so the angle AQD is the angle AQP")
        t.step("ax.trans", [x, y], "so the angle DAP equals the angle AQD")
    else:
        y = t.step("fig.ang_sum", [D, A, Pp, Ec], f"A{Cn} lies within the angle DAP, so that angle is made up of DA{Cn} and {Cn}AP")
        y = t.step("ax.subst", [y, rDAE], f"the angle DA{Cn} is a right angle: the angle DAP is a right angle and the angle {Cn}AP together", out=ang("D", "A", Cn))
        x = t.step("I.13", [A, Q, D, Pp], "AQ stands on the straight line DP: the angles AQD, AQP together equal two right angles")
        x = t.step("ax.subst", [x, sumQ], f"one right angle is the angles AQP, {Cn}AP together: the angles AQD, AQP together equal a right angle and the angles AQP, {Cn}AP", out="R")
        x = t.step("ax.cancel", [x], f"take the angle AQP from both: the angle AQD equals a right angle and the angle {Cn}AP together")
        t.step("ax.trans", [y, x], "so the angle DAP equals the angle AQD")
    return g, t


def _centre(t, near, shape, A, Pp, Q, D, H, eH, sHD):
    """The circle about the triangle APQ, its centre E, with EA, EP, EQ equal and EH at right angles to PQ; then
    the angle DAE right. Returns ("E", E, EA = EP, EA = EQ, EP = EQ, the angle DAE right, the circle, the steps
    putting P and Q on it)."""
    sq = P.sq
    if shape in ("APQ right", "AQP right"):
        # the angle at P (or Q) is right: the centre is the middle point of the side opposite it
        v, o = (Pp, Q) if shape == "APQ right" else (Q, Pp)
        vn, on = v.value["pt"], o.value["pt"]
        t.plan(CENTRE[0], CENTRE[0][1], CENTRE[1],
               f"the angle A{vn}{on} is given right: the centre of the circle about the triangle APQ is the middle point of A{on}")
        kE, E, _, ons = circle_described_about_triangle(t, A, o, v, f"describe the circle about the triangle APQ: its centre E is the middle point of A{on}",
                                                        right=t.g("h5"))
    else:
        t.plan(CENTRE[0], CENTRE[0][0], CENTRE[1],
               "no angle of the triangle APQ is given right: the centre of the circle about it is where the straight lines "
               "at right angles to two sides at their middle points meet")
        kE, E, _, ons = circle_described_about_triangle(t, A, Pp, Q, "describe the circle about the triangle APQ, with centre E")
    assert E.value["pt"] == "E"
    eAP = t.step("def.circle", [kE, E, A, Pp, ons["P"]], "P is on the circle: EP equals EA")
    eAE = t.step("def.circle", [kE, E, A, Q, ons["Q"]], "Q is on the circle: EQ equals EA")
    ePE = t.step("ax.trans", [eAP, eAE], "EP and EQ both equal EA: EP equals EQ")
    # EH is at right angles to PQ
    h = H.value["pt"]
    if not t.drawn("E", h):
        t.step("g.join", [E, H], f"join E{h}")
    cHE = t.step("ax.common", [H, E], f"{h}E is common to the triangles P{h}E and Q{h}E")
    x = t.step("I.8", [eH, cHE, ePE], f"P{h}, {h}E equal Q{h}, {h}E and the bases EP, EQ are equal: the angles P{h}E and Q{h}E are equal")
    x = t.step("def.right", [x, Pp, H, Q, E], f"E{h} stands on PQ making the adjacent angles E{h}P, E{h}Q equal: each is a right angle")
    rEHP, rEHQ = pick(x, eq([ang("E", h, "P")], ["R"])), pick(x, eq([ang("E", h, "Q")], ["R"]))
    # DA is at right angles to EA
    Nr = Pp if near == "P" else Q
    rEHN = rEHP if near == "P" else rEHQ
    x = t.step("fig.same_angle", [Nr, H, E, D], f"D is on {h}{near} produced, so the angle E{h}D is the angle E{h}{near}")
    rEHD = t.step("ax.trans", [rEHN, x], f"so the angle E{h}D is a right angle")
    t.step("g.join", [D, E], "join DE")
    qDE = t.step("I.47", [rEHD], f"E{h}D is right-angled at {h}: the square on ED equals the squares on E{h}, {h}D")
    qPE = t.step("I.47", [rEHP], f"E{h}P is right-angled at {h}: the square on EP equals the squares on E{h}, {h}P")
    x = t.step("ax.subst", [qDE, sHD], f"put the squares on AD, {h}P for the square on {h}D", out=sq("D", h))
    x = t.step("ax.subst", [x, qPE], f"the squares on E{h}, {h}P are the square on EP: the square on ED equals the squares on AD, EP",
               out=sq("E", h))
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [eAP], "EP equals EA, so the squares on them are equal")],
               "put the square on EA for the square on EP: the square on ED equals the squares on DA, AE", out=sq("E", "P"))
    rDAE = t.step("I.48", [x], "the square on ED equals the squares on DA, AE: the angle DAE is a right angle")
    return "E", E, eAP, eAE, ePE, rDAE, kE, ons


def _centre_on_PQ(t, A, Pp, Q, D, H, eH, sHD):
    """The angle PAQ is given right: the centre of the circle about the triangle APQ is H, the middle point of PQ,
    as far from A as from P and Q; then the angle DAH is right. Returns ("H", H, HA = HP, the angle DAH right,
    the circle, the steps putting P and Q on it)."""
    t.plan(CENTRE[0], CENTRE[0][1], CENTRE[1],
           "the angle PAQ is given right: the centre of the circle about the triangle APQ is H, the middle point of PQ")
    t.step("g.join", [A, H], "join AH")
    eA = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(
        t, Pp, A, Q, H, eH, t.g("h5"), "the angle PAQ is a right angle and H is the middle point of PQ: HA equals HP")
    eQ = t.step("ax.trans", [eA, eH], "HA equals HP, and HP equals HQ: so HA equals HQ")
    k = t.step("g.circle", [H, A], "with centre H and distance HA describe a circle")
    oP = t.step("def.circle", [k, H, A, Pp, eA], "HP equals HA, the radius: so P is on the circle")
    oQ = t.step("def.circle", [k, H, A, Q, eQ], "HQ equals HA, the radius: so Q is on the circle")
    x = t.step("ax.subst", [sHD, t.step("lem.sq_of_equal", [eA], "HA equals HP, so the squares on them are equal")],
               "put the square on HA for the square on HP: the square on HD equals the squares on DA, AH", out=P.sq("H", "P"))
    rDAH = t.step("I.48", [x], "the square on HD equals the squares on DA, AH: the angle DAH is a right angle")
    return "H", H, eA, rDAH, k, {"P": oP, "Q": oQ}


def _obtuse(t, A, D, Pp, Q, E, eAP, eAE, ePE, rDAE):
    """The angle AQP obtuse (D beyond Q): E lies beyond AP from Q, and the isosceles triangles on EA, EP, EQ
    make the angles AQD, EAP together a right angle."""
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


def solve():
    out = [_trace(*c) for c in CONFIGS]
    return out[0][0], [("square_on_the_tangent", t) for _, t in out]
