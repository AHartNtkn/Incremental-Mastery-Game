KIND = "relation"

# Given: the circle X (centre O, drawn through A) and the straight line l (BD); from a point P of l the two straight
# lines PT, PV touching X at T, V; a circle Y (centre K, drawn through C) touching X at C and touching the two
# tangents at U, W. Asked: the polar of K with respect to X touches a fixed circle.
#
# The tangents are the straight lines drawn from P through T and V, produced beyond them as far as need be. A circle
# touching them and X has its centre on PO, between P and O or beyond O: one touches X without between P and X
# (U between P and T), the other beyond X (U on PT produced beyond T). The circles that touch one tangent and the
# other produced back beyond P (centres on the straight line through P at right angles to PO) touch the tangents'
# straight lines, not the tangents.
#
# The proof: K lies on PO; the common tangent at C meets PT at E, the angle OEK is right, and Z, where OE cuts TC,
# is the middle of TC; the foot Q of the perpendicular from Z on OK makes the rectangle OK, OQ the square on the
# radius, so the polar of K is the straight line through Q at right angles to OK. L, the point of the perpendicular
# OF on l with the rectangle OF, OL the square on the radius, is fixed, and so is M, the middle of OL. LH is at right
# angles to OP (H the foot of the perpendicular from T on OP), Q is the middle of HC, and N, the middle of LC, lies on
# the polar; MN is parallel to OC and half of it, so the polar touches the circle about M with half the radius at N.
#
# The figures: l falls without X (P off the foot F, and P at F, the boundary, with the right angle at P given), l
# cuts X, and l touches X (the boundary between the two, l given as the tangent PT, L its contact T); in each, Y
# between P and X or beyond X.


def _geometry(line, foot, kind):
    """The figure: O, the radius, the line l (its foot F from O, the direction along it), P on l, the tangents' contacts
    T, V, and the circle Y (K, its radius, C, U, W) of the kind asked: "in", between P and X (touching PT between P
    and T), or "out", beyond X (touching PT produced beyond T). Where l touches X, PT is l itself and T its contact.
    A, the point X is drawn through, is the point of X farthest from the points the figure puts on X and from the
    points diametrically opposite them; B and D, the
    ends of l, lie beyond every point the figure puts on l."""
    O0, r = (0.42, 0.56), 0.13
    nrm = (math.cos(math.radians(-62)), math.sin(math.radians(-62)))     # from O towards l
    e = (-nrm[1], nrm[0])                                                  # along l
    h = {"without": 0.25, "cuts": 0.075, "touch": r}[line]
    F0 = (O0[0] + h * nrm[0], O0[1] + h * nrm[1])
    s = 0.0 if foot else -{"without": 0.19, "cuts": 0.23, "touch": 0.21}[line]
    P0 = (F0[0] + s * e[0], F0[1] + s * e[1])
    d = math.dist(O0, P0)
    u = ((P0[0] - O0[0]) / d, (P0[1] - O0[1]) / d)
    al = math.acos(r / d)
    base = math.atan2(u[1], u[0])
    T0 = (O0[0] + r * math.cos(base + al), O0[1] + r * math.sin(base + al))
    V0 = (O0[0] + r * math.cos(base - al), O0[1] + r * math.sin(base - al))
    if line == "touch" and math.dist(V0, F0) < math.dist(T0, F0):
        T0, V0 = V0, T0
    k = 2 * d * r / (d + r) if kind == "in" else -2 * d * r / (d - r)
    K0 = (O0[0] + k * u[0], O0[1] + k * u[1])
    C0 = (O0[0] + (r if kind == "in" else -r) * u[0], O0[1] + (r if kind == "in" else -r) * u[1])

    def foot_on(p, a, b):
        w = P.sub(b, a)
        q = P.dot(P.sub(p, a), w) / P.dot(w, w)
        return (a[0] + q * w[0], a[1] + q * w[1])
    U0, W0 = foot_on(K0, P0, T0), foot_on(K0, P0, V0)
    on_X = [T0, V0, C0]
    if line == "cuts":
        c = math.sqrt(r * r - h * h)
        on_X += [(F0[0] + sg * c * e[0], F0[1] + sg * c * e[1]) for sg in (1, -1)]
    on_X += [(O0[0] + sg * r * nrm[0], O0[1] + sg * r * nrm[1]) for sg in (1, -1)]
    # and from the diametric opposite of each, so that no triangle with its vertices at O, A and one of them is flat
    on_X += [(2 * O0[0] - q[0], 2 * O0[1] - q[1]) for q in list(on_X)]
    ang_ = max(range(0, 360, 5), key=lambda a: min(math.dist((O0[0] + r * math.cos(math.radians(a)), O0[1] + r * math.sin(math.radians(a))), q)
                                                      for q in on_X))
    A0 = (O0[0] + r * math.cos(math.radians(ang_)), O0[1] + r * math.sin(math.radians(ang_)))
    along = [P.dot(P.sub(q, F0), e) for q in ([P0, F0] + ([T0, U0] if line == "touch" else []))]
    B0 = (F0[0] + (min(along) - 0.2) * e[0], F0[1] + (min(along) - 0.2) * e[1])
    D0 = (F0[0] + (max(along) + 0.17) * e[0], F0[1] + (max(along) + 0.17) * e[1])
    return dict(O=O0, A=A0, B=B0, D=D0, P=P0, T=T0, V=V0, K=K0, C=C0, U=U0, W=W0, F=F0)


def _givens(line, foot, kind):
    """The data. Where the given straight line touches X (the boundary between cutting it and falling without it),
    it is one of the two tangents from P, PT, and T its contact; where P is the foot of the perpendicular from O on it, that right angle is given
    (the boundary between P on one side of the foot and on the other)."""
    geo = _geometry(line, foot, kind)
    names_ = "OABDPTVKCUW"
    g = {n: pt(n, *geo[n]) for n in names_}
    g["kX"] = {"circle": ["O", "A"]}
    g["kY"] = {"circle": ["K", "C"]}
    g.update(segs("BD"))
    g.update(segs("PV") if kind == "in" else segs("PW"))
    g.update(l3=P.line_fact("P", "W", "V") if kind == "in" else P.line_fact("P", "V", "W"))
    if line == "touch":
        # the given straight line is the tangent PT
        g.update(l1=["line", P.order_on_line(list("BPUTD"), geo)])
    else:
        g.update(segs("PT") if kind == "in" else segs("PU"))
        g.update(l1=P.line_fact("B", "P", "D"), l2=P.line_fact("P", "U", "T") if kind == "in" else P.line_fact("P", "T", "U"))
    if foot:
        g.update(h0=eq([ang("O", "P", "B")], ["R"]))
    g.update(oT=["on", "T", "OA"], oV=["on", "V", "OA"], oC=["on", "C", "OA"], oU=["on", "U", "KC"], oW=["on", "W", "KC"],
             h1=["touch", "OA", "TP"], h2=["touch", "OA", "VP"], h3=["touch", "KC", "UP"], h4=["touch", "KC", "WP"],
             h5=["touch_out", "KC", "OA", "C"])
    return g, geo


