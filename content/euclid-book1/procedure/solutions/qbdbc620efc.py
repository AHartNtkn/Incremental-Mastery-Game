KIND = "relation"

# Given: the circle with centre O on the diameter AT, and the circle with centre Q on the diameter BC, cutting one
# another orthogonally at P; the straight lines AT and BC (produced) at right angles at H. Asked: the circles on
# AB and TC (centres E, F, the middle points) cut one another orthogonally, their diameters AB, TC at right angles;
# and so do the circles on AC and TB (centres G, L). One of the two pairs of diameters meets at P itself (AB, TC
# when P is on H's side of OQ): for that pair the solution shows the diameters pass through P, by supposing they
# did not (they would meet at a point K as far from O and from Q as P is, I.7); the other pair meets at a point
# marked, K or N.
#
# The radii OP, QP are at right angles (the touching lines at P are, and each is at right angles to its radius), so
# the square on OQ is the squares on OP, PQ (I.47), and it is the squares on OH, HQ. Taking these with II.5 on AT
# (H within it) and II.6 on BC (H without it), the rectangle AH, HT equals the rectangle BH, HC. Turn the triangle on
# HC, HT through a right angle about H (HS along HT produced, equal to HC; HD along CH produced, equal to HT): the
# triangle HAD (half the rectangle HA, HT) equals HBS (half the rectangle HB, HC), so the triangles ABD, ABS on AB
# are equal and SD is parallel to AB (I.39); the angle HAB is the angle HSD, which is HCT (I.4). Then the angles BAH,
# CTH make a right angle: the diameters meet at right angles (I.32), and the radii EH, FH of the circles on AB, TC
# (which pass through H, the angles at H being right) are at right angles, so each touches the other circle at H.
# The pair on AC, TB likewise, with W on HT, HW equal to HB.
#
# H lies within one diameter and without the other (the rectangles could not be equal otherwise); the lettering
# takes H within AT, B nearer H than C, and the centre O on A's side of H or at H. Three figures: O apart from H;
# O at H (the centre of the first circle on the second diameter: II.5 is not there, the rectangle CO, OB is the
# square on OT, and the triangle AOD is half the square on OT); HB equal to HT (W would be T, so it is not taken).
# Each is written with P at either point where the circles meet (O at H: the two are mirror images in BC with A
# and T exchanged). The other positions are these with the letters exchanged (A with T, B with C, or the two
# circles).

import math

CASES = {
    # a = HA, t = HT, b = HB, c = HC, with a t = b c; turn: the figure's turn
    "HB less than HT": dict(a=0.36, t=0.2, b=0.15, c=0.48, turn=18.0),
    "HB greater than HT": dict(a=0.5, t=0.18, b=0.25, c=0.36, turn=18.0),
    "O at H": dict(a=0.28, t=0.28, b=0.16, c=0.49, turn=18.0),
    "HB equal to HT": dict(a=0.4, t=0.2, b=0.2, c=0.4, turn=18.0),
}
# P, the point where the circles are given to cut orthogonally, is one of the two points where they meet: the one on
# the side of OQ where H is (where AB and TC meet), or the other (where AC and TB meet)
SIDES = {"P on H's side of OQ": "AB", "P on the other side of OQ": "AC", "P on T's side of BC": "AB"}
# with O at H the figure is its own image in BC with A and T exchanged, and the lettering takes P on T's side
FIGS = [(c, sd) for c in CASES for sd in SIDES if (c == "O at H") == (sd == "P on T's side of BC")]


def _meet(p1, p2, p3, p4):
    """Where the straight lines p1p2 and p3p4 meet."""
    d1, d2 = P.sub(p2, p1), P.sub(p4, p3)
    k = P.cross(P.sub(p3, p1), d2) / P.cross(d1, d2)
    return (p1[0] + k * d1[0], p1[1] + k * d1[1])


def _points(cfg, sd):
    p = CASES[cfg]
    a, t_, b, c = p["a"], p["t"], p["b"], p["c"]
    assert abs(a * t_ - b * c) < 1e-12
    H0 = (0.0, 0.0)
    pts = {"A": (a, 0.0), "T": (-t_, 0.0), "B": (0.0, b), "C": (0.0, c), "O": ((a - t_) / 2, 0.0),
           "Q": (0.0, (b + c) / 2)}
    if cfg != "O at H":
        pts["H"] = H0
    # P: where the circles meet
    O0, Q0 = pts["O"], pts["Q"]
    r1, r2 = (a + t_) / 2, (c - b) / 2
    d = math.dist(O0, Q0)
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    h = math.sqrt(r1 * r1 - x * x)
    u = ((Q0[0] - O0[0]) / d, (Q0[1] - O0[1]) / d)
    # the meeting point where AB and TC meet (or the other, where AC and TB meet)
    K0 = _meet(pts["A"], pts["B"], pts["T"], pts["C"])
    for s_ in (1, -1):
        X = (O0[0] + x * u[0] - s_ * h * u[1], O0[1] + x * u[1] + s_ * h * u[0])
        if (math.dist(X, K0) < 1e-9) == (SIDES[sd] == "AB"):
            pts["P"] = X
    th = math.radians(p["turn"])
    rot = lambda q: (q[0] * math.cos(th) - q[1] * math.sin(th), q[0] * math.sin(th) + q[1] * math.cos(th))
    pts = {k: rot(v) for k, v in pts.items()}
    # the points the method makes, for the frame: S, D, W and the corners of the rectangles
    extra = [rot(q) for q in ((-c, 0.0), (0.0, -t_), (-b, 0.0), (a, -t_), (-c, b), (-b, c))]
    xs = [q[0] for q in list(pts.values()) + extra]
    ys = [q[1] for q in list(pts.values()) + extra]
    k = 0.8 / max(max(xs) - min(xs), max(ys) - min(ys))
    return {n: (0.1 + k * (q[0] - min(xs)), 0.1 + k * (q[1] - min(ys))) for n, q in pts.items()}


