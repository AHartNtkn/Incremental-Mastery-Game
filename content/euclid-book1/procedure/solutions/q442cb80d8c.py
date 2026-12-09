KIND = "relation"

# The circle with centre O drawn through A; the straight line MN, less than its diameter; the point P. What is
# asked: two chords equal to MN can be drawn through P, unless P lies within the circle about O that the chords
# equal to MN touch.
#
# A chord AC equal to MN is fitted in the circle (IV.1, by I.3), and OD is drawn perpendicular to it; every chord
# as far from the centre as AC is equal to it (lem:equally_distant_chords_equal), so the chords through P equal to
# MN are found as the tangents from P to the circle with centre O through D (III.17's construction, by I.11 and
# I.4). Where the steps differ with P:
# - within the given circle and without the circle through D: each tangent, produced both ways beyond P and
#   beyond its contact, is a chord through P;
# - on the given circle: the circle about O through P is the given circle itself, and P is one end of each chord;
# - without the given circle: each chord lies between P and the far side of the circle, so its nearer end is
#   marked on the tangent itself;
# - on the circle through D (stated as a given, with the chord AC and the perpendicular OD that name that circle):
#   the two tangents are one, the line at right angles to OP at P, and the one chord is it;
# - within the circle through D, P not the centre: no chord through P equals MN. A chord through P either passes
#   through O (a diameter, greater than MN), or is at right angles to OP (its distance from the centre is OP,
#   less than OD), or neither (the perpendicular on it from O is less than OP, so less than OD); each, supposed
#   equal to MN, would be as far from the centre as AC (lem:equal_chords_equally_distant);
# - at the centre (stated as a given: the given point is O): every chord through it is a diameter, greater than
#   MN.

import math

O0, RAD, LEN = (0.50, 0.45), 0.30, 0.42
DIST = math.sqrt(RAD * RAD - (LEN / 2) ** 2)      # the distance from O of a chord equal to MN
A0 = (O0[0] + RAD * math.cos(math.radians(200)), O0[1] + RAD * math.sin(math.radians(200)))
M0 = (0.10, 0.93)
N0 = (M0[0] + LEN * math.cos(math.radians(-8)), M0[1] + LEN * math.sin(math.radians(-8)))

WHERE = (["at its centre", "within it, not at its centre", "on it", "without it"],
         "where the given point P lies with respect to the given circle")
INNER = (["without it", "on it", "within it"], "where P lies with respect to the circle with centre O through D")


def _pol(c, rad, deg):
    return (c[0] + rad * math.cos(math.radians(deg)), c[1] + rad * math.sin(math.radians(deg)))


def _line_circle(c, r, p, q):
    """Where the straight line pq meets the circle (centre c, radius r): the two meeting points, the one on the
    side of q first."""
    d = (q[0] - p[0], q[1] - p[1])
    n = math.hypot(*d)
    u = (d[0] / n, d[1] / n)
    w = (p[0] - c[0], p[1] - c[1])
    b = w[0] * u[0] + w[1] * u[1]
    h = math.sqrt(b * b - (w[0] ** 2 + w[1] ** 2 - r * r))
    return [(p[0] + (-b + s) * u[0], p[1] + (-b + s) * u[1]) for s in (h, -h)]


# the places of the chord AC equal to MN and of the foot D of the perpendicular from O on it
_B0 = (2 * O0[0] - A0[0], 2 * O0[1] - A0[1])
_u = ((_B0[0] - A0[0]) / (2 * RAD), (_B0[1] - A0[1]) / (2 * RAD))
_a = LEN * LEN / (2 * RAD)
_h = math.sqrt(LEN * LEN - _a * _a)
C0 = (A0[0] + _a * _u[0] + _h * _u[1], A0[1] + _a * _u[1] - _h * _u[0])
D0 = ((A0[0] + C0[0]) / 2, (A0[1] + C0[1]) / 2)


