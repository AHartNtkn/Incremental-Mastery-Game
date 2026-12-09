KIND = "position"

# The circle with centre O and diameter AOB; M any point of AB, MQ at right angles to AB meeting the circle at Q.
# The rectangle OM, MQ is greatest when Q is at P, the point of the circle where the angle POB is half a right
# angle (OK equals KP, K the foot of the perpendicular from P): for every other Q twice the rectangle OM, MQ falls
# short of the square on the radius, which is twice the rectangle OK, KP, by the square on the difference of OM
# and MQ (II.7). The tangent at P meets OB produced at T and the perpendicular to AB through O at V (the
# problem's R; the letter R names the right angle here), and VP equals PT. Which of OM, MQ is the greater turns
# on where Q lies: with M on OB, between P and B or beyond P; with M on OA, between N and A or beyond N, N the
# point where the angle NOA is half a right angle. Each is its own figure and trace. Q on the other side of AB
# is the same trace on the mirrored figure (OS is drawn on the side of Q); M at O or at an end of AB leaves no
# rectangle, and Q at P is the position itself.

O0, RAD, TILT = (0.46, 0.4), 0.34, math.radians(7)


def _at(deg, k=1.0):
    u = (math.cos(TILT), math.sin(TILT))
    n = (-u[1], u[0])
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (O0[0] + k * RAD * (c * u[0] + s * n[0]), O0[1] + k * RAD * (c * u[1] + s * n[1]))


def _figure(deg):
    """Q at `deg` degrees from OB; M, its foot on AB, on OB or OA as deg is less or more than a right angle."""
    circle = {"circle": ["O", "A"]}
    Q0 = _at(deg)
    M0 = _at(0, math.cos(math.radians(deg)))
    g = {"O": pt("O", *O0), "A": pt("A", *_at(180)), "B": dict(pt("B", *_at(0)), on=[circle]),
         "M": pt("M", *M0), "Q": dict(pt("Q", *Q0), on=[circle])}
    g.update(segs("AB", "MQ"))
    g.update(k=circle, l1=P.line_fact("A", "O", "B"), l2=P.line_fact("A", "M", "B"), h1=eq([ang("Q", "M", "B")], ["R"]))
    g["goal"] = [P.gt([P.rect("O", "K", "K", "P")], [P.rect("O", "M", "M", "Q")]), eq([seg("V", "P")], [seg("P", "T")])]
    return g