def _trace(line, foot, kind):
    g, geo = _givens(line, foot, kind)
    names_ = "OABDPTVKCUW"
    t, refs = setup(g, *names_)
    _keep_names(t)
    R_ = dict(zip(names_, refs))
    O, A, B, D, Pp, T, V, K, C, U, W = refs[:11]
    kX = t.g("kX")
    # the configuration
    if line != "touch":
        t.step("rec.line_circle", [kX, O, A, B, D], f"the given straight line BD, drawn as far as need be, {'cuts the circle X' if line == 'cuts' else 'falls wholly without the circle X'}",
               decision=(["without", "cuts"],
                         "whether the given straight line cuts the circle X or falls without it"))
    t.step("rec.ray", [T, Pp, U], "U lies between P and T: the circle Y touches the tangent PT between P and its contact T, so Y lies between P and X" if kind == "in"
           else "U lies on PT produced beyond T: the circle Y touches the tangent beyond its contact T, so Y lies beyond X",
           decision=(["same", "opposite"],
                     "whether the circle Y touches the tangent PT between P and T or beyond T"))
    bis = _tangents(t, R_, line)
    if line != "touch":
        bis["line"] = _centre_on_bisector(t, R_, kind, bis)
    lc = line_of_centres_through_contact_without(t, O, K, C, t.g("h5"),
                                                 "X and Y touch without at C: the straight line joining their centres O, K passes through C")
    qT = t.step("lem.sq_of_equal", [bis["eT"]], "OT equals OA, so the square on OT equals the square on OA")
    fx = _fixed_circle(t, R_, line, foot, bis, qT)
    H = rH = rHL = None
    if foot:
        # P is the foot of the perpendicular from O: the foot of the perpendicular from T on OP is L itself
        H, rH = fx["L"], fx["rL"]
    elif line != "touch":
        # H, the foot of the perpendicular from T on OP; LH is at right angles to OP (where the given straight line
        # touches X, L is T, and the proof needs no foot on OP)
        L, F = fx["L"], fx["F"]
        ln, fn_ = L.value["pt"], F.value["pt"]
        hn = _name(t, "H")
        H = t.tool("c.I12", [T, O, Pp], hn, f"from T let fall T{hn} perpendicular on OP")
        rH = pick(H, H.value["facts"][0])
        t.step("g.join", [T, H], f"join T{hn}")
        eH = square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(t, O, T, Pp, H, bis["rT"], rH,
                square_out(t, "O", "T", "P"), square_out(t, "O", "P", "T"),
                f"OTP is right-angled at T and T{hn} is perpendicular to OP: the square on OT equals the rectangle OP, O{hn}")
        eH = t.step("ax.trans", [qT, eH], f"so the rectangle OP, O{hn} equals the square on OA")
        x = t.step("fig.same_angle", [B, F, O, Pp], f"P is on {fn_}B, so the angle O{fn_}P is the angle O{fn_}B")
        rFP = t.step("ax.trans", [x, fx["rF"]], f"so the angle O{fn_}P is a right angle")
        e = t.step("ax.trans", [eH, fx["eL"]], f"so the rectangles OP, O{hn} and O{fn_}, O{ln} are equal, each the square on the radius")
        rHL = point_cutting_off_equal_rectangle_is_foot_of_perpendicular(t, O, Pp, L, F, H, rFP, e,
                f"the rectangle OP, O{hn} equals the rectangle O{ln}, O{fn_}, and P{fn_} is perpendicular to O{ln}: {ln}{hn} is perpendicular to OP")
    pol = _polar_point(t, R_, kind, bis, lc)
    if foot:
        goal = _touching_at_foot(t, R_, kind, bis, lc, fx, H, rH, qT, pol)
    else:
        goal = _touching(t, R_, kind, bis, lc, fx, H, rH, rHL, qT, pol)
    return g, t, goal


# The names the solution gives the points it constructs, kept from the trace's start so that no square or other
# auxiliary point takes them first; X and Y name the two circles, so no point takes them.
KEPT = "FGSJLMIHEZQN"


def _keep_names(t):
    t.__dict__.setdefault("reserved", []).extend("XY" + KEPT)


def _name(t, c):
    """The kept name c, for the point about to be constructed."""
    t.reserved.remove(c)
    return c


def _polar_foot(t, R_, pol, qT):
    """Q, the foot of the perpendicular from Z on OK: the rectangle OK, OQ is the square on the radius
    (lem:rectangles_cut_off_by_perpendiculars on the triangle OKZ, right-angled at E, and OTE right-angled at T)."""
    O, K = R_["O"], R_["K"]
    E, Z = pol["E"], pol["Z"]
    en, zn = E.value["pt"], Z.value["pt"]
    qn = _name(t, "Q")
    t.step("g.join", [O, K], "join OK")
    Q = t.tool("c.I12", [Z, O, K], qn, f"from {zn} let fall {zn}{qn} perpendicular on OK")
    rQ = pick(Q, Q.value["facts"][0])
    t.step("g.join", [Z, Q], f"join {zn}{qn}")
    rc = rectangles_cut_off_by_perpendiculars(t, O, Z, K, Q, E, rQ, pol["rOEK"], square_out(t, "O", zn, "K"), square_out(t, "O", "K", zn),
            f"in the triangle OK{zn} the perpendiculars K{en} on O{zn} and {zn}{qn} on OK cut off at O equal rectangles: the rectangle O{zn}, O{en} equals the rectangle OK, O{qn}")
    x = t.step("ax.trans", [qT, pol["eE"]], f"the square on OA equals the square on OT, which is the rectangle O{en}, O{zn}")
    eQ = t.step("ax.trans", [x, rc], f"so the rectangle OK, O{qn} equals the square on OA, the square on the radius")
    return Q, rQ, eQ