def _givens(P0=None, on=None):
    """The circle with centre O through A, the straight line MN less than its diameter, and the point P at P0
    (none where the given point is the centre); `on`, the circles P is stated to lie on."""
    g = {"O": pt("O", *O0), "A": pt("A", *A0), "M": pt("M", *M0), "N": pt("N", *N0)}
    if P0 is not None:
        g["P"] = dict(pt("P", *P0), on=on) if on else pt("P", *P0)
    g.update(segs("MN"))
    g.update(k={"circle": ["O", "A"]}, h1=gt([seg("O", "A"), seg("O", "A")], [seg("M", "N")]))
    return g


def _chord_and_inner(t, O, A, M, N):
    """Fit in the circle a chord AC equal to MN (IV.1, by I.3), let fall OD perpendicular to it, and describe the
    circle with centre O through D. Returns its refs by name."""
    kk = t.g("k")
    ray = t.produce(A, O, "produce AO beyond O")
    B = t.step("g.mark", [kk, ray, O, A], "mark B where AO produced meets the circle: AB is a diameter", result=pt("B", *_B0))
    eB = t.step("def.circle", [kk, O, A, B], "B is on the circle, so OB equals OA")
    s = t.step("fig.seg_sum", [A, O, B], "O is on AB: AB is AO and OB together")
    s = t.step("ax.subst", [s, eB], "OB equals OA: AB is twice OA", out=seg("B", "O"))
    s = t.step("ax.subst", [t.g("h1"), s], "twice OA is greater than MN, and AB is twice OA: AB is greater than MN",
               result=gt([seg("A", "B")], [seg("M", "N")]))
    E = t.tool("c.I3.on", [B, A, M, N, s], "E", "from AB, the greater, cut off AE equal to MN")
    eE = pick(E, P.facts_of(E.value)[0])
    cA = t.step("g.circle", [A, E], "with centre A and distance AE describe a circle")
    C = t.step("g.mark", [cA, kk, A, E, O], "mark C where the two circles meet", result=pt("C", *C0))
    eC = t.step("def.circle", [cA, A, E, C], "C is on the circle with centre A through E, so AC equals AE")
    t.step("g.join", [A, C], "join AC: a chord of the circle")
    eAC = t.step("ax.trans", [eC, eE], "AC equals AE and AE equals MN: the chord AC equals MN")
    D = t.tool("c.I12", [O, A, C], "D", "from O draw OD perpendicular to AC")
    rD = pick(D, P.facts_of(D.value)[0])
    cD = t.step("g.circle", [O, D], "with centre O and distance OD, the distance of the chord AC from the centre, "
                "describe a circle: a chord through P equal to MN is sought as a straight line touching it")
    return dict(kk=kk, C=C, eAC=eAC, D=D, rD=rD, cD=cD)