def _trace(end, case):
    deg = {"between": 27, "beyond": 64}[case]
    deg = deg if end == "B" else 180 - deg
    g = _figure(deg)
    sq, rect = P.sq, P.rect
    t, (O, A, B, M, Q) = setup(g, *"OABMQ")
    k = t.g("k")
    # the problem's own letters for the points still to come: no lemma's figure takes them
    t.__dict__.setdefault("reserved", []).extend("TV")
    S = free_point(t, "c.I11", [O, A, B], "S", "at O draw OS at right angles to AB, on the side of Q")
    rAS = pick(S, P.facts_of(S.value)[0])
    t.step("g.join", [O, S], "join OS")
    rS = t.step("I.13", [S, O, A, B], "SO stands on the straight line AB: the angles SOA, SOB together equal two right angles")
    rS = t.step("ax.subst", [rS, rAS], "the angle SOA is a right angle", out=ang("A", "O", "S"))
    rS = t.step("ax.cancel", [rS], "take a right angle from each: the angle BOS is a right angle")
    # P: the right angle BOS, between OB and the perpendicular OS to AB, bisected
    # (W is taken apart from the middle of OP, where the perpendicular from K on OP falls)
    Pp, ePOB, halfR = _half_right(t, k, O, A, B, S, rS, "W", "P", 45, avoid=[_at(45, 0.5)])
    K = t.tool("c.I12", [Pp, A, B], "K", "from P draw PK perpendicular to AB")
    rK = t.step("ax.trans", [pick(K, P.facts_of(K.value)[0]), t.step("fig.same_angle", [A, K, Pp, O], "O is on KA: the angle PKO is the angle PKA")],
                "so the angle OKP is a right angle")
    # OK equals KP
    a = t.step("I.32.sum", [O, K, Pp], "the three angles of the triangle OKP together equal two right angles")
    a = t.step("ax.subst", [a, rK], "the angle OKP is a right angle", out=ang("O", "K", "P"))
    a = t.step("ax.cancel", [a], "take a right angle from each: the angles KOP, OPK together are a right angle")
    kop = t.step("fig.same_angle", [B, O, Pp, K], "K is on OB: the angle KOP is the angle BOP")
    a = t.step("ax.subst", [a, kop], "the angle KOP is the angle BOP", out=ang("K", "O", "P"))
    a = t.step("ax.trans", [a, halfR], "so the angles BOP, OPK together equal twice the angle BOP")
    eOPK = t.step("ax.cancel", [a], "take the angle BOP from each: the angle OPK equals the angle BOP")
    eOPK = t.step("ax.trans", [eOPK, kop], "which is the angle KOP")
    eOK_KP = t.step("I.6", [eOPK], "the angles KOP, KPO are equal, so KO equals KP")
    # OKPY: the parallelogram on OK, KP, a square, so the rectangle OK, KP is the square on OK
    Y, pPY, _ = parallel_meet(t, Pp, A, B, O, S, "Y", None,
                              line=parallel_line(t, Pp, A, B, trace_fresh(t, 1, avoid="Y")[0], "through P draw a straight line parallel to AB", [(O, S)]))
    rKS = t.step("ax.trans", [t.step("fig.same_angle", [B, O, S, K], "K is on OB: the angle KOS is the angle BOS"), rS],
                 "so the angle KOS is a right angle")
    rYO = t.step("fig.same_angle", [S, O, K, Y], "Y is on OS: the angle KOY is the angle KOS")
    rYO = t.step("ax.trans", [rYO, rKS], "so the angle KOY is a right angle")
    pOY_KP = t.step("I.28", [t.step("ax.add", [rYO, rK], "the angles YOK, OKP together are two right angles",
                                     result=eq([ang("Y", "O", "K"), ang("O", "K", "P")], ["R", "R"])),
                             O, Y, K, Pp, O, K],
                    "OK falls on OY and KP making the interior angles on one side two right angles: OY is parallel to KP")
    pOK_PY = pPY
    pg = t.step("def.parallelogram_from", [O, K, Pp, Y, pOK_PY, pOY_KP], "OK is parallel to YP and OY to KP: OKPY is a parallelogram")
    i34 = t.step("I.34", [pg], "the opposite sides and angles of the parallelogram OKPY are equal")
    rP = t.step("ax.trans", [rYO, pick(i34, eq([ang("K", "O", "Y")], [ang("K", "P", "Y")]))], "the angle KPY equals the angle KOY: it is a right angle")
    rY = t.step("ax.trans", [rK, pick(i34, eq([ang("O", "K", "P")], [ang("O", "Y", "P")]))], "the angle OYP equals the angle OKP: it is a right angle")
    sqf = t.step("def.square_from", [O, K, Pp, Y, eOK_KP, pick(i34, eq([seg("O", "K")], [seg("P", "Y")])), pick(i34, eq([seg("K", "P")], [seg("O", "Y")])),
                                     rYO, rK, rP, rY],
                 "the four sides of OKPY are equal and its four angles right angles: it is a square")
    r1 = t.step("def.II.1", [pg, rK], "OKPY is right-angled at K: it is the rectangle OK, KP")
    r2 = t.step("lem.square_figure", [sqf, O, K], "the square OKPY is the square on OK")
    eRect = t.step("ax.trans", [r1, r2], "so the rectangle OK, KP is the square on OK")
    # the square on the radius is twice the rectangle OK, KP
    q1 = t.step("I.47", [rK], "the triangle OKP is right-angled at K: the square on OP equals the squares on OK, KP")
    q1 = t.step("ax.subst", [q1, t.step("lem.sq_of_equal", [eOK_KP], "KO equals KP, so the squares on them are equal")],
                "the square on KP equals the square on OK", out=sq("K", "P"))
    q1 = t.step("ax.subst", [q1, eRect], "the square on OK is the rectangle OK, KP", out=sq("O", "K"))
    q1 = t.step("ax.subst", [q1, eRect], "and so is the other: the square on OP is twice the rectangle OK, KP", out=sq("O", "K"))
    # which of OA, OB M lies on
    t.step("rec.side", [O, S, M, B], "M and B lie on the same side of OS: M is on OB" if end == "B" else "M and B lie on opposite sides of OS: M is on OA",
           decision=(["same", "opposite"], "whether M lies on OB (M and B on the same side of OS) or on OA (on the other side)"))
    E = B if end == "B" else A
    if end == "B":
        rM = t.step("I.13", [Q, M, B, O], "QM stands on the straight line AB: the angles QMB, QMO together equal two right angles")
        rM = t.step("ax.subst", [rM, t.g("h1")], "the angle QMB is a right angle", out=ang("Q", "M", "B"))
        rM = t.step("ax.cancel", [rM], "take a right angle from each: the angle QMO is a right angle")
        rE = rS
        Pc, half = Pp, halfR
    else:
        rM = t.step("ax.trans", [t.g("h1"), t.step("fig.same_angle", [B, M, Q, O], "O is on MB: the angle QMO is the angle QMB")],
                    "so the angle QMO is a right angle")
        rE = rAS
        # N: the right angle AOS bisected, as P halves BOS
        Pc, _, half = _half_right(t, k, O, A, A, S, rAS, "L", "N", 135)
    # the square on the radius is also the squares on OM, MQ
    q2 = t.step("I.47", [rM], "the triangle OMQ is right-angled at M: the square on OQ equals the squares on OM, MQ")
    eOQ = t.step("def.circle", [k, O, A, Q], "Q is on the circle: OQ equals OA")
    eOP = t.step("def.circle", [k, O, A, Pp], "P is on the circle: OP equals OA")
    eOQ_OP = t.step("ax.trans", [eOQ, eOP], "so OQ equals OP")
    q2 = t.step("ax.subst", [q2, t.step("lem.sq_of_equal", [eOQ_OP], "OQ equals OP, so the squares on them are equal")],
                "the square on OQ is the square on OP", out=sq("O", "Q"))
    q3 = t.step("ax.trans", [q1, q2], "so twice the rectangle OK, KP equals the squares on OM, MQ")
    # which of OM, MQ is the greater: where Q lies with respect to OP (OB side) or ON (OA side)
    between = case == "between"
    e, pc = E.value["pt"], Pc.value["pt"]
    t.step("rec.between", [O, E, Pc, Q], f"OQ lies within the angle {e}O{pc}: Q is between {pc} and {e}" if between
           else f"O{pc} lies within the angle {e}OQ: Q is beyond {pc} from {e}",
           decision=(["OQ", f"O{pc}"], f"whether Q lies between {pc} and {e} (OQ within the angle {e}O{pc}, and OM the greater of OM, MQ) "
                     f"or beyond {pc} (O{pc} within the angle {e}OQ, and MQ the greater)"))
    moq = t.step("fig.same_angle", [E, O, Q, M], f"M is on O{e}: the angle MOQ is the angle {e}OQ")
    c = t.step("I.32.sum", [O, M, Q], "the three angles of the triangle OMQ together equal two right angles")
    c = t.step("ax.subst", [c, rM], "the angle OMQ is a right angle", out=ang("O", "M", "Q"))
    c = t.step("ax.cancel", [c], "take a right angle from each: the angles MOQ, OQM together are a right angle")
    c = t.step("ax.trans", [c, half], f"so the angles MOQ, OQM together are twice the angle {e}O{pc}")
    if between:
        w = t.step("ax.whole_part_ang", [E, O, Pc, Q], f"OQ is within the angle {e}O{pc}: the angle {e}O{pc} is greater than the angle {e}OQ")
        w = t.step("ax.trans_unequal", [w, moq], f"which is the angle MOQ: the angle {e}O{pc} is greater than the angle MOQ")
        w = t.step("ax.add_unequal", [w, w], f"so twice the angle {e}O{pc} is greater than twice the angle MOQ")
        w = t.step("ax.subst", [w, c], f"twice the angle {e}O{pc} is the angles MOQ, OQM together", out=ang(pc, "O", e))
        w = t.step("ax.cancel", [w], "take the angle MOQ from each: the angle OQM is greater than the angle MOQ")
        gtr = t.step("I.19", [w], "the greater angle OQM of the triangle OMQ has the greater side OM opposite it: OM is greater than MQ")
        # from OM, the greater, cut off OX equal to MQ, the less: MO is cut at X, the part XO
        X = t.tool("c.I3.on", [M, O, M, Q, gtr], "X", "from OM cut off OX equal to MQ")
        far, less = "O", "MQ"
    else:
        w = t.step("ax.whole_part_ang", [E, O, Q, Pc], f"O{pc} is within the angle {e}OQ: the angle {e}OQ is greater than the angle {e}O{pc}")
        w = t.step("ax.trans_unequal", [w, moq], f"the angle {e}OQ is the angle MOQ: the angle MOQ is greater than the angle {e}O{pc}")
        w = t.step("ax.add_unequal", [w, w], f"so twice the angle MOQ is greater than twice the angle {e}O{pc}")
        w = t.step("ax.subst", [w, c], f"twice the angle {e}O{pc} is the angles MOQ, OQM together", out=ang(pc, "O", e))
        w = t.step("ax.cancel", [w], "take the angle MOQ from each: the angle MOQ is greater than the angle OQM")
        gtr = t.step("I.19", [w], "the greater angle MOQ of the triangle OMQ has the greater side MQ opposite it: MQ is greater than OM")
        # from QM, the greater, cut off QX equal to MO, the less: MQ is cut at X, the part XQ
        X = t.tool("c.I3.on", [M, Q, O, M, gtr], "X", "from QM cut off QX equal to OM")
        far, less = "Q", "OM"
    eX = pick(X, P.facts_of(X.value)[0])
    # II.7 on the greater of OM, MQ cut at X, its part at the end away from M equal to the less
    Fr = t.points[far]
    ii7 = squares_on_whole_and_part(t, M, X, Fr, f"M{far} is cut at X: the squares on M{far}, {far}X together equal twice the rectangle M{far}, {far}X "
                                    "with the square on MX", away=t.points[{"O": "Q", "Q": "O"}[far]])
    # the rectangle on the greater and MX is the rectangle OM, MQ: the parallelogram OMQD
    D, pQD, _ = parallel_meet(t, Q, A, B, O, S, "D", None,
                              line=parallel_line(t, Q, A, B, trace_fresh(t, 1, avoid="D")[0], "through Q draw a straight line parallel to AB", [(O, S)]))
    zO = t.step("ax.trans", [t.step("fig.same_angle", [S, O, E, D], f"D is on OS: the angle {e}OD is the angle {e}OS"), rE],
                f"so the angle {e}OD is a right angle")
    zO = t.step("ax.trans", [t.step("fig.same_angle", [E, O, D, M], f"M is on O{e}: the angle MOD is the angle {e}OD"), zO], "so the angle MOD is a right angle")
    pOD_MQ = t.step("I.28", [t.step("ax.add", [zO, rM], "the angles DOM, OMQ together are two right angles",
                                     result=eq([ang("D", "O", "M"), ang("O", "M", "Q")], ["R", "R"])),
                             O, D, M, Q, O, M],
                    "OM falls on OD and MQ making the interior angles on one side two right angles: OD is parallel to MQ")
    pgQ = t.step("def.parallelogram_from", [O, M, Q, D, pQD, pOD_MQ], "OM is parallel to DQ and OD to MQ: OMQD is a parallelogram")
    rq1 = t.step("def.II.1", [pgQ, rM], "OMQD is right-angled at M: it is the rectangle OM, MQ")
    i34Q = t.step("I.34", [pgQ], "the opposite sides and angles of the parallelogram OMQD are equal")
    if far == "O":
        eZ = t.step("ax.trans", [pick(i34Q, eq([seg("O", "D")], [seg("M", "Q")])), eX], "OD equals MQ, which equals OX")
        rq2 = t.step("def.II.1", [pgQ, zO, eZ], "OMQD is right-angled at O: it is contained by MO, OD, and OD equals OX, so it is the rectangle MO, OX")
    else:
        zQ = t.step("ax.trans", [zO, pick(i34Q, eq([ang("D", "O", "M")], [ang("D", "Q", "M")]))],
                    "the angle MQD equals the angle MOD: it is a right angle")
        eZ = t.step("ax.trans", [pick(i34Q, eq([seg("Q", "D")], [seg("O", "M")])), eX], "QD equals OM, which equals QX")
        rq2 = t.step("def.II.1", [pgQ, zQ, eZ], "OMQD is right-angled at Q: it is contained by MQ, QD, and QD equals QX, so it is the rectangle MQ, QX")
    eR = t.step("ax.trans", [rq2, rq1], f"so the rectangle M{far}, {far}X is the rectangle OM, MQ")
    sq_eq = t.step("lem.sq_of_equal", [eX], f"{far}X equals {less}, so the squares on them are equal")
    v = t.step("ax.subst", [ii7, sq_eq], f"the square on {far}X is the square on {less}", out=sq(far, "X"))
    v = t.step("ax.subst", [v, eR], f"the rectangle M{far}, {far}X is the rectangle OM, MQ", out=rect("M", far, far, "X"))
    v = t.step("ax.subst", [v, eR], "and so is the other: the squares on OM, MQ equal twice the rectangle OM, MQ with the square on MX",
               out=rect("M", far, far, "X"))
    v = t.step("ax.trans", [q3, v], "so twice the rectangle OK, KP equals twice the rectangle OM, MQ with the square on MX")
    v = t.step("ax.whole_part_parts", [v], "the whole is greater than its part: twice the rectangle OK, KP is greater than twice the rectangle OM, MQ",
               result=P.gt([rect("O", "K", "K", "P"), rect("O", "K", "K", "P")], [rect("O", "M", "M", "Q"), rect("O", "M", "M", "Q")]))
    big = t.step("ax.halves_unequal", [v], "the halves are unequal in the same order: the rectangle OK, KP is greater than the rectangle OM, MQ; "
                 "so the rectangle is greatest when Q is at P")
    # the tangent at P
    # U taken on the far side of AB, so that PU is seen to cross AB (at T) and, produced back, OS (at V)
    T0, P0 = _at(0, math.sqrt(2)), _at(45)
    U = t.tool("c.I11", [Pp, O, Pp], "U", "at P draw PU at right angles to OP, across AB", at=(P0[0] + 1.5 * (T0[0] - P0[0]), P0[1] + 1.5 * (T0[1] - P0[1])),
               free="any point of the straight line at right angles to OP at P: taken across AB")
    rU = pick(U, P.facts_of(U.value)[0])
    V = line_meet(t, Pp, U, O, S, "V")
    T = line_meet(t, Pp, U, O, B, "T")
    side = next(o[3] for o in reversed(t.objs) if "P" in o[1:3] and set(o[1:3]) & {"U", "T", "V"})
    line_at_right_angles_to_radius_at_its_end_touches(t, k, O, A, Pp, U, side, rU, "U", 0.5, to_radius=eOP, on_T=None,
                                reason="PU is at right angles to the radius OP at its end P: it touches the circle at P; it is the tangent at P")
    # PT equals PO
    r1 = t.step("fig.same_angle", [U, Pp, O, T], "T is on PU: the angle OPT is the angle OPU")
    r1 = t.step("ax.trans", [r1, rU], "so the angle OPT is a right angle")
    b1 = t.step("I.32.sum", [O, Pp, T], "the three angles of the triangle OPT together equal two right angles")
    b1 = t.step("ax.subst", [b1, r1], "the angle OPT is a right angle", out=ang("O", "P", "T"))
    b1 = t.step("ax.cancel", [b1], "take a right angle from each: the angles POT, OTP together are a right angle")
    pot = t.step("fig.same_angle", [B, O, Pp, T], "T is on OB produced: the angle POT is the angle POB")
    b1 = t.step("ax.subst", [b1, pot], "the angle POT is the angle POB", out=ang("P", "O", "T"))
    b1 = t.step("ax.trans", [b1, halfR], "so the angles POB, OTP together are twice the angle POB")
    b1 = t.step("ax.cancel", [b1], "take the angle POB from each: the angle OTP equals the angle POB")
    b1 = t.step("ax.trans", [b1, pot], "which is the angle POT")
    ePT = t.step("I.6", [b1], "the angles POT, PTO are equal, so PO equals PT")
    # PV equals PO
    r2 = t.step("I.13", [O, Pp, U, V], "OP stands on the straight line UV: the angles OPU, OPV together equal two right angles")
    r2 = t.step("ax.subst", [r2, rU], "the angle OPU is a right angle", out=ang("O", "P", "U"))
    r2 = t.step("ax.cancel", [r2], "take a right angle from each: the angle OPV is a right angle")
    b2 = t.step("I.32.sum", [O, Pp, V], "the three angles of the triangle OPV together equal two right angles")
    b2 = t.step("ax.subst", [b2, r2], "the angle OPV is a right angle", out=ang("O", "P", "V"))
    b2 = t.step("ax.cancel", [b2], "take a right angle from each: the angles POV, OVP together are a right angle")
    pov = t.step("fig.same_angle", [S, O, Pp, V], "V is on OS: the angle POV is the angle POS")
    pov = t.step("ax.trans", [pov, ePOB], "which equals the angle POB")
    b2 = t.step("ax.subst", [b2, pov], "the angle POV is the angle POB", out=ang("P", "O", "V"))
    b2 = t.step("ax.trans", [b2, halfR], "so the angles POB, OVP together are twice the angle POB")
    b2 = t.step("ax.cancel", [b2], "take the angle POB from each: the angle OVP equals the angle POB")
    b2 = t.step("ax.trans", [b2, pov], "which is the angle POV")
    ePV = t.step("I.6", [b2], "the angles POV, PVO are equal, so PO equals PV")
    t.step("ax.trans", [ePV, ePT], "PV and PT both equal PO: VP equals PT")
    t.goal = g["goal"]
    return t