def _givens(cfg, sd):
    m = _points(cfg, sd)
    h = "O" if cfg == "O at H" else "H"
    k1, k2 = {"circle": ["O", "A"]}, {"circle": ["Q", "B"]}
    g = {n: pt(n, *m[n]) for n in m}
    g["T"] = dict(g["T"], on=[k1])
    g["C"] = dict(g["C"], on=[k2])
    g["P"] = dict(g["P"], on=[k1, k2])
    g.update(segs("AT", "C" + h))
    g.update(k1=k1, k2=k2)
    if h == "H":
        g.update(l1=P.line_fact("A", "O", "H"), l2=P.line_fact("O", "H", "T"), l3=P.line_fact("C", "Q", "B"),
                 l4=P.line_fact("Q", "B", "H"))
    else:
        g.update(l1=P.line_fact("A", "O", "T"), l2=P.line_fact("C", "Q", "B"), l3=P.line_fact("Q", "B", "O"))
    g.update(h1=["orth", "OA", "QB", "P"], h2=eq([ang("A", h, "B")], ["R"]))
    if cfg == "HB equal to HT":
        g.update(h3=eq([seg("H", "B")], [seg("H", "T")]))
    # the diameters at right angles: where they meet at P, P lies on both and the angle APT is right; elsewhere the
    # angle at their meeting point (K, N) is right
    thru = SIDES[sd]
    right1 = [P.norm(["line", "ABP"]), P.norm(["line", "TPC"]), eq([ang("A", "P", "T")], ["R"])] if thru == "AB" else \
        [eq([ang("A", "K", "T")], ["R"])]
    right2 = [P.norm(["line", "APC"]), P.norm(["line", "TBP"]), eq([ang("A", "P", "T")], ["R"])] if thru == "AC" else \
        [eq([ang("A", "N", "T")], ["R"])]
    goal = [["on", "B", "EA"], ["on", "C", "FT"]] + right1 + [["orth", "EA", "FT", h],
            ["on", "C", "GA"], ["on", "B", "LT"]] + right2 + [["orth", "GA", "LT", h]]
    g["goal"] = goal
    return g, goal