def _middle_of_HC(t, R_, bis, lc, H, rH, pol, Q, rQ):
    """The straight line through O, H, Q, C, K (H on OP, Q on OK, K on OP and C on OK as proved), and Q the middle
    of HC: Z, the middle of the hypotenuse TC of the triangle THC right-angled at H, is as far from H as from C, and
    ZQ is at right angles to HC."""
    O, Pp, T, K, C = (R_[n] for n in "OPTKC")
    Z = pol["Z"]
    hn, zn, qn = (x.value["pt"] for x in (H, Z, Q))
    ln = {}
    ln["HKO"] = t.step("post.1.on_line", [bis["line"], O, Pp, H, K], f"{hn} is on OP, and K is on OP: {hn}, K, O are on one straight line")
    ln["QHO"] = t.step("post.1.on_line", [ln["HKO"], O, K, Q, H], f"{qn} is on OK, and {hn} is on OK: {qn}, {hn}, O are on one straight line")
    ln["QCO"] = t.step("post.1.on_line", [lc, O, K, Q, C], f"{qn} is on OK, and C is on OK: {qn}, C, O are on one straight line")
    ln["OHC"] = t.step("post.1.two_lines", [ln["HKO"], lc, O, H, C], f"{hn} and C are both on OK: O, {hn}, C are on one straight line")
    ln["HQC"] = t.step("post.1.two_lines", [ln["QHO"], ln["QCO"], H, Q, C], f"{hn}, {qn}, C are all on OK: they are on one straight line")
    rTHC = _carry_right(t, T, H, O, C, rH, ln["OHC"])
    t.step("g.join", [H, Z], f"join {hn}{zn}")
    eZH = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(t, T, H, C, Z, pol["eTZ"], rTHC,
            f"{zn} is the middle of the hypotenuse TC of the triangle T{hn}C, right-angled at {hn}: {zn}{hn} equals {zn}T")
    eZHC = t.step("ax.trans", [eZH, pol["eTZ"]], f"and T{zn} equals {zn}C: {zn}{hn} equals {zn}C")
    rZQH = _carry_right(t, Z, Q, O, H, rQ, ln["QHO"])
    rZQC = _carry_right(t, Z, Q, O, C, rQ, ln["QCO"])
    cQ = t.step("ax.common", [Z, Q], f"{zn}{qn} is common to the triangles {zn}{qn}{hn}, {zn}{qn}C")
    eHQ = right_triangles_hypotenuse_and_side(t, rZQH, rZQC, eZHC, cQ,
            f"the triangles {zn}{qn}{hn}, {zn}{qn}C are right-angled at {qn}, with the hypotenuses {zn}{hn}, {zn}C equal and {zn}{qn} common: {qn}{hn} equals {qn}C")
    return ln, eHQ


def _touching(t, R_, kind, bis, lc, fx, H, rH, rHL, qT, pol):
    """Q, the foot of the perpendicular from Z on OK, makes the rectangle OK, OQ the square on the radius, so the
    straight line through Q at right angles to OK is the polar of K. Q is the middle of HC; N, the middle of LC, is
    as far from H as from C (LHC is right-angled at H), so NQ is at right angles to HC: QN is the polar (where L is
    T, N is Z). MN, joining the middles of LO and LC, is parallel to OC and half of it, half the radius, and at
    right angles to the polar: the polar touches the circle about M with radius half the radius at N."""
    O, A, K, C = (R_[n] for n in "OAKC")
    Z, L = pol["Z"], fx["L"]
    zn, ln_ = Z.value["pt"], L.value["pt"]
    Q, rQ, eQ = _polar_foot(t, R_, pol, qT)
    qn = Q.value["pt"]
    if ln_ == "T":
        # the given straight line touches X at T, which is L: the middle of LC is Z, and ZQ is at right angles to OK
        N, nn, eN, rNQO = Z, zn, pol["eTZ"], rQ
        lQCO = t.step("post.1.on_line", [lc, O, K, Q, C], f"{qn} is on OK, and C is on OK: {qn}, C, O are on one straight line")
    else:
        hn = H.value["pt"]
        ln, eHQ = _middle_of_HC(t, R_, bis, lc, H, rH, pol, Q, rQ)
        lQCO = ln["QCO"]
        # N, the middle of LC, is as far from H as from C
        nn = _name(t, "N")
        t.step("g.join", [L, C], f"join {ln_}C")
        N = t.tool("c.I10", [L, C], nn, f"bisect {ln_}C at {nn}")
        eN = pick(N, P.facts_of(N.value)[0])
        rLHC = _carry_right(t, L, H, O, C, rHL, ln["OHC"])
        t.step("g.join", [H, N], f"join {hn}{nn}")
        eNH = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(t, L, H, C, N, eN, rLHC,
                f"{nn} is the middle of the hypotenuse {ln_}C of the triangle {ln_}{hn}C, right-angled at {hn}: {nn}{hn} equals {nn}{ln_}")
        eNHC = t.step("ax.trans", [eNH, eN], f"and {ln_}{nn} equals {nn}C: {nn}{hn} equals {nn}C")
        # NQ is at right angles to HC
        t.step("g.join", [N, Q], f"join {nn}{qn}")
        cN = t.step("ax.common", [N, Q], f"{nn}{qn} is common to the triangles {nn}{qn}{hn}, {nn}{qn}C")
        k = t.step("I.8", [eHQ, cN, eNHC], f"the triangles {nn}{qn}{hn}, {nn}{qn}C have their three sides equal: the angles {nn}{qn}{hn}, {nn}{qn}C are equal")
        aN = pick(k, eq([ang(nn, qn, hn)], [ang(nn, qn, "C")]))
        x = t.step("I.13", [N, Q, H, C, ln["HQC"]], f"{nn}{qn} stands on {hn}C ({hn}, {qn}, C are in one straight line): the angles {nn}{qn}{hn}, {nn}{qn}C together are two right angles")
        x = t.step("ax.subst", [x, aN], f"they are equal: twice the angle {nn}{qn}{hn} is two right angles", out=ang(nn, qn, "C"))
        rNQH = t.step("ax.halves", [x], f"halves of equals: the angle {nn}{qn}{hn} is a right angle")
        rNQO = _carry_right(t, N, Q, H, O, rNQH, ln["QHO"])
    pl = t.step("def.polar", [t.g("kX"), O, A, K, Q, N, eQ, rNQO],
                f"{qn} is on OK, the rectangle OK, O{qn} is the square on the radius, and {qn}{nn} is at right angles to OK: {qn}{nn} is the polar of K with respect to X")
    # MN is half the radius, and at right angles to the polar
    M, Z0, kM = fx["M"], fx["Z0"], fx["kM"]
    mn, z0n = M.value["pt"], Z0.value["pt"]
    par, half = line_joining_middles_of_two_sides_parallel_and_half(t, L, O, C, M, N, fx["eM"], eN,
            f"{mn}, {nn} are the middles of {ln_}O, {ln_}C: {mn}{nn} is parallel to OC and half of it")
    x = t.step("ax.trans", [half, pol["eC"]], f"OC is twice {mn}{nn}, and OC equals OA")
    x = t.step("ax.trans", [x, fx["half"]], f"so twice {mn}{nn} equals OA, which is twice {mn}{z0n}")
    eMN = t.step("ax.halves", [x], f"halves of equals: {mn}{nn} equals {mn}{z0n}")
    onN = t.step("def.circle", [kM, M, Z0, N, eMN], f"{mn}{nn} equals the radius {mn}{z0n}: {nn} is on the circle about {mn}")
    p2 = t.step("fig.par_on_line", [par, O, C, Q, lQCO], f"{qn} is on OC: {mn}{nn} is parallel to O{qn}")
    x = t.step("I.29.int", [p2, N, M, Q, O, N, Q], f"{nn}{qn} falls on the parallels {mn}{nn}, O{qn}: the interior angles {mn}{nn}{qn}, {nn}{qn}O together are two right angles")
    x = t.step("ax.subst", [x, rNQO], f"the angle {nn}{qn}O is a right angle", out=ang(nn, qn, "O"))
    rMNQ = t.step("ax.cancel", [x], f"take a right angle from both: the angle {mn}{nn}{qn} is a right angle")
    tch = _touches(t, kM, M, Z0, N, Q, rMNQ, eMN, onN, f"the polar touches the circle about {mn} at {nn}")
    return [pl.value, tch.value]


