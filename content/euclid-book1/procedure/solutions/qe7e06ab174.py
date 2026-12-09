KIND = "locus"

# Given: the centres A and B; the radii vary. Asked: the loci of the points where the common tangents of the
# two circles meet. The two direct common tangents (the circles on one side of each) meet on AB produced, and
# the two transverse ones (the circles on opposite sides) meet on AB between A and B; and every point of AB
# produced is where the direct common tangents of some two circles about A and B meet, every point between A
# and B where the transverse ones of some two meet. So the locus of the meeting points of the direct common
# tangents is the straight line AB produced either way, and of the transverse ones the straight line AB
# between A and B (the centres themselves excepted; with equal radii the direct tangents are parallel).
# Three traces: (1) the meeting points lie there: circles about A and B (through T and U) with their two
# direct common tangents XUT, XVS and their two transverse ones CYD, EYF; X is on AB produced and Y on AB
# between A and B. (2) Any point Z of AB produced is such a meeting point: about A describe any circle within
# which Z is not; the tangents ZT, ZS from Z to it (Euclid's construction, III.17, by Book I) touch the circle
# about B drawn through the foot of the perpendicular from B on ZT. (3) The same for a point W between A and B,
# with the tangents from W produced beyond W.


def _s7_tangent_dirs(p0, c, r):
    d = math.dist(p0, c)
    base = math.atan2(c[1] - p0[1], c[0] - p0[0])
    ph = math.asin(r / d)
    return [base + ph, base - ph]


def _s7_foot(p, a, b):
    d = P.sub(b, a)
    k = P.dot(P.sub(p, a), d) / P.dot(d, d)
    return (a[0] + k * d[0], a[1] + k * d[1])


def _s7_figure():
    A0, B0, rA, rB = (0.1, 0.5), (0.6, 0.5), 0.18, 0.08
    X0 = (A0[0] + (B0[0] - A0[0]) * rA / (rA - rB), 0.5)
    Y0 = (A0[0] + (B0[0] - A0[0]) * rA / (rA + rB), 0.5)
    out = {"A": A0, "B": B0, "X": X0, "Y": Y0}
    for (p0, names_), a in zip(((X0, "TU"), (X0, "SV"), (Y0, "CD"), (Y0, "EF")),
                               _s7_tangent_dirs(X0, A0, rA) + _s7_tangent_dirs(Y0, A0, rA)):
        q = (p0[0] + math.cos(a), p0[1] + math.sin(a))
        out[names_[0]] = _s7_foot(A0, p0, q)
        out[names_[1]] = _s7_foot(B0, p0, q)
    return out


def _s7_equally_inclined(t, R_, x, c, p, q, k, thr, hp, hq):
    """The straight lines from x touch the circle k (centre c, drawn through thr) at p and q: the angles pxc, qxc
    are equal (lem:right_triangles_on_common_hypotenuse_make_equal_angles_with_it, the right angles at the contacts from
    lem:tangent_at_right_angles_to_radius). Returns that step."""
    X, C, Pp, Q, K = R_[x], R_[c], R_[p], R_[q], t.g(k)
    T0 = R_[thr]
    rad = {}
    for z in (p, q):
        if z != thr:
            rad[z] = t.step("def.circle", [K, C, T0, R_[z]], f"{z} is on the circle with centre {c}: {c}{z} equals {c}{thr}")
    r1 = tangent_at_right_angles_to_radius(t, K, C, T0, Pp, X, X, t.g(hp), f"{x}{p} touches the circle with centre {c} at {p}, so {c}{p} is at right angles to it",
                          radius=rad.get(p))
    r2 = tangent_at_right_angles_to_radius(t, K, C, T0, Q, X, X, t.g(hq), f"{x}{q} touches the circle with centre {c} at {q}, so {c}{q} is at right angles to it",
                          radius=rad.get(q))
    if p in rad and q in rad:
        e = t.step("ax.trans", [rad[p], rad[q]], f"{c}{p} and {c}{q} both equal {c}{thr}: {c}{p} equals {c}{q}")
    else:
        e = rad.get(p) or rad.get(q)
    _, b = right_triangles_on_common_hypotenuse_make_equal_angles_with_it(t, C, X, Pp, Q, r1, r2, e,
                                    f"the tangents {x}{p}, {x}{q} from {x} are equal and make equal angles with {x}{c}")
    return b