def _trace(cfg, sd):
    g, goal = _givens(cfg, sd)
    t = Trace(g)
    t.goal = goal
    R = t.points
    h = "O" if cfg == "O at H" else "H"
    k1, k2 = t.g("k1"), t.g("k2")
    A, T, O, B, C, Q, Pp, H = (R[n] for n in ("A", "T", "O", "B", "C", "Q", "P", h))
    m = t.coords
    t.plan(list(CASES), cfg, "where the centre O lies against the point H where the diameters cut, and how HB compares with HT",
           {"HB less than HT": "the centre O lies apart from H, and HB is less than HT",
            "HB greater than HT": "the centre O lies apart from H, and HB is greater than HT",
            "O at H": "the centre O of the circle on AT lies on BC produced: it is the point where the diameters cut",
            "HB equal to HT": "HB equals HT"}[cfg])
    if cfg != "O at H":
        t.step("rec.side", [O, Q, Pp, H], "P lies on the same side of OQ as H" if SIDES[sd] == "AB" else "P lies on the other side of OQ from H",
               decision=(["same", "opposite"], "which of the two points where the circles meet is P: the one on the side of OQ where H is, or the other"))
    sq, rect, q = P.sq, P.rect, P.quad
    # the names the solution gives the points it makes later: no point taken on the way takes them
    t.__dict__.setdefault("reserved", []).extend("DSWXYZEFKGLN")
    centre = cfg == "O at H"

    def at_along(frm, to, length):
        """The place at `length` from the point frm along the ray towards the point to."""
        u = P.sub(m[to], m[frm])
        n = math.hypot(*u)
        return (m[frm][0] + length * u[0] / n, m[frm][1] + length * u[1] / n)

    # the places of the points the method makes later (S, W, D and the far corners of the rectangles), which the
    # points taken freely before them keep away from
    def later():
        hT, hB, hC = (math.dist(m[h], m[n]) for n in "TBC")
        uT = P.sub(m["T"], m[h])
        uC = P.sub(m["C"], m[h])
        nT, nC = math.hypot(*uT), math.hypot(*uC)
        s_, w_ = at_along(h, "T", hC), at_along(h, "T", hB)
        d_ = (m[h][0] - hT * uC[0] / nC, m[h][1] - hT * uC[1] / nC)
        corner = lambda x, y: (x[0] + y[0] - m[h][0], x[1] + y[1] - m[h][1])
        return [s_, w_, d_, corner(m["A"], d_), corner(m["B"], s_), corner(m["C"], w_)]

    # ---- the right angles at H
    right = {}

    def rt(x, y):
        return right[frozenset((x, y))]

    right[frozenset(("A", "B"))] = t.g("h2")
    x = t.step("fig.same_angle", [B, H, A, C], f"C is on {h}B, so the angle AHC is the angle AHB".replace("H", h))
    right[frozenset(("A", "C"))] = t.step("ax.trans", [t.g("h2"), x], "so the angle AHC is a right angle".replace("H", h))
    x = t.step("I.13", [B, H, A, T], "BH stands on the straight line AT: the angles BHA, BHT together equal two right angles".replace("H", h))
    x = t.step("ax.subst", [x, t.g("h2")], "the angle BHA is a right angle".replace("H", h), out=ang("A", h, "B"))
    right[frozenset(("T", "B"))] = t.step("ax.cancel", [x], "take a right angle from both: the angle BHT is a right angle".replace("H", h))
    x = t.step("fig.same_angle", [B, H, T, C], "C is on HB, so the angle THC is the angle THB".replace("H", h))
    right[frozenset(("T", "C"))] = t.step("ax.trans", [rt("T", "B"), x], "so the angle THC is a right angle".replace("H", h))

    # ---- the radii OP, QP are at right angles
    t.step("g.join", [O, Pp], "join OP")
    t.step("g.join", [Q, Pp], "join QP")
    rOP = radius_to(t, k1, O, A, Pp, reason="P is on the circle with centre O: OP equals OA")
    rQP = radius_to(t, k2, Q, B, Pp, reason="P is on the circle with centre Q: QP equals QB")
    # PU at right angles to OP: it is the straight line touching the first circle at P
    U = free_point(t, "c.I11", [Pp, O, Pp], "U", "at P draw PU at right angles to OP", avoid=later())
    jU = t.step("g.join", [Pp, U], "join PU")
    rU = pick(U, P.facts_of(U.value)[0])
    tU = line_at_right_angles_to_radius_at_its_end_touches(
        t, k1, O, A, Pp, U, jU, rU, "U", 0.6, to_radius=rOP,
        reason="PU is at right angles to the radius OP at its end P: it touches the circle with centre O at P")
    # PV at right angles to QP, on the side of PU away from O
    d = P.sub(m["P"], m["Q"])
    nd = math.hypot(*d)
    perp = (-d[1] / nd, d[0] / nd)
    sO = P.side(m["O"], m["P"], m["U"])
    L = max(nd, t.scale)
    atV = None
    for k in (1.0, 1.25, 1.5, 0.8):
        for sgn in (1, -1):
            c_ = (m["P"][0] + sgn * k * L * perp[0], m["P"][1] + sgn * k * L * perp[1])
            if P.side(c_, m["P"], m["U"]) == -sO and all(math.dist(c_, z) > 0.05 * t.scale for z in list(m.values()) + later()):
                atV = atV or c_
    V = t.tool("c.I11", [Pp, Q, Pp], "V", "at P draw PV at right angles to QP, on the side of PU away from O", at=atV)
    jV = t.step("g.join", [Pp, V], "join PV")
    rV = pick(V, P.facts_of(V.value)[0])
    tV = line_at_right_angles_to_radius_at_its_end_touches(
        t, k2, Q, B, Pp, V, jV, rV, "V", 0.6, to_radius=rQP,
        reason="PV is at right angles to the radius QP at its end P: it touches the circle with centre Q at P")
    x = t.step("def.orthogonal", [t.g("h1"), tU, tV],
               "the circles cut one another orthogonally at P, and PU, PV touch them there: the angle UPV is a right angle")
    x = t.step("ax.add", [rU, x], "so the angles OPU, UPV together equal two right angles",
               result=eq([ang("O", "P", "U"), ang("U", "P", "V")], ["R", "R"]))
    lOPV = t.step("I.14", [x, U, Pp, O, V],
                  "at the point P of UP the straight lines PO, PV, not on the same side of it, make the adjacent angles together equal to two right angles: OP, PV are in one straight line")
    x = t.step("I.13", [Q, Pp, O, V, lOPV], "QP stands on the straight line OV: the angles QPO, QPV together equal two right angles")
    x = t.step("ax.subst", [x, rV], "the angle QPV is a right angle", out=ang("Q", "P", "V"))
    rOPQ = t.step("ax.cancel", [x], "take a right angle from both: the angle OPQ is a right angle")
    if not t.drawn("O", "Q"):
        t.step("g.join", [O, Q], "join OQ")
    qP = t.step("I.47", [rOPQ], "OPQ is right-angled at P: the square on OQ equals the squares on OP, PQ")

    # ---- the rectangle AH, HT equals the rectangle BH, HC
    rOT = radius_to(t, k1, O, A, T, reason="T is on the circle with centre O: OT equals OA")
    eOPT = t.step("ax.trans", [rOP, rOT], "OP and OT both equal OA")
    rQC = radius_to(t, k2, Q, B, C, reason="C is on the circle with centre Q: QC equals QB")
    x = t.step("ax.subst", [qP, t.step("lem.sq_of_equal", [eOPT], "OP equals OT, so the squares on them are equal")],
               "put the square on OT for the square on OP", out=sq("O", "P"))
    x = t.step("ax.subst", [x, t.step("lem.sq_of_equal", [rQP], "QP equals QB, so the squares on them are equal")],
               "put the square on QB for the square on QP: the square on OQ equals the squares on OT, QB", out=sq("P", "Q"))
    ii6 = rectangle_on_line_produced_with_square_on_half(
        t, C, B, Q, H, rQC, f"CB is bisected at Q and produced to {h}: the rectangle C{h}, {h}B with the square on QB equals the square on Q{h} (II.6)")
    if not centre:
        x0 = t.step("fig.same_angle", [A, H, B, O], "O is on HA, so the angle OHB is the angle AHB")
        x0 = t.step("ax.trans", [t.g("h2"), x0], "so the angle OHB is a right angle")
        x1 = t.step("fig.same_angle", [B, H, O, Q], "Q is on HB, so the angle OHQ is the angle OHB")
        rOHQ = t.step("ax.trans", [x0, x1], "so the angle OHQ is a right angle")
        qH = t.step("I.47", [rOHQ], "OHQ is right-angled at H: the square on OQ equals the squares on OH, HQ")
        ii5 = rectangle_unequal_parts_with_square_between(
            t, A, T, O, H, rOT, "AT is bisected at O and cut unequally at H: the rectangle AH, HT with the square on OH equals the square on OT (II.5)",
            away=B)
        x = t.step("ax.trans", [x, qH], "so the squares on OT, QB together equal the squares on OH, HQ together")
        x = t.step("ax.subst", [x, ii5], "put the rectangle AH, HT with the square on OH for the square on OT", out=sq("O", "T"))
        x = t.step("ax.subst", [x, ii6], "put the rectangle CH, HB with the square on QB for the square on HQ", out=sq("H", "Q"))
        main = t.step("ax.cancel", [x], "take the squares on OH, QB from both: the rectangle AH, HT equals the rectangle CH, HB")
    else:
        x = t.step("ax.trans", [ii6, x], "so the rectangle CO, OB with the square on QB equals the squares on OT, QB together")
        main = t.step("ax.cancel", [x], "take the square on QB from both: the rectangle CO, OB equals the square on OT")

    # ---- the triangles at H turned through a right angle: HD along CH produced equal to HT, HS along AT produced
    # equal to HC, and HW along HT equal to HB
    ray = t.produce(C, H, f"produce C{h} beyond {h}")
    D = t.tool("c.I3", [ray, C, H, H, T], "D", f"from C{h} produced beyond {h} cut off {h}D equal to {h}T")
    eD = pick(D, P.facts_of(D.value)[0])
    kC = t.step("g.circle", [H, C], f"with centre {h} and distance {h}C describe a circle")
    rayT = t.produce(A, T, "produce AT beyond T")
    S = t.step("g.mark", [kC, rayT, H, C, A, T], "mark S where the circle meets AT produced beyond T",
               result=pt("S", *at_along(h, "T", math.dist(m[h], m["C"]))))
    eS = t.step("def.circle", [kC, H, C, S], f"S is on the circle with centre {h} through C: {h}S equals {h}C")
    if cfg == "HB equal to HT":
        W, eW = T, t.g("h3")
    else:
        kB = t.step("g.circle", [H, B], f"with centre {h} and distance {h}B describe a circle")
        atW = at_along(h, "T", math.dist(m[h], m["B"]))
        W = t.step("g.mark", [kB, t.on_drawn("A", "T", atW), H, B, A, T], f"mark W where the circle meets {h}T" +
                   ("" if P.between(m[h], atW, m["T"]) else " produced beyond T"), result=pt("W", *atW))
        eW = t.step("def.circle", [kB, H, B, W], f"W is on the circle with centre {h} through B: {h}W equals {h}B")
    wn = W.value["pt"]
    x = t.step("I.13", [A, H, C, D], "AH stands on the straight line CD: the angles AHC, AHD together equal two right angles".replace("H", h))
    x = t.step("ax.subst", [x, rt("A", "C")], "the angle AHC is a right angle".replace("H", h), out=ang("A", h, "C"))
    right[frozenset(("A", "D"))] = t.step("ax.cancel", [x], "take a right angle from both: the angle AHD is a right angle".replace("H", h))
    x = t.step("I.13", [T, H, C, D], "TH stands on the straight line CD: the angles THC, THD together equal two right angles".replace("H", h))
    x = t.step("ax.subst", [x, rt("T", "C")], "the angle THC is a right angle".replace("H", h), out=ang("T", h, "C"))
    right[frozenset(("T", "D"))] = t.step("ax.cancel", [x], "take a right angle from both: the angle THD is a right angle".replace("H", h))
    for X_ in ([S] if wn == "T" else [S, W]):
        xn = X_.value["pt"]
        for Y_ in (D, B if xn == "S" else C):
            yn = Y_.value["pt"]
            x = t.step("fig.same_angle", [T, H, Y_, X_], (f"{xn} is on HT" + ("" if P.between(m[h], m[xn], m["T"]) else " produced") +
                       f", so the angle {yn}H{xn} is the angle {yn}HT").replace("H", h))
            right[frozenset((xn, yn))] = t.step("ax.trans", [rt(yn, "T"), x], f"so the angle {yn}H{xn} is a right angle".replace("H", h))

    # ---- each triangle at H is half the rectangle contained by the sides about its right angle
    lem = right_triangle_half_rectangle_on_sides_about_right_angle
    hA = lem(t, A, H, D, rt("A", "D"), [rOT, eD] if centre else [eD],
             f"A{h}D is right-angled at {h}: twice the triangle A{h}D is " +
             (f"the square on {h}T, {h}A and {h}D being equal to {h}T" if centre else f"the rectangle contained by A{h}, {h}T"))
    hB = lem(t, B, H, S, rt("B", "S"), [eS], f"B{h}S is right-angled at {h}: twice the triangle B{h}S is the rectangle contained by B{h}, {h}C")
    hC = lem(t, C, H, W, rt("C", wn), [eW], f"C{h}{wn} is right-angled at {h}: twice the triangle C{h}{wn} is the rectangle contained by C{h}, {h}B")

    # ---- each pair of circles
    done = {}
    def pair(Y_, Z_, Zs, eZs, hY, en, fn, kn):
        yn, zn, sn = (x.value["pt"] for x in (Y_, Z_, Zs))
        tr = lambda a, b, c: P.tri(a, b, c)
        # the triangles AHD and HYZs, halves of the equal rectangles, are equal
        if "first" not in done:
            done["first"] = t.step("ax.subst", [main, hA], f"put twice the triangle A{h}D for " +
                                   (f"the rectangle A{h}, {h}T" if not centre else f"the square on {h}T"),
                                   out=rect("A", h, h, "T") if not centre else sq(h, "T"))
        x = t.step("ax.subst", [done["first"], hY], f"and twice the triangle {h}{yn}{sn} for the rectangle B{h}, {h}C: twice the triangle A{h}D equals twice the triangle {h}{yn}{sn}",
                   out=rect("B", h, h, "C"))
        x = t.step("ax.halves", [x], f"halves of equals are equal: the triangles A{h}D and {h}{yn}{sn} are equal")
        if not t.drawn("A", yn):
            t.step("g.join", [A, Y_], f"join A{yn}")
        w1 = t.step("fig.area_split_tri", [A, Y_, D, H], f"{h} is on {yn}D: the triangle A{yn}D is the triangles A{yn}{h}, A{h}D")
        w2 = t.step("fig.area_split_tri", [Y_, A, Zs, H], f"{h} is on A{sn}: the triangle {yn}A{sn} is the triangles {yn}A{h}, {yn}{h}{sn}")
        w = t.step("ax.subst", [w1, x], f"put the triangle {h}{yn}{sn} for its equal A{h}D", out=tr("A", h, "D"))
        w = t.step("ax.trans", [w, w2], f"so the triangles A{yn}D and A{yn}{sn} are equal")
        pr = t.step("I.39", [w, w, A, Y_, A, Y_, D, Zs],
                    f"the equal triangles A{yn}D, A{yn}{sn} are on the same base A{yn} and on the same side of it: they are between the same parallels, D{sn} is parallel to A{yn}")
        t.step("g.join", [D, Zs], f"join D{sn}")
        x = t.step("I.29.alt", [pr, Y_, A, Zs, D, A, Zs], f"A{sn} falls on the parallels A{yn}, {sn}D: the alternate angles {yn}A{sn}, A{sn}D are equal")
        y = t.step("fig.same_angle", [Zs, A, Y_, H], f"{h} is on A{sn}, so the angle {yn}A{sn} is the angle {yn}A{h}")
        x = t.step("ax.trans", [y, x], f"so the angle {yn}A{h} equals the angle A{sn}D")
        y = t.step("fig.same_angle", [A, Zs, D, H], f"{h} is on {sn}A, so the angle A{sn}D is the angle {h}{sn}D")
        x = t.step("ax.trans", [x, y], f"so the angle {yn}A{h} equals the angle {h}{sn}D")
        y = t.step("ax.trans", [rt(sn, "D"), rt(zn, "T")], f"the angles {sn}{h}D, {zn}{h}T are both right angles")
        i4 = t.step("I.4", [eZs, eD, y], f"{h}{sn}, {h}D equal {h}{zn}, {h}T and contain equal angles: the triangles {sn}{h}D and {zn}{h}T are equal in every respect")
        y = pick(i4, eq([ang(h, sn, "D")], [ang(h, zn, "T")]))
        eY = t.step("ax.trans", [x, y], f"so the angle {yn}A{h} equals the angle {h}{zn}T")
        # the angles {yn}A{h}, {h}T{zn} make a right angle
        x = t.step("I.32.sum", [Z_, H, T], f"the three angles of the triangle {zn}{h}T together equal two right angles")
        x = t.step("ax.subst", [x, rt(zn, "T")], f"the angle {zn}{h}T is a right angle", out=ang(zn, h, "T"))
        x = t.step("ax.cancel", [x], f"take a right angle from both: the angles {h}{zn}T, {h}T{zn} together are a right angle")
        sumA = t.step("ax.subst", [x, eY], f"put the angle {yn}A{h} for its equal {h}{zn}T: the angles {yn}A{h}, {h}T{zn} together are a right angle",
                      out=ang(h, zn, "T"))
        # the circle on A{yn}: its centre E, the middle point of A{yn}; it passes through {h}
        E = t.tool("c.I10", [A, Y_], en, f"bisect A{yn} at {en}")
        eE = pick(E, P.facts_of(E.value)[0])
        kE = t.step("g.circle", [E, A], f"with centre {en} and distance {en}A describe the circle on A{yn}")
        onY = t.step("def.circle", [kE, E, A, Y_, eE], f"{en}{yn} equals {en}A: {yn} is on the circle, and A{yn} is its diameter")
        t.step("g.join", [H, E], f"join {h}{en}")
        eHE = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(
            t, A, H, Y_, E, eE, rt("A", yn), f"A{h}{yn} is right-angled at {h} and {en} is the middle of A{yn}: {en}{h} equals {en}A")
        onH = t.step("def.circle", [kE, E, A, H, eHE], f"{en}{h} equals {en}A: {h} is on the circle on A{yn}")
        x = t.step("I.5", [eHE], f"{en}A equals {en}{h}, so the angles {en}A{h} and {en}{h}A are equal")
        y = t.step("fig.same_angle", [Y_, A, H, E], f"{en} is on A{yn}, so the angle {en}A{h} is the angle {yn}A{h}")
        aE = t.step("ax.trans", [y, x], f"so the angle A{h}{en} equals the angle {yn}A{h}")
        # the circle on T{zn}: its centre F; it passes through {h}
        if not t.drawn("T", zn):
            t.step("g.join", [T, Z_], f"join T{zn}")
        F = t.tool("c.I10", [T, Z_], fn, f"bisect T{zn} at {fn}")
        eF = pick(F, P.facts_of(F.value)[0])
        kF = t.step("g.circle", [F, T], f"with centre {fn} and distance {fn}T describe the circle on T{zn}")
        onZ = t.step("def.circle", [kF, F, T, Z_, eF], f"{fn}{zn} equals {fn}T: {zn} is on the circle, and T{zn} is its diameter")
        t.step("g.join", [H, F], f"join {h}{fn}")
        eHF = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(
            t, T, H, Z_, F, eF, rt("T", zn), f"T{h}{zn} is right-angled at {h} and {fn} is the middle of T{zn}: {fn}{h} equals {fn}T")
        onH2 = t.step("def.circle", [kF, F, T, H, eHF], f"{fn}{h} equals {fn}T: {h} is on the circle on T{zn}")
        x = t.step("I.5", [eHF], f"{fn}T equals {fn}{h}, so the angles {fn}T{h} and {fn}{h}T are equal")
        y = t.step("fig.same_angle", [Z_, T, H, F], f"{fn} is on T{zn}, so the angle {fn}T{h} is the angle {zn}T{h}")
        aF = t.step("ax.trans", [y, x], f"so the angle T{h}{fn} equals the angle {h}T{zn}")
        # the diameters A{yn}, T{zn} meet at right angles
        if SIDES[sd] == "A" + yn:
            # they meet at P: the diameter through B, produced beyond B, passes through P. Were it not so, it would meet
            # the other diameter at a point K whose distances from O, Q would equal OP, QP, on the same side of OQ as P
            xn = "A" if yn == "B" else "T"        # the diameter through B is xB
            un = "T" if yn == "B" else "A"        # the other diameter is uC, P between its ends
            X_, U_ = R[xn], R[un]
            # the supposed P: P turned 14 degrees about O, the way that takes it farther from OQ, so that it stays on
            # the side of OQ where the meeting point K is
            def turned(deg):
                th = math.radians(deg)
                return (m["O"][0] + (m["P"][0] - m["O"][0]) * math.cos(th) - (m["P"][1] - m["O"][1]) * math.sin(th),
                        m["O"][1] + (m["P"][0] - m["O"][0]) * math.sin(th) + (m["P"][1] - m["O"][1]) * math.cos(th))
            off = lambda c: abs(P.cross(P.sub(m["Q"], m["O"]), P.sub(c, m["O"])))
            cP = max((turned(14.0), turned(-14.0)), key=off)
            fig = {n: pt(n, *m[n]) for n in dict.fromkeys("ATOBCQ" + h)}
            fig["P"] = pt("P", *cP)
            fig.update(segs("AT", "C" + h, "A" + yn, "T" + zn))
            kn_ = "K"

            def argue(sub, s_, args):
                q = sub.g
                sA, eAO, eQC, eOP, eQP = args
                ray = sub.produce(q(xn), q("B"), f"produce {xn}B beyond B")
                Kr = sub.step("g.mark", [ray, sub.segs["".join(sorted(un + "C"))], q(xn), q("B"), q(un), q("C")],
                              f"mark {kn_} where {xn}B produced meets {un}C", result=pt(kn_, *m["P"]))
                x = sub.step("fig.same_angle", [q(h), q("A"), q(yn), q("T")], f"T is on A{h}, so the angle {yn}A{h} is the angle {yn}AT")
                y = sub.step("fig.same_angle", [q(yn), q("A"), q("T"), Kr], f"{kn_} is on A{yn}, so the angle {yn}AT is the angle {kn_}AT")
                x = sub.step("ax.trans", [x, y], f"so the angle {yn}A{h} is the angle {kn_}AT")
                w = sub.step("ax.subst", [sA, x], f"so the angles {kn_}AT, {h}T{zn} together are a right angle", out=ang(yn, "A", h))
                x = sub.step("fig.same_angle", [q(h), q("T"), q(zn), q("A")], f"A is on T{h}, so the angle {zn}T{h} is the angle {zn}TA")
                y = sub.step("fig.same_angle", [q(zn), q("T"), q("A"), Kr], f"{kn_} is on T{zn}, so the angle {zn}TA is the angle {kn_}TA")
                x = sub.step("ax.trans", [x, y], f"so the angle {zn}T{h} is the angle {kn_}TA")
                w = sub.step("ax.subst", [w, x], f"so the angles {kn_}AT, {kn_}TA together are a right angle", out=ang(zn, "T", h))
                x = sub.step("I.32.sum", [Kr, q("A"), q("T")], f"the three angles of the triangle A{kn_}T together equal two right angles")
                x = sub.step("ax.subst", [x, w], f"the angles {kn_}AT, {kn_}TA together are a right angle", out=ang(kn_, "A", "T"))
                rK = sub.step("ax.cancel", [x], f"take a right angle from both: the angle A{kn_}T is a right angle")
                sub.step("g.join", [Kr, q("O")], f"join {kn_}O")
                eKO = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(
                    sub, q("A"), Kr, q("T"), q("O"), eAO, rK, f"A{kn_}T is right-angled at {kn_} and O is the middle of AT: O{kn_} equals OA")
                x = sub.step("I.13", [q(xn), Kr, q(un), q("C")], f"{xn}{kn_} stands on the straight line {un}C: the angles {xn}{kn_}{un}, {xn}{kn_}C together equal two right angles")
                x = sub.step("ax.subst", [x, rK], f"the angle {xn}{kn_}{un} is a right angle", out=ang("A", kn_, "T"))
                x = sub.step("ax.cancel", [x], f"take a right angle from both: the angle {xn}{kn_}C is a right angle")
                y = sub.step("fig.same_angle", [q(xn), Kr, q("C"), q("B")], f"B is on {kn_}{xn}, so the angle B{kn_}C is the angle {xn}{kn_}C")
                rB = sub.step("ax.trans", [x, y], f"so the angle B{kn_}C is a right angle")
                sub.step("g.join", [Kr, q("Q")], f"join {kn_}Q")
                eKQ = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(
                    sub, q("B"), Kr, q("C"), q("Q"), eQC, rB, f"B{kn_}C is right-angled at {kn_} and Q is the middle of BC: Q{kn_} equals QB")
                e1 = sub.step("ax.trans", [eKO, eOP], f"O{kn_} and OP both equal OA")
                e2 = sub.step("ax.trans", [eKQ, eQP], f"Q{kn_} and QP both equal QB")
                sub.step("I.7", [e1, e2, q("O"), q("Q"), Kr, q("P")],
                         f"then on OQ the straight lines O{kn_}, Q{kn_} from its ends would equal OP, QP each to each, meeting at {kn_} and at P, "
                         f"different points on the same side of OQ, which is impossible")
            n = t.suppose(["not", P.norm(["line", xn + "BP"])], fig, [sumA, rOT, rQC, rOP, rQP],
                          f"suppose {xn}B, produced beyond B, did not pass through P", argue)
            lX = t.step("ax.not_not", [n], f"so {xn}B produced beyond B passes through P: {xn}, B, P are in one straight line")
            for a_, b_ in (("A", "P"), ("T", "P"), ("B", "P"), ("C", "P")):
                if not t.drawn(a_, b_):
                    t.step("g.join", [R[a_], R[b_]], f"join {a_}{b_}")
            rAPT = angle_in_semicircle_right(t, k1, O, A, T, Pp, "P is on the circle on AT: the angle APT in the semicircle is a right angle")
            rBPC = angle_in_semicircle_right(t, k2, Q, B, C, Pp, "P is on the circle on BC: the angle BPC in the semicircle is a right angle")
            x = t.step("fig.same_angle_on_line", [X_, Pp, U_, B, lX], f"B is on P{xn}, so the angle {xn}P{un} is the angle BP{un}")
            x = t.step("ax.trans", [rAPT, x], f"so the angle BP{un} is a right angle")
            x = t.step("ax.add", [x, rBPC], f"so the angles BP{un}, BPC together equal two right angles",
                       result=eq([ang("B", "P", un), ang("B", "P", "C")], ["R", "R"]))
            t.step("I.14", [x, B, Pp, U_, C],
                   f"at the point P of BP the straight lines P{un}, PC, not on the same side of it, make the adjacent angles together equal to two right angles: {un}P, PC are in one straight line")
        else:
            K = line_meet(t, A, Y_, T, Z_, kn)
            x = t.step("fig.same_angle", [H, A, Y_, T], f"T is on A{h}, so the angle {yn}A{h} is the angle {yn}AT")
            y = t.step("fig.same_angle", [Y_, A, T, K], f"{kn} is on A{yn}, so the angle {yn}AT is the angle {kn}AT")
            x = t.step("ax.trans", [x, y], f"so the angle {yn}A{h} is the angle {kn}AT")
            w = t.step("ax.subst", [sumA, x], f"so the angles {kn}AT, {h}T{zn} together are a right angle", out=ang(yn, "A", h))
            x = t.step("fig.same_angle", [H, T, Z_, A], f"A is on T{h}, so the angle {zn}T{h} is the angle {zn}TA")
            y = t.step("fig.same_angle", [Z_, T, A, K], f"{kn} is on T{zn}, so the angle {zn}TA is the angle {kn}TA")
            x = t.step("ax.trans", [x, y], f"so the angle {zn}T{h} is the angle {kn}TA")
            w = t.step("ax.subst", [w, x], f"so the angles {kn}AT, {kn}TA together are a right angle", out=ang(zn, "T", h))
            x = t.step("I.32.sum", [K, A, T], f"the three angles of the triangle A{kn}T together equal two right angles")
            x = t.step("ax.subst", [x, w], f"the angles {kn}AT, {kn}TA together are a right angle", out=ang(kn, "A", "T"))
            rK = t.step("ax.cancel", [x], f"take a right angle from both: the angle A{kn}T is a right angle: the diameters A{yn}, T{zn} are at right angles")
        # the radii {en}{h}, {fn}{h} are at right angles
        x = t.step("fig.ang_sum", [A, H, Y_, E], f"{h}{en} lies within the angle A{h}{yn}: it is A{h}{en}, {en}{h}{yn} together")
        s1 = t.step("ax.trans", [x, rt("A", yn)], f"so the angles A{h}{en}, {en}{h}{yn} together are a right angle")
        x = t.step("fig.ang_sum", [Y_, H, T, F], f"{h}{fn} lies within the angle {yn}{h}T: it is {yn}{h}{fn}, {fn}{h}T together")
        s2 = t.step("ax.trans", [x, rt(yn, "T")], f"so the angles {yn}{h}{fn}, {fn}{h}T together are a right angle")
        x = t.step("ax.add", [s1, s2], f"so the four angles A{h}{en}, {en}{h}{yn}, {yn}{h}{fn}, {fn}{h}T together are two right angles",
                   result=eq([ang("A", h, en), ang(en, h, yn), ang(yn, h, fn), ang(fn, h, "T")], ["R", "R"]))
        y = t.step("fig.ang_sum", [E, H, F, Y_], f"{h}{yn} lies within the angle {en}{h}{fn}: it is {en}{h}{yn}, {yn}{h}{fn} together")
        x = t.step("ax.subst", [x, y], f"the angles {en}{h}{yn}, {yn}{h}{fn} together are the angle {en}{h}{fn}",
                   result=eq([ang("A", h, en), ang(en, h, fn), ang(fn, h, "T")], ["R", "R"]))
        y = t.step("ax.subst", [sumA, aE], f"put the angle A{h}{en} for its equal {yn}A{h}", out=ang(yn, "A", h))
        y = t.step("ax.subst", [y, aF], f"and the angle T{h}{fn} for its equal {h}T{zn}: the angles A{h}{en}, T{h}{fn} together are a right angle",
                   out=ang(h, "T", zn))
        x = t.step("ax.subst", [x, y], f"the angles A{h}{en}, {fn}{h}T together are a right angle",
                   result=eq([ang(en, h, fn), "R"], ["R", "R"]))
        rH = t.step("ax.cancel", [x], f"take a right angle from both: the angle {en}{h}{fn} is a right angle")
        # so each radius touches the other circle, and the circles cut one another orthogonally at {h}
        tF = line_at_right_angles_to_radius_at_its_end_touches(
            t, kE, E, A, H, F, t.segs["".join(sorted(h + fn))], rH, fn, 0.5, to_radius=eHE, on_T=onH,
            reason=f"{h}{fn} is at right angles to the radius {en}{h} at its end {h}: it touches the circle on A{yn} at {h}")
        tE = line_at_right_angles_to_radius_at_its_end_touches(
            t, kF, F, T, H, E, t.segs["".join(sorted(h + en))], rH, en, 0.5, to_radius=eHF, on_T=onH2,
            reason=f"{h}{en} is at right angles to the radius {fn}{h} at its end {h}: it touches the circle on T{zn} at {h}")
        t.step("def.orthogonal", [tF, tE, rH],
               f"{h}{fn} and {h}{en} touch the circles on A{yn} and T{zn} at {h} and are at right angles: the circles cut one another orthogonally at {h}")

    pair(B, C, S, eS, hB, "E", "F", "K")
    pair(C, B, W, eW, hC, "G", "L", "N")
    return g, t


def solve():
    out = [_trace(c, sd) for c, sd in FIGS]
    return out[0][0], [(f"{c}, {sd}", t) for (c, sd), (_, t) in zip(FIGS, out)]