def _touching_at_foot(t, R_, kind, bis, lc, fx, H, rH, qT, pol):
    """P the foot of the perpendicular from O on the given straight line: L is H, the foot of the perpendicular from T
    on OP, so the middle M of OL is on OK with Q and C. Q is the middle of HC, and M the middle of OH, so MQ is half
    of OC (the parts of OC are twice MH and twice HQ where H lies between O and C, and OQ with twice MO and OQ where
    O lies between H and C): MQ is half the radius, so Q is on the circle about M, and the polar, at right angles to
    OK at Q, touches it there."""
    O, A, K, C = (R_[n] for n in "OAKC")
    M, Z0, kM = fx["M"], fx["Z0"], fx["kM"]
    hn, mn, z0n = (x.value["pt"] for x in (H, M, Z0))
    Q, rQ, eQ = _polar_foot(t, R_, pol, qT)
    qn = Q.value["pt"]
    ln, eHQ = _middle_of_HC(t, R_, bis, lc, H, rH, pol, Q, rQ)
    lMQO = t.step("post.1.on_line", [ln["QHO"], O, H, M, Q], f"{mn} is on O{hn}: {mn}, {qn}, O are on one straight line")
    # MQ is half of OC
    if kind == "in":
        lMQH = t.step("post.1.on_line", [ln["QHO"], H, O, M, Q], f"{mn} is on {hn}O: {mn}, {qn}, {hn} are on one straight line")
        x = t.step("fig.seg_sum_on_line", [O, H, C, ln["OHC"]], f"{hn} is on OC: OC is O{hn}, {hn}C together")
        y = t.step("fig.seg_sum", [O, M, H], f"{mn} is on O{hn}: O{hn} is O{mn}, {mn}{hn} together")
        x = t.step("ax.subst", [x, y], f"so OC is O{mn}, {mn}{hn}, {hn}C together", out=seg("O", hn))
        y = t.step("fig.seg_sum_on_line", [H, Q, C, ln["HQC"]], f"{qn} is on {hn}C: {hn}C is {hn}{qn}, {qn}C together")
        x = t.step("ax.subst", [x, y], f"so OC is O{mn}, {mn}{hn}, {hn}{qn}, {qn}C together", out=seg(hn, "C"))
        x = t.step("ax.subst", [x, fx["eM"]], f"O{mn} equals {mn}{hn}: OC is {mn}{hn} twice and {hn}{qn}, {qn}C", out=seg("O", mn))
        x = t.step("ax.subst", [x, eHQ], f"{qn}C equals {hn}{qn}: OC is {mn}{hn} twice and {hn}{qn} twice", out=seg(qn, "C"))
        y = t.step("fig.seg_sum_on_line", [M, H, Q, lMQH], f"{hn} is on {mn}{qn}: {mn}{qn} is {mn}{hn}, {hn}{qn} together")
    else:
        x = t.step("fig.seg_sum_on_line", [O, Q, C, ln["QCO"]], f"{qn} is on OC: OC is O{qn}, {qn}C together")
        x = t.step("ax.subst", [x, eHQ], f"{qn}C equals {hn}{qn}: OC is O{qn}, {hn}{qn} together", out=seg(qn, "C"))
        y = t.step("fig.seg_sum_on_line", [H, O, Q, ln["QHO"]], f"O is on {hn}{qn}: {hn}{qn} is {hn}O, O{qn} together")
        x = t.step("ax.subst", [x, y], f"so OC is O{qn} twice and {hn}O", out=seg(hn, qn))
        y = t.step("fig.seg_sum", [H, M, O], f"{mn} is on {hn}O: {hn}O is {hn}{mn}, {mn}O together")
        x = t.step("ax.subst", [x, y], f"so OC is O{qn} twice and {hn}{mn}, {mn}O", out=seg(hn, "O"))
        x = t.step("ax.subst", [x, fx["eM"]], f"{hn}{mn} equals {mn}O: OC is O{qn} twice and {mn}O twice", out=seg(hn, mn))
        y = t.step("fig.seg_sum_on_line", [M, O, Q, lMQO], f"O is on {mn}{qn}: {mn}{qn} is {mn}O, O{qn} together")
    y = t.step("ax.add", [y, y], f"so twice {mn}{qn} is twice those two together", side=[seg(mn, qn), seg(mn, qn)])
    x = t.step("ax.trans", [x, y], f"so OC is twice {mn}{qn}")
    x = t.step("ax.trans", [x, pol["eC"]], f"and OC equals OA: twice {mn}{qn} equals OA")
    x = t.step("ax.trans", [x, fx["half"]], f"which is twice {mn}{z0n}")
    eMQ = t.step("ax.halves", [x], f"halves of equals: {mn}{qn} equals {mn}{z0n}")
    onQ = t.step("def.circle", [kM, M, Z0, Q, eMQ], f"{mn}{qn} equals the radius {mn}{z0n}: {qn} is on the circle about {mn}")
    # the polar: at Q at right angles to OK
    nn = _name(t, "N")
    N = free_point(t, "c.I11", [Q, Q, O], nn, f"at {qn} draw {qn}{nn} at right angles to O{qn}")
    rN = pick(N, N.value["facts"][0])
    t.step("g.join", [Q, N], f"join {qn}{nn}")
    pl = t.step("def.polar", [t.g("kX"), O, A, K, Q, N, eQ, rN],
                f"{qn} is on OK, the rectangle OK, O{qn} is the square on the radius, and {qn}{nn} is at right angles to OK: {qn}{nn} is the polar of K with respect to X")
    x = t.step("fig.same_angle_on_line", [O, Q, N, M, lMQO], f"{mn} is on {qn}O: the angle {mn}{qn}{nn} is the angle O{qn}{nn}")
    rMQN = t.step("ax.trans", [x, rN], f"so the angle {mn}{qn}{nn} is a right angle")
    tch = _touches(t, kM, M, Z0, Q, N, rMQN, eMQ, onQ, f"the polar touches the circle about {mn} at {qn}")
    return [pl.value, tch.value]