def _s7_double(t, R_, x, c, p, q, e):
    """c within the angle pxq, the angles pxc, cxq equal (e): the angle pxq is twice the angle pxc."""
    s = t.step("fig.ang_sum", [R_[p], R_[x], R_[q], R_[c]], f"{x}{c} lies within the angle {p}{x}{q}, so that angle is made up of {p}{x}{c} and {c}{x}{q}")
    return t.step("ax.subst", [s, e], f"they are equal: the angle {p}{x}{q} is twice the angle {p}{x}{c}", out=ang(q, x, c))


def _meeting_points():
    fig = _s7_figure()
    g = place(list(fig.items()), 8)
    kA, kB = {"circle": ["A", "T"]}, {"circle": ["B", "U"]}
    for n in "SCE":
        g[n] = dict(g[n], on=[kA])
    for n in "VDF":
        g[n] = dict(g[n], on=[kB])
    g.update(segs("TX", "SX", "CD", "EF"))
    g.update(kA=kA, kB=kB, l1=P.line_fact("X", "U", "T"), l2=P.line_fact("X", "V", "S"),
             l3=P.line_fact("C", "Y", "D"), l4=P.line_fact("E", "Y", "F"),
             h1=["touch", "AT", "TX"], h2=["touch", "BU", "UX"], h3=["touch", "AT", "SX"], h4=["touch", "BU", "VX"],
             h5=["touch", "AT", "CY"], h6=["touch", "BU", "DY"], h7=["touch", "AT", "EY"], h8=["touch", "BU", "FY"],
             goal=[["line", "ABX"], ["line", "AYB"]])
    t, refs = setup(g, *"ABXYTUSVCDEF")
    R_ = dict(zip("ABXYTUSVCDEF", refs))
    A, B, X, Y = R_["A"], R_["B"], R_["X"], R_["Y"]
    # the meeting point X of the direct tangents is on AB
    aX = _s7_equally_inclined(t, R_, "X", "A", "T", "S", "kA", "T", "h1", "h3")
    bX = _s7_equally_inclined(t, R_, "X", "B", "U", "V", "kB", "U", "h2", "h4")
    x = _s7_double(t, R_, "X", "A", "T", "S", aX)
    y = _s7_double(t, R_, "X", "B", "U", "V", bX)
    s1 = t.step("fig.same_angle", [R_["T"], X, R_["S"], R_["U"]], "U is on XT, so the angle UXS is the angle TXS")
    s2 = t.step("fig.same_angle", [R_["S"], X, R_["U"], R_["V"]], "V is on XS, so the angle UXV is the angle UXS")
    x = t.step("ax.subst", [x, s1], "the angle TXS is the angle UXS", out=ang("T", "X", "S"))
    x = t.step("ax.subst", [x, s2], "which is the angle UXV", out=ang("U", "X", "S"))
    x = t.step("ax.trans", [x, y], "so twice the angle TXA is twice the angle UXB")
    x = t.step("ax.halves", [x], "halves of equals are equal: the angle TXA equals the angle UXB")
    y = t.step("fig.same_angle", [R_["T"], X, B, R_["U"]], "U is on XT, so the angle UXB is the angle TXB")
    eX = t.step("ax.trans", [x, y], "so the angles TXA and TXB are equal: XA and XB make equal angles with XT, on one side of it")

    def argue(sub, sup, args):
        T_, X_, A_, B_ = (sub.g(n) for n in "TXAB")
        w = sub.step("ax.whole_part_ang", [T_, X_, A_, B_], "XB would fall within the angle TXA: the angle TXA would be greater than its part TXB")
        sub.step("ax.absurd", [w, args[0]], "but they are equal: impossible")
    m = t.coords
    sfig = {n: pt(n, *m[n]) for n in "TXA"}
    sfig["B"] = pt("B", *P.add_at(m["X"], P.sub(m["A"], m["X"]), 0.6 * math.dist(m["X"], m["B"])))
    sfig["B"] = pt("B", sfig["B"]["at"][0] + 0.04 * (m["T"][0] - m["A"][0]) / math.dist(m["T"], m["A"]),
                   sfig["B"]["at"][1] + 0.04 * (m["T"][1] - m["A"][1]) / math.dist(m["T"], m["A"]))
    sfig.update(segs("TX"))
    n1 = t.suppose(["not", ["line", "ABX"]], sfig, [eX],
                   "suppose B were not on the straight line XA: A and B are on one side of XT (it is a direct tangent), so one of "
                   "XA, XB would fall within the angle the other makes with XT; let XB fall within the angle TXA (if XA fell within "
                   "TXB, the same with A and B exchanged)", argue)
    t.step("ax.not_not", [n1], "it is impossible that B is not on XA: X lies on the straight line AB, produced beyond B")
    # the meeting point Y of the transverse tangents is on AB
    aY = _s7_equally_inclined(t, R_, "Y", "A", "C", "E", "kA", "T", "h5", "h7")
    bY = _s7_equally_inclined(t, R_, "Y", "B", "D", "F", "kB", "U", "h6", "h8")
    x = _s7_double(t, R_, "Y", "A", "C", "E", aY)
    y = _s7_double(t, R_, "Y", "B", "D", "F", bY)
    v = t.step("I.15", [R_["C"], R_["D"], R_["E"], R_["F"], Y], "CD and EF cut at Y: the vertical angles CYE and DYF are equal")
    x = t.step("ax.trans", [x, v], "so twice the angle CYA is the angle DYF")
    x = t.step("ax.trans", [x, y], "which is twice the angle DYB")
    x = t.step("ax.halves", [x], "halves of equals are equal: the angle CYA equals the angle DYB")
    s = t.step("I.13", [A, Y, R_["C"], R_["D"]], "AY stands on the straight line CD: the angles AYC, AYD together equal two right angles")
    s = t.step("ax.subst", [s, x], "put the angle DYB for the angle AYC: the angles DYB, AYD together equal two right angles", out=ang("A", "Y", "C"))
    t.step("I.14", [s, R_["D"], Y, A, B], "YA and YB lie on opposite sides of DY and make with it angles together equal to two right angles: AY and YB are in one straight line")
    return g, t