def _tangent_chords(case, rp, deg):
    """P without the circle through D, at the distance rp from O in the direction deg: the two tangents from P to
    that circle, each produced to a chord of the given circle through P. `case` is where P lies with respect to
    the given circle: "within it, not at its centre", "on it" or "without it"."""
    P0 = _pol(O0, rp, deg)
    on_given = case == "on it"
    g = _givens(P0, on=[{"circle": ["O", "A"]}] if on_given else None)
    first = "P" if on_given else "X"
    g["goal"] = [eq([seg(first, "Y" if not on_given else "X")], [seg("M", "N")]),
                 eq([seg("P" if on_given else "U", "U" if on_given else "V")], [seg("M", "N")])]
    t, (O, A, M, N, Pp) = setup(g, *"OAMNP")
    t.plan(WHERE[0], case, WHERE[1], {
        "within it, not at its centre": "P lies within the given circle",
        "on it": "P lies on the given circle (given)",
        "without it": "P lies without the given circle"}[case])
    r = _chord_and_inner(t, O, A, M, N)
    kk, C, eAC, D, rD, cD = (r[x] for x in ("kk", "C", "eAC", "D", "rD", "cD"))
    if case == "within it, not at its centre":
        t.plan(INNER[0], "without it", INNER[1],
               "P lies without the circle with centre O through D: two tangents to it can be drawn from P, and each, "
               "produced both ways, is a chord through P")
    # the places the construction marks
    up = ((P0[0] - O0[0]) / rp, (P0[1] - O0[1]) / rp)
    F0 = (O0[0] + DIST * up[0], O0[1] + DIST * up[1])
    hh = math.sqrt(rp * rp - DIST * DIST)
    G0 = (F0[0] - hh * up[1], F0[1] + hh * up[0])           # on the left of O to P
    L0 = (F0[0] + hh * up[1], F0[1] - hh * up[0])
    on = lambda X0: (O0[0] + DIST * (X0[0] - O0[0]) / rp, O0[1] + DIST * (X0[1] - O0[1]) / rp)
    # the tangents from P to the circle through D (III.17's construction)
    jOP = t.step("g.join", [O, Pp], "join OP")
    F = t.step("g.mark", [cD, jOP, O, D, Pp], "mark F where OP meets the circle with centre O through D", result=pt("F", *F0))
    if on_given:
        cP, cPt, cname = kk, A, "the given circle"
    else:
        cP = t.step("g.circle", [O, Pp], "with centre O and distance OP describe a circle")
        cPt, cname = Pp, "the circle with centre O through P"
    K = free_point(t, "c.I11", [F, O, Pp], "K", "at F draw FK at right angles to OP", avoid=[G0, L0], past=[G0])
    jFK = t.step("g.join", [F, K], "join FK")
    G = t.step("g.mark", [cP, jFK, O, cPt, F, K], f"mark G where FK meets {cname}", result=pt("G", *G0))
    rK = pick(K, P.facts_of(K.value)[0])
    a = t.step("fig.same_angle", [K, F, O, G], "G is on FK: the angle OFG is the angle OFK")
    rG = t.step("ax.trans", [a, rK], "so the angle OFG is a right angle")
    ray2 = t.produce(K, F, "produce KF beyond F")
    Lp = t.step("g.mark", [cP, ray2, O, cPt, K, F], f"mark L where KF produced meets {cname}", result=pt("L", *L0))
    s = t.step("I.13", [O, F, G, Lp], "OF stands on the straight line GL: the angles OFG and OFL together equal two right angles")
    s = t.step("ax.subst", [s, rG], "the angle OFG is a right angle", out=ang("O", "F", "G"))
    rL = t.step("ax.cancel", [s], "take one right angle from both: the angle OFL is a right angle")
    eF = t.step("def.circle", [cD, O, D, F], "F is on the circle with centre O through D, so OF equals OD")

    def chord(X_, n_foot, n_x, n_y, rX):
        """Join OX_ (X_ on the circle about O through P) meeting the circle through D at the foot; the tangent from
        P at the foot, produced to the given circle, is a chord through P equal to MN."""
        x, f = X_.value["pt"], n_foot
        H0 = on(t.coords[x])
        jOX = t.step("g.join", [O, X_], f"join O{x}")
        H = t.step("g.mark", [cD, jOX, O, D, X_], f"mark {f} where O{x} meets the circle with centre O through D", result=pt(f, *H0))
        jPH = t.step("g.join", [Pp, H], f"join P{f}")
        eH = t.step("def.circle", [cD, O, D, H], f"{f} is on the circle with centre O through D, so O{f} equals OD")
        eOH_OF = t.step("ax.trans", [eH, eF], f"O{f} and OF both equal OD, so O{f} equals OF")
        if on_given:
            eX = equal_radii(t, kk, O, A, X_, Pp)
        else:
            eX = t.step("def.circle", [cP, O, Pp, X_], f"{x} is on the circle with centre O through P, so O{x} equals OP")
        a1 = t.step("fig.same_angle", [X_, O, Pp, H], f"{f} is on O{x}: the angle PO{f} is the angle PO{x}")
        a2 = t.step("fig.same_angle", [Pp, O, X_, F], f"F is on OP: the angle {x}OF is the angle {x}OP")
        e = t.step("ax.trans", [a1, a2], f"so the angle PO{f} equals the angle {x}OF: the angle at O is common to the triangles PO{f}, {x}OF")
        s = t.step("I.4", [eOH_OF, eX, e],
                   f"O{f}, OP equal OF, O{x}, and contain the same angle: the triangles PO{f} and {x}OF are equal in every respect")
        an = pick(s, eq([ang("O", "F", x)], [ang("O", f, "P")]))
        rH = t.step("ax.trans", [an, rX], f"so the angle O{f}P is a right angle: P{f} is at right angles to O{f}")
        X1, X2 = _line_circle(O0, RAD, H0, P0)
        if on_given:
            # P is one end of the chord: the other is where PH produced beyond H meets the circle
            rayH = t.produce(Pp, H, f"produce P{f} beyond {f}")
            Yc = t.step("g.mark", [kk, rayH, O, A, Pp, H], f"mark {n_x} where P{f} produced meets the circle", result=pt(n_x, *X2))
            e2 = equally_distant_chords_equal(t, kk, O, A, Pp, Yc, A, C, H, D, rH, rD, eH,
                                              reason=f"P{n_x} and AC are chords whose distances O{f}, OD from the centre are equal: P{n_x} equals AC")
            return t.step("ax.trans", [e2, eAC], f"P{n_x} equals AC, and AC equals MN: the chord P{n_x} from P equals MN")
        if case == "without it":
            # P is without the circle and the contact within it: the nearer end of the chord is on PH itself
            Xc = t.step("g.mark", [kk, jPH, O, A, Pp, H], f"mark {n_x} where P{f} meets the circle", result=pt(n_x, *X1))
        else:
            rayP = t.produce(H, Pp, f"produce {f}P beyond P")
            Xc = t.step("g.mark", [kk, rayP, O, A, H, Pp], f"mark {n_x} where {f}P produced meets the circle", result=pt(n_x, *X1))
        rayH = t.produce(Pp, H, f"produce P{f} beyond {f}")
        Yc = t.step("g.mark", [kk, rayH, O, A, Pp, H], f"mark {n_y} where P{f} produced meets the circle", result=pt(n_y, *X2))
        a4 = t.step("fig.same_angle", [Pp, H, O, Xc], f"{n_x} is on {f}P: the angle O{f}{n_x} is the angle O{f}P")
        rHX = t.step("ax.trans", [a4, rH], f"so the angle O{f}{n_x} is a right angle")
        e2 = equally_distant_chords_equal(t, kk, O, A, Xc, Yc, A, C, H, D, rHX, rD, eH,
                                          reason=f"{n_x}{n_y} and AC are chords whose distances O{f}, OD from the centre are equal: {n_x}{n_y} equals AC")
        through = "through P" if case != "without it" else "on a straight line through P"
        return t.step("ax.trans", [e2, eAC], f"{n_x}{n_y} equals AC, and AC equals MN: the chord {n_x}{n_y} {through} equals MN")

    if on_given:
        chord(G, "H", "X", None, rG)
        chord(Lp, "Q", "U", None, rL)
    else:
        chord(G, "H", "X", "Y", rG)
        chord(Lp, "Q", "U", "V", rL)
    return g, t