def _touches(t, kM, M, Z0, N, Q, rMNQ, eMN, onN, what):
    """The straight line NQ, at right angles to the radius MN of the circle about M at its end N, touches it at N
    (lem:line_at_right_angles_to_radius_at_its_end_touches, taking the middle point of NQ on it)."""
    mn, nn, qn = (x.value["pt"] for x in (M, N, Q))
    side = t.segs["".join(sorted(nn + qn))]
    return line_at_right_angles_to_radius_at_its_end_touches(t, kM, M, Z0, N, Q, side, rMNQ, qn, 0.5,
            to_radius=eMN, on_T=onN,
            reason=f"{nn}{qn} is at right angles to the radius {mn}{nn} at its end {nn}: {what}")


def _polar_point(t, R_, kind, bis, lc):
    """The point Q of OK for which the rectangle OK, OQ is the square on the radius: the middle of CH. E, where the
    straight line touching X and Y at C meets PT, is as far from T and U as from C, and EO, EK bisect the angles TEC,
    CEU, so the angle OEK is right; the foot Z of the perpendicular from T on OE is the middle of TC, and the
    perpendicular from Z on OK falls at the middle Q of CH. The squares on OT is the rectangle OE, OZ (OTE is
    right-angled at T), which is the rectangle OK, OQ (the perpendiculars from K on OZ and from Z on OK)."""
    O, A, Pp, T, K, C, U = (R_[n] for n in "OAPTKCU")
    m = t.coords
    an_ = trace_fresh(t, 1)[0]
    en = _name(t, "E")
    # at C the straight line at right angles to OC, meeting PT at E
    E0 = _meet_place(m["C"], P.add_at(m["C"], (-(m["K"][1] - m["O"][1]), m["K"][0] - m["O"][0]), 1.0), m["P"], m["T"])
    left = P.cross(P.sub(m["O"], m["C"]), P.sub(E0, m["C"])) > 0
    Kc = free_point(t, "c.I11", [C, C, O] if left else [C, O, C], an_, f"at C draw C{an_} at right angles to CO, towards PT", avoid=[E0])
    rC = pick(Kc, Kc.value["facts"][0])
    E = line_meet(t, C, Kc, Pp, T, en)
    # the angles OCE, KCE are right
    x = t.step("fig.same_angle", [Kc, C, O, E], f"{en} is on C{an_}, so the angle OC{en} is the angle OC{an_}")
    rOCE = t.step("ax.trans", [x, rC], f"so the angle OC{en} is a right angle")
    rKCE = _carry_right(t, E, C, O, K, rOCE, lc)
    # the right angles at T and U
    rOTE = _carry_right(t, O, T, Pp, E, bis["rT"], None)
    rKUE = _carry_right(t, K, U, Pp, E, bis["rU"], None)
    eC = t.step("def.circle", [t.g("kX"), O, A, C, t.g("oC")], "C is on the circle X: OC equals OA")
    eTC = t.step("ax.trans", [bis["eT"], eC], "OT and OC both equal OA: OT equals OC")
    eTE, aT = right_triangles_on_common_hypotenuse_make_equal_angles_with_it(t, O, E, T, C, rOTE, rOCE, eTC,
            f"{en}T and {en}C touch X at T and C: they are equal and make equal angles with {en}O")
    eUE, aU = right_triangles_on_common_hypotenuse_make_equal_angles_with_it(t, K, E, U, C, rKUE, rKCE, bis["eU"],
            f"{en}U and {en}C touch Y at U and C: they are equal and make equal angles with {en}K")
    # the angle OEK is right
    x = t.step("I.13", [C, E, T, U], f"C{en} stands on TU: the angles C{en}T, C{en}U together are two right angles")
    y = t.step("fig.ang_sum", [T, E, C, O], f"{en}O lies within the angle T{en}C: it is made up of the angles T{en}O, O{en}C")
    y = t.step("ax.subst", [y, aT], f"they are equal: the angle T{en}C is twice the angle O{en}C", out=ang("T", en, "O"))
    z = t.step("fig.ang_sum", [U, E, C, K], f"{en}K lies within the angle U{en}C: it is made up of the angles U{en}K, K{en}C")
    z = t.step("ax.subst", [z, aU], f"they are equal: the angle U{en}C is twice the angle K{en}C", out=ang("U", en, "K"))
    x = t.step("ax.subst", [x, y], f"so twice the angle O{en}C and the angle C{en}U together are two right angles", out=ang("C", en, "T"))
    x = t.step("ax.subst", [x, z], f"and twice the angles O{en}C, C{en}K together are two right angles", out=ang("C", en, "U"))
    x = t.step("ax.halves", [x], f"halves of equals: the angles O{en}C, C{en}K together are a right angle")
    w = t.step("fig.ang_sum", [O, E, K, C], f"{en}C lies within the angle O{en}K: it is made up of the angles O{en}C, C{en}K")
    rOEK = t.step("ax.trans", [w, x], f"so the angle O{en}K is a right angle")
    # Z, where OE cuts TC, is the middle of TC, and TZ is at right angles to OE
    zn = _name(t, "Z")
    t.step("g.join", [T, C], "join TC")
    t.step("g.join", [O, E], f"join O{en}")
    Z = line_meet(t, O, E, T, C, zn)
    s1 = t.step("fig.same_angle", [O, E, T, Z], f"{zn} is on {en}O: the angle T{en}{zn} is the angle T{en}O")
    s2 = t.step("fig.same_angle", [O, E, C, Z], f"and the angle C{en}{zn} is the angle C{en}O")
    x = t.step("ax.trans", [s1, aT], f"so the angle T{en}{zn} equals the angle C{en}O")
    aZ = t.step("ax.trans", [x, s2], f"which is the angle C{en}{zn}")
    cZ = t.step("ax.common", [E, Z], f"{en}{zn} is common to the triangles T{en}{zn}, C{en}{zn}")
    k = t.step("I.4", [eTE, cZ, aZ], f"T{en}, {en}{zn} equal C{en}, {en}{zn} and contain equal angles: the triangles T{en}{zn}, C{en}{zn} are equal in all respects")
    eTZ = pick(k, eq([seg("T", zn)], [seg("C", zn)]))
    aTZ = pick(k, eq([ang(en, zn, "T")], [ang(en, zn, "C")]))
    x = t.step("I.13", [E, Z, T, C], f"{en}{zn} stands on TC: the angles {en}{zn}T, {en}{zn}C together are two right angles")
    x = t.step("ax.subst", [x, aTZ], f"they are equal: twice the angle {en}{zn}T is two right angles", out=ang(en, zn, "C"))
    rEZT = t.step("ax.halves", [x], f"halves of equals: the angle {en}{zn}T is a right angle")
    rOZT = _carry_right(t, T, Z, E, O, rEZT, None)
    eE = square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(t, O, T, E, Z, rOTE, rOZT, square_out(t, "O", "T", en), square_out(t, "O", en, "T"),
            f"OT{en} is right-angled at T and T{zn} is perpendicular to O{en}: the square on OT equals the rectangle O{en}, O{zn}")
    return dict(E=E, Z=Z, rOEK=rOEK, eTZ=eTZ, eE=eE, eC=eC)


