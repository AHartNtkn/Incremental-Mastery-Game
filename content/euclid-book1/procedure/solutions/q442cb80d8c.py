KIND = "relation"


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


def solve():
    # the circle with centre O drawn through A; the straight line MN less than its diameter (twice OA); the point P,
    # within the circle and without the concentric circle that the chords equal to MN touch
    O0, r = (0.50, 0.45), 0.30
    L = 0.42
    A0 = (O0[0] + r * math.cos(math.radians(200)), O0[1] + r * math.sin(math.radians(200)))
    M0 = (0.10, 0.93)
    N0 = (M0[0] + L * math.cos(math.radians(-8)), M0[1] + L * math.sin(math.radians(-8)))
    P0 = (O0[0] + 0.262 * math.cos(math.radians(80)), O0[1] + 0.262 * math.sin(math.radians(80)))
    g = {"O": pt("O", *O0), "A": pt("A", *A0), "M": pt("M", *M0), "N": pt("N", *N0), "P": pt("P", *P0)}
    g.update(segs("MN"))
    k = {"circle": ["O", "A"]}
    g.update(k=k, h1=gt([seg("O", "A"), seg("O", "A")], [seg("M", "N")]))
    d = math.sqrt(r * r - (L / 2) ** 2)          # the distance of a chord equal to MN from the centre
    # the constructed points, for their places in the figure
    B0 = (2 * O0[0] - A0[0], 2 * O0[1] - A0[1])
    u = ((B0[0] - A0[0]) / (2 * r), (B0[1] - A0[1]) / (2 * r))
    E0 = (A0[0] + L * u[0], A0[1] + L * u[1])
    rp = math.dist(O0, P0)
    up = ((P0[0] - O0[0]) / rp, (P0[1] - O0[1]) / rp)
    F0 = (O0[0] + d * up[0], O0[1] + d * up[1])
    hh = math.sqrt(rp * rp - d * d)
    G0 = (F0[0] - hh * up[1], F0[1] + hh * up[0])           # on the left of O to P
    L0 = (F0[0] + hh * up[1], F0[1] - hh * up[0])
    on = lambda X0: (O0[0] + d * (X0[0] - O0[0]) / rp, O0[1] + d * (X0[1] - O0[1]) / rp)
    g["goal"] = [eq([seg("X", "Y")], [seg("M", "N")]), eq([seg("U", "V")], [seg("M", "N")])]
    t, (O, A, M, N, Pp) = setup(g, *"OAMNP")
    kk = t.g("k")
    # fit in the circle a chord AC equal to MN (IV.1): the diameter through A, and on it AE equal to MN
    ray = t.produce(A, O, "produce AO beyond O")
    B = t.step("g.mark", [kk, ray, O, A], "mark B where AO produced meets the circle: AB is a diameter", result=pt("B", *B0))
    eB = t.step("def.circle", [kk, O, A, B], "B is on the circle, so OB equals OA")
    s = t.step("fig.seg_sum", [A, O, B], "O is on AB: AB is AO and OB together")
    s = t.step("ax.subst", [s, eB], "OB equals OA: AB is twice OA", out=seg("B", "O"))
    s = t.step("ax.subst", [t.g("h1"), s], "twice OA is greater than MN, and AB is twice OA: AB is greater than MN",
               result=gt([seg("A", "B")], [seg("M", "N")]))
    E = t.tool("c.I3.on", [B, A, M, N, s], "E", "from AB, the greater, cut off AE equal to MN")
    eE = pick(E, P.facts_of(E.value)[0])
    cA = t.step("g.circle", [A, E], "with centre A and distance AE describe a circle")
    # where the circle about A meets the given circle
    dd = L
    a_ = (dd * dd) / (2 * r)
    hC = math.sqrt(dd * dd - a_ * a_)
    uo = ((O0[0] - A0[0]) / r, (O0[1] - A0[1]) / r)
    C0 = (A0[0] + a_ * uo[0] + hC * uo[1], A0[1] + a_ * uo[1] - hC * uo[0])
    C = t.step("g.mark", [cA, kk, A, E, O], "mark C where the two circles meet", result=pt("C", *C0))
    eC = t.step("def.circle", [cA, A, E, C], "C is on the circle with centre A through E, so AC equals AE")
    t.step("g.join", [A, C], "join AC: a chord of the circle")
    eAC = t.step("ax.trans", [eC, eE], "AC equals AE and AE equals MN: the chord AC equals MN")
    # the distance of such a chord from the centre, and the circle that such chords touch
    D = t.tool("c.I12", [O, A, C], "D", "from O draw OD perpendicular to AC")
    rD = pick(D, P.facts_of(D.value)[0])
    cD = t.step("g.circle", [O, D], "with centre O and distance OD describe a circle: every chord equal to MN touches it")
    t.plan(["without", "on", "within"], "without", "where P lies with respect to the circle with centre O through D",
           "P lies without the circle with centre O through D: two tangents to it can be drawn from P, and each, produced both ways, is a chord")
    # the tangents from P to the inner circle (III.17's construction)
    jOP = t.step("g.join", [O, Pp], "join OP")
    F = t.step("g.mark", [cD, jOP, O, D, Pp], "mark F where OP meets the circle with centre O through D", result=pt("F", *F0))
    cP = t.step("g.circle", [O, Pp], "with centre O and distance OP describe a circle")
    K = free_point(t, "c.I11", [F, O, Pp], "K", "at F draw FK at right angles to OP", avoid=[G0, L0], past=[G0])
    jFK = t.step("g.join", [F, K], "join FK")
    G = t.step("g.mark", [cP, jFK, O, Pp, F, K], "mark G where FK meets the circle with centre O through P", result=pt("G", *G0))
    rK = pick(K, P.facts_of(K.value)[0])
    a = t.step("fig.same_angle", [K, F, O, G], "G is on FK: the angle OFG is the angle OFK")
    rG = t.step("ax.trans", [a, rK], "so the angle OFG is a right angle")
    ray2 = t.produce(K, F, "produce KF beyond F")
    Lp = t.step("g.mark", [cP, ray2, O, Pp, K, F], "mark L where KF produced meets the circle with centre O through P", result=pt("L", *L0))
    s = t.step("I.13", [O, F, G, Lp], "OF stands on the straight line GL: the angles OFG and OFL together equal two right angles")
    s = t.step("ax.subst", [s, rG], "the angle OFG is a right angle", out=ang("O", "F", "G"))
    rL = t.step("ax.cancel", [s], "take one right angle from both: the angle OFL is a right angle")
    eF = t.step("def.circle", [cD, O, D, F], "F is on the circle with centre O through D, so OF equals OD")

    def chord(X_, n_foot, n_x, n_y, rX):
        """Join OX_ (X_ on the circle through P) meeting the inner circle at the foot; the tangent from P at the
        foot, produced both ways to the given circle, is a chord equal to MN."""
        x, f = X_.value["pt"], n_foot
        X0 = t.coords[x]
        H0 = on(X0)
        jOX = t.step("g.join", [O, X_], f"join O{x}")
        H = t.step("g.mark", [cD, jOX, O, D, X_], f"mark {f} where O{x} meets the circle with centre O through D", result=pt(f, *H0))
        t.step("g.join", [Pp, H], f"join P{f}")
        eH = t.step("def.circle", [cD, O, D, H], f"{f} is on the circle with centre O through D, so O{f} equals OD")
        eOH_OF = t.step("ax.trans", [eH, eF], f"O{f} and OF both equal OD, so O{f} equals OF")
        eX = t.step("def.circle", [cP, O, Pp, X_], f"{x} is on the circle with centre O through P, so O{x} equals OP")
        a1 = t.step("fig.same_angle", [X_, O, Pp, H], f"{f} is on O{x}: the angle PO{f} is the angle PO{x}")
        a2 = t.step("fig.same_angle", [Pp, O, X_, F], f"F is on OP: the angle {x}OF is the angle {x}OP")
        e = t.step("ax.trans", [a1, a2], f"so the angle PO{f} equals the angle {x}OF: the angle at O is common to the triangles PO{f}, {x}OF")
        s = t.step("I.4", [eOH_OF, eX, e],
                   f"O{f}, OP equal OF, O{x}, and contain the same angle: the triangles PO{f} and {x}OF are equal in every respect")
        an = pick(s, eq([ang("O", "F", x)], [ang("O", f, "P")]))
        rH = t.step("ax.trans", [an, rX], f"so the angle O{f}P is a right angle: P{f} is at right angles to O{f}")
        # the chord through P along the tangent
        X1, X2 = _line_circle(O0, r, H0, t.coords["P"])
        rayP = t.produce(H, Pp, f"produce {f}P beyond P")
        Xc = t.step("g.mark", [kk, rayP, O, A, H, Pp], f"mark {n_x} where {f}P produced meets the circle", result=pt(n_x, *X1))
        rayH = t.produce(Pp, H, f"produce P{f} beyond {f}")
        Yc = t.step("g.mark", [kk, rayH, O, A, Pp, H], f"mark {n_y} where P{f} produced meets the circle", result=pt(n_y, *X2))
        a4 = t.step("fig.same_angle", [Pp, H, O, Xc], f"{n_x} is on {f}P: the angle O{f}{n_x} is the angle O{f}P")
        rHX = t.step("ax.trans", [a4, rH], f"so the angle O{f}{n_x} is a right angle")
        e2 = s4_equally_distant_chords_equal(t, kk, O, A, Xc, Yc, A, C, H, D, rHX, rD, eH,
                                             reason=f"{n_x}{n_y} and AC are chords whose distances O{f}, OD from the centre are equal: {n_x}{n_y} equals AC")
        return t.step("ax.trans", [e2, eAC], f"{n_x}{n_y} equals AC, and AC equals MN: the chord {n_x}{n_y} through P equals MN")

    chord(G, "H", "X", "Y", rG)
    chord(Lp, "Q", "U", "V", rL)
    return g, [("tangents_to_the_concentric_circle", t)]