def _tangents_from(t, A, E, Z, kA):
    """Euclid's III.17 by Book I: from Z, without the circle kA (centre A, drawn through E, E on AZ), draw the two
    straight lines touching it. About A through Z describe a circle; at E draw the straight line at right
    angles to AZ, meeting that circle at G and H on either side; AG and AH cut kA at T and S; ZT and ZS touch kA
    (the triangles AEG, ATZ are equal, so the angle ATZ is the right angle AEG; lem:line_at_right_angles_to_
    radius_at_its_end_touches). Returns T, S, the steps saying the angles ATZ, ASZ are right and the steps saying
    ZT, ZS touch kA, and the steps saying AT, AS equal AE."""
    a, e, z = (x.value["pt"] for x in (A, E, Z))
    m = t.coords
    kZ = t.step("g.circle", [A, Z], f"with centre {a} and distance {a}{z} describe a circle")
    n_, gg, hh, tt, ss = trace_fresh(t, 5, prefer="NGHTS")
    r = math.dist(m[a], m[z])
    h = math.sqrt(r * r - math.dist(m[a], m[e]) ** 2)
    # the perpendicular's two ends on the circle, one on each side of AZ
    w = P.sub(m[z], m[a])
    lw = math.hypot(*w)
    u = (-w[1] / lw, w[0] / lw)
    G0 = (m[e][0] + h * u[0], m[e][1] + h * u[1])
    H0 = (m[e][0] - h * u[0], m[e][1] - h * u[1])
    left = P.cross(w, P.sub(G0, m[e])) > 0
    N = free_point(t, "c.I11", [E, A, Z] if left else [E, Z, A], n_, f"at {e} draw {e}{n_} at right angles to {a}{z}", past=[G0])
    rN = pick(N, N.value["facts"][0])
    sEN = t.step("g.join", [E, N], f"join {e}{n_}") if not t.drawn(e, n_) else None
    if sEN is None:
        sEN = _s7_drawn(t, e, n_)
    G = t.step("g.mark", [sEN, kZ, E, N, A, Z], f"mark {gg} where it meets the circle about {a} through {z}", result=pt(gg, *G0))
    ray2 = t.produce(N, E, f"produce {n_}{e} beyond {e}")
    H = t.step("g.mark", [ray2, kZ, N, E, A, Z], f"mark {hh} where it meets the circle on the other side", result=pt(hh, *H0))
    out = []
    for X_, xn, nm, X0 in ((G, gg, tt, G0), (H, hh, ss, H0)):
        sAX = t.step("g.join", [A, X_], f"join {a}{xn}")
        rr = math.dist(m[a], m[e])
        d = math.dist(m[a], X0)
        T0 = (m[a][0] + rr * (X0[0] - m[a][0]) / d, m[a][1] + rr * (X0[1] - m[a][1]) / d)
        T = t.step("g.mark", [sAX, kA, A, X_, A, E], f"mark {nm} where {a}{xn} cuts the circle about {a} through {e}", result=pt(nm, *T0))
        side = t.step("g.join", [Z, T], f"join {z}{nm}")
        # the angle AEX is right
        if X_ is G:
            x = t.step("fig.same_angle", [N, E, A, G], f"{xn} is on {e}{n_}, so the angle {a}{e}{xn} is the angle {a}{e}{n_}")
            rX = t.step("ax.trans", [rN, x], f"so the angle {a}{e}{xn} is a right angle")
        else:
            x = t.step("I.13", [A, E, N, H], f"{a}{e} stands on the straight line {n_}{hh}: the angles {a}{e}{n_}, {a}{e}{hh} together equal two right angles")
            x = t.step("ax.subst", [x, rN], f"the angle {a}{e}{n_} is a right angle", out=ang(a, e, n_))
            rX = t.step("ax.cancel", [x], f"take a right angle from both: the angle {a}{e}{hh} is a right angle")
        eT = t.step("def.circle", [kA, A, E, T], f"{nm} is on the circle about {a} through {e}: {a}{nm} equals {a}{e}")
        eX = t.step("def.circle", [kZ, A, Z, X_], f"{xn} is on the circle about {a} through {z}: {a}{xn} equals {a}{z}")
        s1 = t.step("fig.same_angle", [X_, A, E, T], f"{nm} is on {a}{xn}, so the angle {e}{a}{nm} is the angle {e}{a}{xn}")
        s2 = t.step("fig.same_angle", [E, A, T, Z], f"{z} is on {a}{e} produced, so the angle {nm}{a}{z} is the angle {nm}{a}{e}")
        s3 = t.step("ax.trans", [s1, s2], f"so the angle {e}{a}{xn} equals the angle {nm}{a}{z}")
        k4 = t.step("I.4", [eT, eX, s3],
                    f"{a}{e}, {a}{xn} equal {a}{nm}, {a}{z} and contain equal angles: the triangles {a}{e}{xn} and {a}{nm}{z} are equal in every respect")
        x = pick(k4, eq([ang(a, e, xn)], [ang(a, nm, z)]))
        rT = t.step("ax.trans", [rX, x], f"so the angle {a}{nm}{z} equals the right angle {a}{e}{xn}: it is a right angle")
        touch = line_at_right_angles_to_radius_at_its_end_touches(t, kA, A, E, T, Z, side, rT, z, 0.5, to_radius=eT,
                                            reason=f"{z}{nm} is at right angles to the radius {a}{nm} at its end {nm}: it touches the circle at {nm}")
        out.append((T, rT, touch, eT))
    return out