def _carry_right(t, X, V, A, B, r, line):
    """The angle X V A is right (r) and B is on the straight line VA (line: the fact, where a proposition proved
    it; None where the trace knows it): the angle X V B is right. V between A and B, by I.13; B on the ray VA, it
    is the same angle."""
    m = t.coords
    x_, v_, a_, b_ = (p.value["pt"] for p in (X, V, A, B))
    on = "" if line is None else f" ({''.join(line.value[1])} are in one straight line)"
    if P.between(m[a_], m[v_], m[b_]):
        x = t.step("I.13", [X, V, A, B] + ([line] if line is not None else []),
                   f"{x_}{v_} stands on {a_}{b_}{on}: the angles {x_}{v_}{a_}, {x_}{v_}{b_} together are two right angles")
        x = t.step("ax.subst", [x, r], f"the angle {x_}{v_}{a_} is a right angle", out=ang(x_, v_, a_))
        return t.step("ax.cancel", [x], f"take a right angle from both: the angle {x_}{v_}{b_} is a right angle")
    if line is None:
        x = t.step("fig.same_angle", [A, V, X, B], f"{b_} is on {v_}{a_}: the angle {x_}{v_}{b_} is the angle {x_}{v_}{a_}")
    else:
        x = t.step("fig.same_angle_on_line", [A, V, X, B, line],
                   f"{b_} is on {v_}{a_}{on}: the angle {x_}{v_}{b_} is the angle {x_}{v_}{a_}")
    return t.step("ax.trans", [x, r], f"so the angle {x_}{v_}{b_} is a right angle")


def _meet_place(p, q, a, b):
    """Where the straight lines pq and ab meet."""
    u, w = P.sub(q, p), P.sub(b, a)
    s_ = P.cross(P.sub(a, p), w) / P.cross(u, w)
    return (p[0] + s_ * u[0], p[1] + s_ * u[1])


def _contact(t, R_, x, c, p, k, thr, hp, onp):
    """The straight line from x touches the circle k (centre c, drawn through thr) at p: cp is a radius, and it is at
    right angles to the tangent (lem:tangent_at_right_angles_to_radius). Returns the right angle at p and cp = c thr."""
    X, Cc, Pp, K, T0 = R_[x], R_[c], R_[p], t.g(k), R_[thr]
    rp = t.step("def.circle", [K, Cc, T0, Pp, t.g(onp)], f"{p} is on the circle with centre {c}: {c}{p} equals {c}{thr}")
    r = tangent_at_right_angles_to_radius(t, K, Cc, T0, Pp, X, X, t.g(hp), f"{x}{p} touches the circle with centre {c} at {p}, so {c}{p} is at right angles to it",
                                          radius=rp)
    return r, rp


def _equally_inclined(t, R_, x, c, p, q, r1, rp, r2, rq, thr):
    """The straight lines from x touch the circle with centre c at p and q (r1, r2 the right angles there, rp, rq the
    radii): the angles pxc, qxc are equal (lem:right_triangles_on_common_hypotenuse_make_equal_angles_with_it)."""
    e = t.step("ax.trans", [rp, rq], f"{c}{p} and {c}{q} both equal {c}{thr}: {c}{p} equals {c}{q}")
    _, b = right_triangles_on_common_hypotenuse_make_equal_angles_with_it(t, R_[c], R_[x], R_[p], R_[q], r1, r2, e,
                                    f"the tangents {x}{p}, {x}{q} from {x} make equal angles with {x}{c}")
    return b