def _on_inner():
    """P on the circle that the chords equal to MN touch, stated as a given: the chord AC equal to MN, OD
    perpendicular to it, and P on the circle with centre O through D. The two tangents from P are one, the
    straight line at right angles to OP at P, and the one chord through P equal to MN lies on it."""
    P0 = _pol(O0, DIST, 80)
    k2 = {"circle": ["O", "D"]}
    g = _givens(P0, on=[k2])
    g["C"] = dict(pt("C", *C0), on=[{"circle": ["O", "A"]}])
    g["D"] = pt("D", *D0)
    g.update(segs("AC", "OD"))
    g.update(k2=k2, h2=eq([seg("A", "C")], [seg("M", "N")]), h3=eq([ang("O", "D", "A")], ["R"]),
             l1=P.line_fact("A", "D", "C"))
    t, (O, A, M, N, Pp, C, D) = setup(g, *"OAMNPCD")
    t.goal = eq([seg("X", "Y")], [seg("M", "N")])
    kk = t.g("k")
    t.plan(WHERE[0], "within it, not at its centre", WHERE[1], "P lies within the given circle")
    t.plan(INNER[0], "on it", INNER[1],
           "P lies on the circle with centre O through D (given): the two tangents from P are one, so the chord through "
           "P is drawn at right angles to OP, where its distance from the centre is OP, equal to OD")
    up = ((P0[0] - O0[0]) / DIST, (P0[1] - O0[1]) / DIST)
    hx = math.sqrt(RAD * RAD - DIST * DIST)
    X0 = (P0[0] - hx * up[1], P0[1] + hx * up[0])
    Y0 = (P0[0] + hx * up[1], P0[1] - hx * up[0])
    k0 = P.WANT["c.I11"]([g["P"], g["P"], g["O"]], "K")[0]
    if math.dist(k0, X0) > math.dist(k0, Y0):
        X0, Y0 = Y0, X0           # X on the side of P that K is taken on
    t.step("g.join", [O, Pp], "join OP")
    K = free_point(t, "c.I11", [Pp, Pp, O], "K", "at P draw PK at right angles to OP", avoid=[X0, Y0], past=[X0])
    jPK = t.step("g.join", [Pp, K], "join PK")
    X = t.step("g.mark", [kk, jPK, O, A, Pp, K], "mark X where PK meets the circle", result=pt("X", *X0))
    ray = t.produce(K, Pp, "produce KP beyond P")
    Y = t.step("g.mark", [kk, ray, O, A, K, Pp], "mark Y where KP produced meets the circle", result=pt("Y", *Y0))
    rK = pick(K, P.facts_of(K.value)[0])
    a = t.step("fig.same_angle", [K, Pp, O, X], "X is on PK: the angle OPX is the angle OPK")
    rX = t.step("ax.trans", [a, rK], "so the angle OPX is a right angle: OP is the distance of the chord XY from the centre")
    eP = t.step("def.circle", [t.g("k2"), O, D, Pp], "P is on the circle with centre O through D (given), so OP equals OD")
    e2 = equally_distant_chords_equal(t, kk, O, A, X, Y, A, C, Pp, D, rX, t.g("h3"), eP,
                                      reason="XY and AC are chords whose distances OP, OD from the centre are equal: XY equals AC")
    t.step("ax.trans", [e2, t.g("h2")], "XY equals AC, and AC equals MN (given): the chord XY through P equals MN")
    return g, t