def _a_meeting_point(beyond):
    """Trace (2) (`beyond`: Z on AB produced beyond B) or (3) (W on AB between A and B)."""
    A0, B0 = (0.12, 0.45), (0.56, 0.45)
    z = "Z" if beyond else "W"
    Z0 = (0.86, 0.45) if beyond else (0.4, 0.45)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), z: pt(z, *Z0)}
    g.update(segs("AB", "B" + z) if beyond else segs("AB"))
    g.update(l1=P.line_fact("A", "B", z) if beyond else P.line_fact("A", z, "B"))
    t, (A, B, Z) = setup(g, "A", "B", z)
    # about A any circle that has Z without it: its radius AE, E on AZ short of Z
    E0 = (A0[0] + 0.55 * (min(B0[0], Z0[0]) - A0[0]), A0[1])
    E = t.step("g.point", [t.g("sAB"), A, B], f"take any point E on AB between A and {'B' if beyond else z}: about A describe a circle with radius AE",
               result=pt("E", *E0), free=f"any point of AB between A and {'B' if beyond else z}: the same construction")
    kA = t.step("g.circle", [A, E], "with centre A and distance AE describe a circle")
    (T, rT, tT, eT), (S, rS, tS, eS) = _tangents_from(t, A, E, Z, kA)
    m = t.coords
    tn, sn = T.value["pt"], S.value["pt"]
    # the tangents make equal angles with ZA
    eTS = t.step("ax.trans", [eT, eS], f"A{tn} and A{sn} both equal AE: they are equal")
    _, inc = right_triangles_on_common_hypotenuse_make_equal_angles_with_it(t, A, Z, T, S, rT, rS, eTS, f"the tangents {z}{tn}, {z}{sn} from {z} make equal angles with {z}A")
    if beyond:
        # the perpendiculars from B on ZT and ZS
        U = t.tool("c.I12", [B, Z, T], "U", f"from B let fall BU perpendicular on {z}{tn}")
        V = t.tool("c.I12", [B, Z, S], "V", f"from B let fall BV perpendicular on {z}{sn}")
        t.step("g.join", [B, U], "join BU")
        t.step("g.join", [B, V], "join BV")
        a1 = t.step("fig.same_angle", [T, Z, B, U], f"U is on {z}{tn}, so the angle UZB is the angle {tn}ZB")
        a2 = t.step("fig.same_angle", [A, Z, T, B], f"B is on ZA, so the angle {tn}ZB is the angle {tn}ZA")
        a3 = t.step("fig.same_angle", [A, Z, S, B], f"B is on ZA, so the angle {sn}ZB is the angle {sn}ZA")
        a4 = t.step("fig.same_angle", [S, Z, B, V], f"V is on Z{sn}, so the angle VZB is the angle {sn}ZB")
        x = t.step("ax.trans", [a1, a2], f"so the angle UZB is the angle {tn}ZA")
        x = t.step("ax.trans", [x, inc], f"which equals the angle {sn}ZA")
        x = t.step("ax.trans", [x, a3], f"which is the angle {sn}ZB")
        aZ = t.step("ax.trans", [x, a4], "which is the angle VZB: the angles UZB and VZB are equal")
        sideT, sideS = Z, Z
    else:
        # the tangents produced beyond W, and the perpendiculars from B on them
        rT_ = t.produce(T, Z, f"produce {tn}W beyond W")
        rS_ = t.produce(S, Z, f"produce {sn}W beyond W")
        U = t.tool("c.I12", [B, Z, T], "U", f"from B let fall BU perpendicular on {tn}W produced")
        V = t.tool("c.I12", [B, Z, S], "V", f"from B let fall BV perpendicular on {sn}W produced")
        t.step("g.join", [B, U], "join BU")
        t.step("g.join", [B, V], "join BV")
        v1 = t.step("I.15", [T, U, A, B, Z], f"{tn}U and AB cut at W: the vertical angles {tn}WA and UWB are equal")
        v2 = t.step("I.15", [S, V, A, B, Z], f"{sn}V and AB cut at W: the vertical angles {sn}WA and VWB are equal")
        x = t.step("ax.trans", [v1, inc], f"so the angle UWB equals the angle {sn}WA")
        aZ = t.step("ax.trans", [x, v2], "which equals the angle VWB: the angles UWB and VWB are equal")
    rU = pick(U, U.value["facts"][0])
    rV = pick(V, V.value["facts"][0])
    x = t.step("ax.trans", [rU, rV], f"the angles BU{z}, BV{z} are right angles: they are equal")
    cB = t.step("ax.common", [Z, B], f"{z}B is common to the triangles {z}UB, {z}VB")
    x = t.step("I.26", [aZ, x, cB, Z, U, B, Z, V, B],
               f"the triangles {z}UB, {z}VB have two angles equal and the side {z}B opposite the equal right angles common: they are equal in every respect")
    eBV = pick(x, eq([seg("B", "U")], [seg("B", "V")]))
    kB = t.step("g.circle", [B, U], "with centre B and distance BU describe a circle")
    onV = t.step("def.circle", [kB, B, U, V, eBV], "BV equals BU: V is on the circle about B")
    sT = rT_ if not beyond else _s7_drawn(t, z, tn)
    sS = rS_ if not beyond else _s7_drawn(t, z, sn)
    t1 = line_at_right_angles_to_radius_at_its_end_touches(t, kB, B, U, U, Z, sT, rU, z, 0.5,
                                     reason=f"{z}U is at right angles to the radius BU at its end U: {z}{tn} touches the circle about B at U")
    t2 = line_at_right_angles_to_radius_at_its_end_touches(t, kB, B, U, V, Z, sS, rV, z, 0.5, to_radius=eBV, on_T=onV,
                                     reason=f"{z}V is at right angles to the radius BV at its end V: {z}{sn} touches the circle about B at V")
    t.goal = [["touch", "AE", tn + z], ["touch", "AE", sn + z], ["touch", "BU", "U" + z], ["touch", "BU", "V" + z]]
    return g, t


def _s7_drawn(t, a, b):
    """The step that drew the straight line ab."""
    for i in range(len(t.steps) - 1, -1, -1):
        s = t.steps[i]
        if s["rule"] == "g.join" and sorted(s["result"].get("seg", "")) == sorted(a + b):
            return Ref(f"step:{s['id']}", s["result"])
    raise AssertionError(f"{a}{b} is not drawn")


def solve():
    g, t1 = _meeting_points()
    _, t2 = _a_meeting_point(True)
    _, t3 = _a_meeting_point(False)
    return g, [("tangents_equally_inclined_to_the_line_of_centres", t1), ("tangents_from_the_point", t2),
               ("tangents_from_the_point", t3)]