def _tangents(t, R_, line):
    """The right angles the tangents make with the radii at their contacts. Where the given straight line touches X
    the proof uses only the tangent PT and the circle Y's contact U with it; otherwise it also shows that K lies on
    PO (_centre_on_bisector), which needs the other tangent PV and Y's contact W with it."""
    rT, eT = _contact(t, R_, "P", "O", "T", "kX", "A", "h1", "oT")
    if line == "touch":
        rU, eU = _contact(t, R_, "P", "K", "U", "kY", "C", "h3", "oU")
        return dict(rT=rT, eT=eT, rU=rU, eU=eU)
    rV, eV = _contact(t, R_, "P", "O", "V", "kX", "A", "h2", "oV")
    aO = _equally_inclined(t, R_, "P", "O", "T", "V", rT, eT, rV, eV, "A")
    rU, eU = _contact(t, R_, "P", "K", "U", "kY", "C", "h3", "oU")
    rW, eW = _contact(t, R_, "P", "K", "W", "kY", "C", "h4", "oW")
    aK = _equally_inclined(t, R_, "P", "K", "U", "W", rU, eU, rW, eW, "C")
    return dict(rT=rT, eT=eT, rU=rU, eU=eU, aO=aO, aK=aK)


def _centre_on_bisector(t, R_, kind, tg):
    """K lies on PO: PO and PK both bisect the angle TPV."""
    O, Pp, T, V, K, U, W = (R_[n] for n in "OPTVKUW")
    aO, aK = tg["aO"], tg["aK"]
    x = t.step("fig.ang_sum", [T, Pp, V, O], "PO lies within the angle TPV: it is made up of the angles TPO, OPV")
    dO = t.step("ax.subst", [x, aO], "they are equal: the angle TPV is twice the angle TPO", out=ang("V", "P", "O"))
    s1 = t.step("fig.same_angle", [T, Pp, K, U], "U is on PT, so the angle UPK is the angle TPK")
    s2 = t.step("fig.same_angle", [V, Pp, K, W], "W is on PV, so the angle WPK is the angle VPK")
    x = t.step("ax.subst", [aK, s1], "so the angle TPK equals the angle WPK", out=ang("U", "P", "K"))
    aK2 = t.step("ax.subst", [x, s2], "which is the angle VPK", out=ang("W", "P", "K"))
    x = t.step("fig.ang_sum", [T, Pp, V, K], "PK lies within the angle TPV: it is made up of the angles TPK, KPV")
    dK = t.step("ax.subst", [x, aK2], "they are equal: the angle TPV is twice the angle TPK", out=ang("V", "P", "K"))
    x = t.step("ax.trans", [dO, dK], "so twice the angle TPO equals twice the angle TPK")
    e = t.step("ax.halves", [x], "halves of equals are equal: the angle TPO equals the angle TPK")
    m = t.coords
    first, second = ("K", "O") if kind == "in" else ("O", "K")

    def argue(sub, sup, args):
        T_, P_, X1, X2 = (sub.g(n) for n in ("T", "P", second, first))
        w = sub.step("ax.whole_part_ang", [T_, P_, X1, X2],
                     f"P{first} would fall within the angle TP{second}: the angle TP{second} would be greater than its part TP{first}")
        sub.step("ax.absurd", [w, args[0]], "but they are equal: impossible")
    sfig = {n: pt(n, *m[n]) for n in ("T", "P", second)}
    far = m[second]
    w0 = P.sub(far, m["P"])
    tw = P.sub(m["T"], m["P"])
    at = (m["P"][0] + 0.6 * w0[0] + 0.12 * tw[0], m["P"][1] + 0.6 * w0[1] + 0.12 * tw[1])
    sfig[first] = pt(first, *at)
    sfig.update(segs("TP"))
    n1 = t.suppose(["not", P.line_fact("P", "K", "O") if kind == "in" else P.line_fact("P", "O", "K")], sfig, [e],
                   f"suppose K were not on the straight line PO: K and O are on one side of PT, so one of PK, PO would fall within the angle the other makes with PT; let P{first} fall within the angle TP{second} (if P{second} fell within TP{first}, the same with the two exchanged)",
                   argue)
    ln = t.step("ax.not_not", [n1], "it is impossible that K is not on PO: P, K, O are in one straight line" if kind == "in"
                else "it is impossible that K is not on PO: P, O, K are in one straight line, K on PO produced beyond O")
    return ln


def _foot_place(p, a, b):
    w = P.sub(b, a)
    q = P.dot(P.sub(p, a), w) / P.dot(w, w)
    return (a[0] + q * w[0], a[1] + q * w[1])