def solve():
    g = _figure(27)
    return g, [(f"II.7 against the square on the radius, M on O{e}, Q {c} {p} and {e}" if c == "between"
                 else f"II.7 against the square on the radius, M on O{e}, Q beyond {p} from {e}", _trace(e, c))
               for e, p in (("B", "P"), ("A", "N")) for c in ("between", "beyond")]


def _half_right(t, k, O, A, X, S, rX, w, p, deg, avoid=()):
    """The right angle XOS bisected by Ow (I.9), produced to meet the circle at p: returns p, the step that the
    angles XOp, pOS are equal, and the step that twice the angle XOp is a right angle (rX: XOS is right)."""
    x = X.value["pt"]
    W = free_point(t, "c.I9", [X, O, S], w, f"bisect the angle {x}OS by O{w}", avoid=avoid)
    eW = pick(W, P.facts_of(W.value)[0])
    jOW = t.step("g.join", [O, W], f"join O{w}")
    ray = t.step("g.produce", [jOW, O, W], f"produce O{w} beyond {w}, to the circle")
    Pp = t.step("g.mark", [k, ray, O, A, W], f"mark {p} where O{w} produced meets the circle", result=pt(p, *_at(deg)))
    # the angle pOX is half the right angle XOS: XOp, pOS are equal and make up XOS
    pox = t.step("fig.same_angle", [W, O, X, Pp], f"{p} is on O{w}: the angle {x}O{p} is the angle {x}O{w}")
    pos = t.step("fig.same_angle", [W, O, S, Pp], f"{p} is on O{w}: the angle SO{p} is the angle SO{w}")
    e = t.step("ax.trans", [t.step("ax.trans", [pox, eW], f"so the angle {x}O{p} equals the angle {w}OS"), pos],
               f"which is the angle SO{p}: the angles {x}O{p}, {p}OS are equal")
    s = t.step("fig.ang_sum", [X, O, S, Pp], f"O{p} lies within the angle {x}OS: it is the angles {x}O{p}, {p}OS together")
    s = t.step("ax.trans", [rX, s], f"the angle {x}OS is a right angle: the angles {x}O{p}, {p}OS together are a right angle")
    half = t.step("ax.subst", [s, e], f"the angle {p}OS equals the angle {x}O{p}: twice the angle {x}O{p} is a right angle", out=ang(p, "O", "S"))
    return Pp, e, half