def _diameter_argument(sub, args, u, v, h1):
    """In the supposed figure, the chord uv through the centre O supposed equal to MN (args[0]): uv is twice the
    radius, greater than MN (h1)."""
    U_, V_, O_, A_ = (sub.g(x) for x in (u, v, "O", "A"))
    k = sub.g("k")
    s = sub.step("fig.seg_sum", [U_, O_, V_], f"O is on {u}{v}: {u}{v} is {u}O and O{v} together")
    eu = sub.step("def.circle", [k, O_, A_, U_], f"{u} is on the circle, so O{u} equals OA")
    ev = sub.step("def.circle", [k, O_, A_, V_], f"{v} is on the circle, so O{v} equals OA")
    s = sub.step("ax.subst", [s, eu], f"O{u} equals OA", out=seg(u, "O"))
    s = sub.step("ax.subst", [s, ev], f"and O{v} equals OA: {u}{v} is twice OA", out=seg("O", v))
    s = sub.step("ax.subst", [h1, s], f"twice OA is greater than MN, and {u}{v} is twice OA: {u}{v} would be greater than MN",
                 result=gt([seg(u, v)], [seg("M", "N")]))
    sub.step("ax.absurd", [args[0], s], f"{u}{v} would be both equal to MN and greater than it: impossible")


def _fig(points, **rest):
    f = {n: (dict(pt(n, *at), on=[{"circle": ["O", "A"]}]) if on else pt(n, *at)) for n, (at, on) in points.items()}
    f["k"] = {"circle": ["O", "A"]}
    f.update(rest)
    return f