def _fixed_circle(t, R_, line, foot, bis, qT):
    """The fixed circle, from X and the given straight line alone: F the foot of the perpendicular from O on the
    line, L the point of OF for which the rectangle OF, OL is the square on the radius, M the middle of OL, and the
    circle about M through the middle of LA, whose radius is half the radius of X. L is found by the right-angled
    triangle with the radius for one side and OF or OL for its hypotenuse: the line without X, the tangent from F
    (its contact S on the circle on the diameter OF, III.31) and the perpendicular from S on OF; the line cutting X,
    the perpendicular to the radius at a point where the line cuts X, meeting OF produced at L; the line touching X,
    L is its contact T; P at the foot, F is P, and L is the foot of the perpendicular on OP from T, the contact of
    the tangent from F."""
    O, A, B, D, Pp, T = (R_[n] for n in "OABDPT")
    kX = t.g("kX")
    m = t.coords
    out = {}
    if line == "touch":
        # the given straight line touches X at T, which is L
        out.update(F=T, L=T)
    elif foot:
        # P is F: the tangent PT is the tangent from F, and L is the foot of the perpendicular from T on OP
        t.step("g.join", [O, Pp], "join OP")
        ln = _name(t, "L")
        L = t.tool("c.I12", [T, O, Pp], ln, f"from T let fall T{ln} perpendicular on OP")
        rL = pick(L, L.value["facts"][0])
        t.step("g.join", [T, L], f"join T{ln}")
        out.update(F=Pp, L=L, rL=rL)
    else:
        fn = _name(t, "F")
        F = t.tool("c.I12", [O, B, D], fn, f"from O let fall O{fn} perpendicular on the given straight line BD")
        rF = pick(F, F.value["facts"][0])
        t.step("g.join", [O, F], f"join O{fn}")
        if line == "without":
            gn = _name(t, "G")
            G = t.tool("c.I10", [O, F], gn, f"bisect O{fn} at {gn}")
            eG = pick(G, P.facts_of(G.value)[0])
            kG = t.step("g.circle", [G, O], f"with centre {gn} and distance {gn}O describe a circle")
            sn = _name(t, "S")
            r = math.dist(m["O"], m["A"])
            h = math.dist(m["O"], m[fn])
            phi = math.atan2(m[fn][1] - m["O"][1], m[fn][0] - m["O"][0])
            be = math.acos(r / h)
            cands = [(m["O"][0] + r * math.cos(phi + sg * be), m["O"][1] + r * math.sin(phi + sg * be)) for sg in (1, -1)]
            S0 = max(cands, key=lambda c: math.dist(c, m["P"]))
            S = t.step("g.mark", [kG, kX, G, O, O, A], f"mark {sn} where this circle cuts the circle X", result=pt(sn, *S0))
            t.step("g.join", [O, S], f"join O{sn}")
            t.step("g.join", [S, F], f"join {sn}{fn}")
            onF = t.step("def.circle", [kG, G, O, F, eG], f"{gn}{fn} equals {gn}O: {fn} is on the circle about {gn}")
            rS = angle_in_semicircle_right(t, kG, G, O, F, S, f"the angle O{sn}{fn} is in the semicircle on O{fn}: it is a right angle",
                                           ons={fn: onF})
            ln = _name(t, "L")
            L = t.tool("c.I12", [S, O, F], ln, f"from {sn} let fall {sn}{ln} perpendicular on O{fn}")
            rL = pick(L, L.value["facts"][0])
            t.step("g.join", [S, L], f"join {sn}{ln}")
            e = square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(t, O, S, F, L, rS, rL,
                    square_out(t, "O", sn, fn), square_out(t, "O", fn, sn),
                    f"O{sn}{fn} is right-angled at {sn} and {sn}{ln} is perpendicular to O{fn}: the square on O{sn} equals the rectangle O{fn}, O{ln}")
            eS = t.step("def.circle", [kX, O, A, S], f"{sn} is on the circle X: O{sn} equals OA")
        else:
            # the line cuts X: at a point S where it cuts X, the perpendicular to OS meets OF produced at L
            sn, nn_, ln = _name(t, "S"), _name(t, "J"), _name(t, "L")
            r = math.dist(m["O"], m["A"])
            h = math.dist(m["O"], m[fn])
            u = P.sub(m["D"], m[fn])
            lu = math.hypot(*u)
            S0 = P.add_at(m[fn], u, math.sqrt(r * r - h * h))
            S = t.step("g.mark", [t.segs["BD"], kX, B, D, O, A], f"mark {sn} where the given straight line cuts the circle X, on the side of {fn} towards D",
                       result=pt(sn, *S0))
            t.step("g.join", [O, S], f"join O{sn}")
            L0 = P.add_at(m["O"], P.sub(m[fn], m["O"]), r * r / h)
            left = P.cross(P.sub(m["O"], S0), P.sub(L0, S0)) > 0
            J = free_point(t, "c.I11", [S, S, O] if left else [S, O, S], nn_, f"at {sn} draw {sn}{nn_} at right angles to O{sn}", avoid=[L0])
            rJ = pick(J, J.value["facts"][0])
            L = line_meet(t, S, J, O, F, ln)
            x = t.step("fig.same_angle", [J, S, O, L], f"{ln} is on {sn}{nn_}: the angle O{sn}{ln} is the angle O{sn}{nn_}")
            rS = t.step("ax.trans", [x, rJ], f"so the angle O{sn}{ln} is a right angle")
            arm = next(c for c in P.letters(P.eq_sides_of(P.one_fact(rF.value))[1][0] if P.eq_sides_of(P.one_fact(rF.value))[0] == ["R"]
                                            else P.eq_sides_of(P.one_fact(rF.value))[0][0]) if c not in ("O", fn))
            rFS = _carry_right(t, O, F, R_[arm], S, rF, None)
            e = square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(t, O, S, L, F, rS, rFS,
                    square_out(t, "O", sn, ln), square_out(t, "O", ln, sn),
                    f"O{sn}{ln} is right-angled at {sn} and {sn}{fn} is perpendicular to O{ln}: the square on O{sn} equals the rectangle O{ln}, O{fn}")
            eS = t.step("def.circle", [kX, O, A, S], f"{sn} is on the circle X: O{sn} equals OA")
        q = t.step("lem.sq_of_equal", [eS], f"so the square on O{sn} equals the square on OA")
        out["eL"] = t.step("ax.trans", [q, e], f"so the rectangle O{fn}, O{ln} equals the square on OA, the square on the radius")
        out.update(F=F, L=L, rF=rF)
    L = out["L"]
    ln = L.value["pt"]
    mn, z0n = _name(t, "M"), _name(t, "I")
    M = t.tool("c.I10", [O, L], mn, f"bisect O{ln} at {mn}")
    eM = pick(M, P.facts_of(M.value)[0])
    t.step("g.join", [L, A], f"join {ln}A")
    Z0 = t.tool("c.I10", [L, A], z0n, f"bisect {ln}A at {z0n}")
    eZ0 = pick(Z0, P.facts_of(Z0.value)[0])
    t.step("g.join", [O, A], "join OA")
    _, half = line_joining_middles_of_two_sides_parallel_and_half(t, L, O, A, M, Z0, eM, eZ0,
            f"{mn}, {z0n} are the middles of {ln}O, {ln}A: {mn}{z0n} is half of OA")
    kM = t.step("g.circle", [M, Z0], f"with centre {mn} and distance {mn}{z0n} describe a circle: its radius is half the radius of X, and it is fixed, for {ln} and {mn} are found from X and the given straight line alone")
    out.update(M=M, Z0=Z0, eM=eM, half=half, kM=kM)
    return out


def solve():
    """Eight figures: the given straight line falling without X with P off the foot of the perpendicular from O and
    at the foot, cutting X, and touching X; in each, Y between P and X or beyond X."""
    traces, first = [], None
    for line, foot in (("without", False), ("without", True), ("cuts", False), ("touch", False)):
        for kind in ("in", "out"):
            g, t, goal = _trace(line, foot, kind)
            t.goal = goal
            name = f"polar_touches_fixed_circle_line_{line}{'_P_at_foot' if foot else ''}_Y_{'between_P_and_X' if kind == 'in' else 'beyond_X'}"
            traces.append((name, t))
            if first is None:
                first = g
    first["goal"] = traces[0][1].goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return first, traces