def _within_inner():
    """P within the circle through D, not at the centre: no chord through P equals MN."""
    rp, deg = 0.12, 80
    P0 = _pol(O0, rp, deg)
    g = _givens(P0)
    t, (O, A, M, N, Pp) = setup(g, *"OAMNP")
    t.goal = [["not", eq([seg("S", "T")], [seg("M", "N")])], ["not", eq([seg("U", "V")], [seg("M", "N")])],
              ["not", eq([seg("X", "Y")], [seg("M", "N")])]]
    t.plan(WHERE[0], "within it, not at its centre", WHERE[1], "P lies within the given circle, and is not its centre")
    r = _chord_and_inner(t, O, A, M, N)
    eAC, D, rD, cD = r["eAC"], r["D"], r["rD"], r["cD"]
    t.plan(INNER[0], "within it", INNER[1],
           "P lies within the circle with centre O through D: a chord through P passes through the centre, or is at "
           "right angles to OP, or neither, and each kind is shown not to equal MN")
    up = ((P0[0] - O0[0]) / rp, (P0[1] - O0[1]) / rp)
    ray = t.produce(O, Pp, "produce OP beyond P")
    F = t.step("g.mark", [cD, ray, O, D, O, Pp], "mark F where OP produced meets the circle with centre O through D",
               result=pt("F", *_pol(O0, DIST, deg)))
    w = t.step("ax.whole_part_seg", [O, Pp, F], "P is on OF: OF, the whole, is greater than OP, its part")
    eF = t.step("def.circle", [cD, O, D, F], "F is on the circle with centre O through D, so OF equals OD")
    gD = t.step("ax.subst", [w, eF], "OF equals OD: OD is greater than OP", out=seg("F", "O"))
    h1 = t.g("h1")
    base = {"O": (O0, False), "A": (A0, False), "M": (M0, False), "N": (N0, False), "C": (C0, True), "D": (D0, False),
            "P": (P0, False)}

    # a chord ST through P at right angles to OP: its distance from the centre is OP
    hs = math.sqrt(RAD * RAD - rp * rp)
    S0, T0 = (P0[0] - hs * up[1], P0[1] + hs * up[0]), (P0[0] + hs * up[1], P0[1] - hs * up[0])
    figA = _fig(dict(base, S=(S0, True), T=(T0, True)), **segs("MN", "AC", "OD", "ST", "OP"),
                l1=P.line_fact("A", "D", "C"), l2=P.line_fact("S", "P", "T"), r1=eq([ang("O", "P", "S")], ["R"]))

    def at_right_angles(sub, s_, args):
        q = sub.g
        e = sub.step("ax.trans", [s_, args[0]], "ST and AC would both equal MN: ST would equal AC")
        e = equal_chords_equally_distant(sub, q("k"), q("O"), q("A"), q("S"), q("T"), q("A"), q("C"), q("P"), q("D"),
                                         q("r1"), args[1], e,
                                         reason="ST and AC would be equal chords: their distances OP, OD from the centre would be equal")
        sub.step("ax.absurd", [e, args[2]], "OP would equal OD, but OD is greater than OP: impossible")
    t.suppose(eq([seg("S", "T")], [seg("M", "N")]), figA, [eAC, rD, gD],
                   "the chord ST through P at right angles to OP: suppose it were equal to MN", at_right_angles)

    # the chord UV through P and the centre
    U0, V0 = _pol(O0, RAD, deg), _pol(O0, RAD, deg + 180)
    figB = _fig(dict(base, U=(U0, True), V=(V0, True)), **segs("MN", "UV"),
                l1=P.line_fact("U", "P", "O"), l2=P.line_fact("P", "O", "V"))
    t.suppose(eq([seg("U", "V")], [seg("M", "N")]), figB, [h1],
                   "the chord UV through P and the centre O: suppose it were equal to MN",
                   lambda sub, s_, args: _diameter_argument(sub, [s_], "U", "V", args[0]))

    # any other chord XY through P: the perpendicular OH on it falls elsewhere than at P
    wdir = math.radians(deg + 90 - 35)
    X0, Y0 = _line_circle(O0, RAD, P0, (P0[0] + math.cos(wdir), P0[1] + math.sin(wdir)))
    foot = P.WANT["c.I12"]([pt("O", *O0), pt("X", *X0), pt("Y", *Y0)], "H")[0]
    if math.dist(foot, X0) < math.dist(P0, X0):
        X0, Y0 = Y0, X0           # P between the foot and X
    figC = _fig(dict(base, X=(X0, True), Y=(Y0, True)), **segs("MN", "AC", "OD", "XY", "OP"),
                l1=P.line_fact("A", "D", "C"), l2=P.line_fact("X", "P", "Y"))

    def neither(sub, s_, args):
        q = sub.g
        O_, X_, Y_, P_ = q("O"), q("X"), q("Y"), q("P")
        H = sub.tool("c.I12", [O_, X_, Y_], "H", "from O draw OH perpendicular to XY: it falls at a point H other than P")
        rH = pick(H, P.facts_of(H.value)[0])
        e = sub.step("ax.trans", [s_, args[0]], "XY and AC would both equal MN: XY would equal AC")
        e = equal_chords_equally_distant(sub, q("k"), O_, q("A"), X_, Y_, q("A"), q("C"), H, q("D"), rH, args[1], e,
                                         reason="XY and AC would be equal chords: their distances OH, OD from the centre would be equal")
        a = sub.step("fig.same_angle", [X_, H, O_, P_], "P is on HX: the angle OHP is the angle OHX")
        rP = sub.step("ax.trans", [a, rH], "so the angle OHP is a right angle")
        s1 = sub.step("I.17", [O_, H, P_], "the angles OHP and OPH of the triangle OHP are together less than two right angles")
        s2 = sub.step("ax.subst", [s1, rP], "the angle OHP is a right angle", result=gt(["R", "R"], ["R", ang("O", "P", "H")]))
        s3 = sub.step("ax.cancel", [s2], "take one right angle from both: the angle OPH is less than a right angle")
        s4 = sub.step("ax.subst", [s3, rP], "so the angle OHP, a right angle, is greater than the angle OPH",
                      result=gt([ang("O", "H", "P")], [ang("O", "P", "H")]))
        s5 = sub.step("I.19", [s4], "the greater angle has the greater side opposite it: OP is greater than OH")
        s6 = sub.step("ax.subst", [s5, e], "OH would equal OD: OP would be greater than OD", out=seg("H", "O"))
        sub.step("ax.absurd", [s6, args[2]], "OP would be greater than OD, but OD is greater than OP: impossible")
    t.suppose(eq([seg("X", "Y")], [seg("M", "N")]), figC, [eAC, rD, gD],
                   "any other chord XY through P, neither through the centre nor at right angles to OP: suppose it "
                   "were equal to MN", neither)
    return g, t


def _at_centre():
    """The given point at the centre, stated as a given: the point is O. Every chord through it is a diameter."""
    g = _givens()
    t, (O, A, M, N) = setup(g, *"OAMN")
    t.goal = ["not", eq([seg("X", "Y")], [seg("M", "N")])]
    t.plan(WHERE[0], "at its centre", WHERE[1], "the given point is the centre O of the given circle (given)")
    X0, Y0 = _pol(O0, RAD, 70), _pol(O0, RAD, 250)
    fig = _fig({"O": (O0, False), "A": (A0, False), "M": (M0, False), "N": (N0, False), "X": (X0, True), "Y": (Y0, True)},
               **segs("MN", "XY"), l1=P.line_fact("X", "O", "Y"))
    t.suppose(eq([seg("X", "Y")], [seg("M", "N")]), fig, [t.g("h1")],
              "a chord XY through the centre O: suppose it were equal to MN",
              lambda sub, s_, args: _diameter_argument(sub, [s_], "X", "Y", args[0]))
    return g, t


def solve():
    g, t1 = _tangent_chords("within it, not at its centre", 0.262, 80)
    out = [("tangents_to_the_concentric_circle", t1)]
    for case, rp, deg, m in (("on it", RAD, 80, "tangents_to_the_concentric_circle_from_a_point_on_the_circle"),
                             ("without it", 0.40, 40, "tangents_to_the_concentric_circle_from_a_point_without")):
        g2, t2 = _tangent_chords(case, rp, deg)
        t2.goal = g2["goal"]
        out.append((m, t2))
    out.append(("the_one_tangent_at_the_point", _on_inner()[1]))
    out.append(("no_chord_through_a_point_nearer_the_centre", _within_inner()[1]))
    out.append(("every_chord_through_the_centre_a_diameter", _at_centre()[1]))
    return g, out
