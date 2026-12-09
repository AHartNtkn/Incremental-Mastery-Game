KIND = "construction"


def solve():
    # the circle with centre O drawn through K; the point P within it; the square on the straight line ST (the
    # given square, taken by its side). The square is taken within the limits the solution finds, so that the
    # chord it asks for exists.
    O0, r = (0.50, 0.52), 0.30
    pol = lambda d, rr=r, c=O0: (c[0] + rr * math.cos(math.radians(d)), c[1] + rr * math.sin(math.radians(d)))
    P0 = pol(20.0, 0.12)
    s = math.sqrt(0.17)
    S0 = (0.04, 0.07)
    T0 = (S0[0] + s * math.cos(math.radians(7)), S0[1] + s * math.sin(math.radians(7)))
    k = {"circle": ["O", "K"]}
    g = {"O": pt("O", *O0), "K": pt("K", *pol(130.0)), "P": pt("P", *P0), "S": pt("S", *S0), "T": pt("T", *T0)}
    g.update(segs("ST"))
    g.update(k=k, h1=["in", "P", "OK"],
             goal=[eq([P.rect("X", "Y", "X", "P")], [P.sq("S", "T")]),
                   gt([P.sq("S", "T")], [P.rect("A", "B", "A", "P")]),
                   gt([P.rect("A", "B", "B", "P")], [P.sq("S", "T")])])
    t, (O, K, Pp, S, T) = setup(g, *"OKPST")
    kk = t.g("k")
    m = t.coords
    u = P.sub(m["P"], m["O"])
    nu = math.hypot(*u)
    u = (u[0] / nu, u[1] / nu)
    A0 = (O0[0] + r * u[0], O0[1] + r * u[1])
    B0 = (O0[0] - r * u[0], O0[1] - r * u[1])
    # the diameter through P: A the end nearer P
    ray = t.produce(O, Pp, "produce OP beyond P")
    A = t.step("g.mark", [kk, ray, O, K, Pp], "mark A where OP produced meets the circle", result=pt("A", *A0))
    ray2 = t.produce(Pp, O, "produce PO beyond O")
    B = t.step("g.mark", [kk, ray2, O, K, Pp], "mark B where PO produced meets the circle: AB is the diameter through P",
               result=pt("B", *B0))
    rA = t.step("def.circle", [kk, O, K, A], "A is on the circle, so OA equals OK")
    rB = t.step("def.circle", [kk, O, K, B], "B is on the circle, so OB equals OK")
    eOA_OB = t.step("ax.trans", [rA, rB], "OA and OB both equal OK, so the diameter AB is bisected at O")
    # the rectangle AP, PB is the square on the half chord at right angles to AB at P
    PZ0 = math.sqrt(r * r - nu * nu)
    Z0 = (P0[0] + PZ0 * u[1], P0[1] - PZ0 * u[0])           # on the side c.I11 draws (left of A to B)
    N = free_point(t, "c.I11", [Pp, A, B], "N", "at P draw PN at right angles to AB", avoid=[Z0], past=[Z0])
    jPN = t.step("g.join", [Pp, N], "join PN")
    Z = t.step("g.mark", [kk, jPN, O, K, Pp, N], "mark Z where PN meets the circle", result=pt("Z", *Z0))
    t.step("g.join", [O, Z], "join OZ")
    rN = pick(N, P.facts_of(N.value)[0])
    a = t.step("fig.same_angle", [N, Pp, A, Z], "Z is on PN: the angle APZ is the angle APN")
    rAPZ = t.step("ax.trans", [a, rN], "so the angle APZ is a right angle")
    a = t.step("I.13", [Z, Pp, A, O], "ZP stands on the straight line AO: the angles ZPA and ZPO together equal two right angles")
    a = t.step("ax.subst", [a, rAPZ], "the angle ZPA is a right angle", out=ang("A", "P", "Z"))
    rOPZ = t.step("ax.cancel", [a], "take a right angle from both: the angle ZPO is a right angle")
    ii5AB = rectangle_unequal_parts_with_square_between(t, B, A, O, Pp, eOA_OB, "AB is bisected at O and cut unequally at P: the rectangle BP, PA with the "
                   "square on OP equals the square on OA (II.5)", away=Z)
    q = t.step("I.47", [rOPZ], "the triangle OPZ is right-angled at P: the square on OZ equals the squares on OP and PZ")
    rZ = t.step("def.circle", [kk, O, K, Z], "Z is on the circle, so OZ equals OK")
    eOZ_OA = t.step("ax.trans", [rZ, rA], "OZ and OA both equal OK")
    sq1 = t.step("lem.sq_of_equal", [eOZ_OA], "so the squares on OZ and OA are equal")
    w = t.step("ax.trans", [q, sq1], "so the square on OA equals the squares on OP and PZ")
    w = t.step("ax.trans", [w, ii5AB], "and so the squares on OP, PZ together equal the rectangle BP, PA with the square on OP")
    ePZ = t.step("ax.cancel", [w], "take the square on OP from both: the square on PZ equals the rectangle BP, PA")
    # the side of the square whose square with the rectangle BP, PA makes the given square: PW, with ZW equal to ST
    J = t.tool("c.I2", [Z, S, T], "J", "at Z place ZJ equal to ST")
    eZJ = pick(J, P.facts_of(J.value)[0])
    cZ = t.step("g.circle", [Z, J], "with centre Z and distance ZJ describe a circle")
    x = math.sqrt(s * s - PZ0 * PZ0)
    W0 = (P0[0] - x * u[0], P0[1] - x * u[1])
    W = t.step("g.mark", [cZ, t.segs["BP"] if "BP" in t.segs else ray2, Z, J, Pp, O], "mark W where the circle meets PB",
               result=pt("W", *W0))
    eZW = t.step("def.circle", [cZ, Z, J, W], "W is on the circle with centre Z through J, so ZW equals ZJ")
    eZW = t.step("ax.trans", [eZW, eZJ], "and ZJ equals ST: ZW equals ST")
    t.step("g.join", [Z, W], "join ZW")
    a = t.step("fig.same_angle", [O, Pp, Z, W], "W is on PO: the angle ZPW is the angle ZPO")
    rZPW = t.step("ax.trans", [a, rOPZ], "so the angle ZPW is a right angle")
    # the chord: PX equal to PW
    cP = t.step("g.circle", [Pp, W], "with centre P and distance PW describe a circle")
    # where the circle about P meets the given circle (the meeting on the side of Z)
    d_ = nu
    aa = (r * r - x * x - d_ * d_) / (2 * d_)          # along OP produced from P
    hX = math.sqrt(x * x - aa * aa)
    X0 = (P0[0] + aa * u[0] - hX * u[1], P0[1] + aa * u[1] + hX * u[0])
    X = t.step("g.mark", [cP, kk, Pp, W, O, K], "mark X where the two circles meet", result=pt("X", *X0))
    eX = t.step("def.circle", [cP, Pp, W, X], "X is on the circle with centre P through W, so PX equals PW")
    rayX = t.produce(X, Pp, "join XP and produce it beyond P")
    # the other end of the chord
    v = (P0[0] - X0[0], P0[1] - X0[1])
    nv = math.hypot(*v)
    v = (v[0] / nv, v[1] / nv)
    w0 = (P0[0] - O0[0], P0[1] - O0[1])
    bb = w0[0] * v[0] + w0[1] * v[1]
    tt = -bb + math.sqrt(bb * bb - (w0[0] ** 2 + w0[1] ** 2 - r * r))
    Y0 = (P0[0] + tt * v[0], P0[1] + tt * v[1])
    Y = t.step("g.mark", [kk, rayX, O, K, X, Pp], "mark Y where XP produced meets the circle: XY is the chord", result=pt("Y", *Y0))
    # the rectangle XP, PY equals the rectangle BP, PA (III.35, by II.5 and I.47)
    H = t.tool("c.I12", [O, X, Y], "H", "from O draw OH perpendicular to XY")
    rH = pick(H, P.facts_of(H.value)[0])
    rX = t.step("def.circle", [kk, O, K, X], "X is on the circle, so OX equals OK")
    rY = t.step("def.circle", [kk, O, K, Y], "Y is on the circle, so OY equals OK")
    hH = perpendicular_from_centre_bisects_chord(t, kk, O, K, X, Y, H, rH)
    m = t.coords
    R_ = {n: t.points[n] for n in t.points}
    R_.update({"O": O, "P": Pp, "K": K})
    if P.between(m["H"], m["P"], m["Y"]):
        far = Y
        e1 = rectangle_unequal_parts_with_square_between(t, X, Y, H, Pp, hH, "XY is bisected at H and cut unequally at P: the rectangle XP, PY with the "
                    "square on HP equals the square on HY (II.5)", away=O)
    else:
        far = X
        e1 = rectangle_unequal_parts_with_square_between(t, Y, X, H, Pp, hH, "XY is bisected at H and cut unequally at P: the rectangle YP, PX with the "
                    "square on HP equals the square on HX (II.5)", away=O)
    fn = far.value["pt"]
    y0, z0 = [q for q in P.letters(P.eq_sides_of(rH.value)[0][0] if P.eq_sides_of(rH.value)[0] != ["R"] else P.eq_sides_of(rH.value)[1][0]) if q != "H"]
    if y0 != "O":
        y0, z0 = z0, y0
    rHf = _right_transfer(t, R_, "H", "O", z0, "O", fn, rH)
    rHP = _right_transfer(t, R_, "H", "O", z0, "O", "P", rH)
    q1 = t.step("I.47", [rHf], f"the triangle OH{fn} is right-angled at H: the square on O{fn} equals the squares on OH and H{fn}")
    q1 = t.step("ax.subst", [q1, e1], f"put the rectangle XP, PY with the square on HP for the square on H{fn}", out=P.sq("H", fn))
    q2 = t.step("I.47", [rHP], "the triangle OHP is right-angled at H: the square on OP equals the squares on OH and HP")
    rect1 = P.rect("X", "P", "P", "Y")
    rect2 = P.rect("B", "P", "P", "A")
    q3 = t.step("ax.subst", [q1, q2], f"put the square on OP for the squares on OH and HP: the square on O{fn} equals the "
                "rectangle XP, PY with the square on OP", result=eq([P.sq("O", fn)], [rect1, P.sq("O", "P")]))
    e = t.step("ax.trans", [rX if fn == "X" else rY, rA], f"O{fn} and OA both equal OK")
    e = t.step("lem.sq_of_equal", [e], f"so the squares on O{fn} and OA are equal")
    q4 = t.step("ax.trans", [q3, e], "so the square on OA equals the rectangle XP, PY with the square on OP")
    q5 = t.step("ax.trans", [q4, ii5AB], "and the square on OA equals the rectangle BP, PA with the square on OP")
    eR = t.step("ax.cancel", [q5], "take the square on OP from both: the rectangle XP, PY equals the rectangle BP, PA")
    # the rectangle XY, XP is the given square
    m3 = rectangle_whole_and_part(t, Y, Pp, X, "XY is cut at P: the rectangle YX, XP equals the rectangle YP, PX with the square on PX (II.3)", away=O)
    mA = t.step("ax.subst", [m3, eR], "the rectangle XP, PY equals the rectangle BP, PA", out=rect1)
    w = t.step("ax.subst", [mA, ePZ], "and the rectangle BP, PA equals the square on PZ", out=rect2)
    e = t.step("lem.sq_of_equal", [eX], "PX equals PW, so the squares on them are equal")
    w = t.step("ax.subst", [w, e], "put the square on PW for the square on PX", out=P.sq("P", "X"))
    qZ = t.step("I.47", [rZPW], "the triangle ZPW is right-angled at P: the square on ZW equals the squares on ZP and PW")
    w = t.step("ax.subst", [w, qZ], "the squares on PZ, PW together are the square on ZW",
               result=eq([P.rect("X", "Y", "X", "P")], [P.sq("Z", "W")]))
    e = t.step("lem.sq_of_equal", [eZW], "ZW equals ST, so the squares on them are equal")
    main = t.step("ax.subst", [w, e], "so the rectangle XY, XP equals the square on ST: XY is the chord sought",
                  out=P.sq("Z", "W"))
    # the limits: PX lies between PA and PB, so the square lies between the rectangles BA, AP and AB, BP
    i = t.step("I.20", [O, Pp, X], "in the triangle OPX the sides OP, PX together are greater than OX")
    e = t.step("ax.trans", [rX, rA], "OX and OA both equal OK")
    i = t.step("ax.subst", [i, e], "OX equals OA", out=seg("O", "X"))
    s1 = t.step("fig.seg_sum", [O, Pp, A], "P is on OA: OA is OP and PA together")
    i = t.step("ax.subst", [i, s1], "so OP, PX together are greater than OP, PA together", out=seg("O", "A"))
    i = t.step("ax.cancel", [i], "take OP from both: PX is greater than PA")
    g1 = greater_line_has_greater_square(t, i, "PX is greater than PA, so the square on PX is greater than the square on PA")
    g2 = t.step("ax.add_unequal", [g1, eR], "add the equal rectangles BP, PA and XP, PY: the square on PX with the "
                "rectangle BP, PA is greater than the square on PA with the rectangle XP, PY")
    L1 = rectangle_whole_and_part(t, B, Pp, A, "BA is cut at P: the rectangle BA, AP equals the rectangle BP, PA with the square on PA (II.3)", away=X)
    g2 = t.step("ax.subst", [g2, eR], "put the rectangle BP, PA for its equal XP, PY",
                result=gt([P.sq("P", "X"), rect2], [P.sq("A", "P"), rect2]))
    g3 = t.step("ax.subst", [g2, mA], "the square on PX with the rectangle BP, PA is the rectangle YX, XP",
                result=gt([P.rect("X", "Y", "X", "P")], [P.sq("A", "P"), rect2]))
    g4 = t.step("ax.subst", [g3, L1], "and the square on PA with the rectangle BP, PA is the rectangle BA, AP",
                result=gt([P.rect("X", "Y", "X", "P")], [P.rect("A", "B", "A", "P")]))
    t.step("ax.subst", [g4, main], "the rectangle XY, XP is the given square: the square is greater than the rectangle "
           "BA, AP, the lower limit", out=P.rect("X", "Y", "X", "P"))
    i = t.step("I.20", [Pp, O, X], "in the triangle POX the sides PO, OX together are greater than PX")
    e = t.step("ax.trans", [rX, rB], "OX and OB both equal OK")
    i = t.step("ax.subst", [i, e], "OX equals OB", out=seg("O", "X"))
    s2 = t.step("fig.seg_sum", [Pp, O, B], "O is on PB: PB is PO and OB together")
    i = t.step("ax.subst", [i, s2], "so PB is greater than PX", result=gt([seg("B", "P")], [seg("P", "X")]))
    g1 = greater_line_has_greater_square(t, i, "PB is greater than PX, so the square on PB is greater than the square on PX", at="B")
    g2 = t.step("ax.add_unequal", [g1, eR], "add the equal rectangles BP, PA and XP, PY: the square on PB with the "
                "rectangle BP, PA is greater than the square on PX with the rectangle XP, PY")
    g2 = t.step("ax.subst", [g2, eR], "put the rectangle BP, PA for its equal XP, PY",
                result=gt([P.sq("B", "P"), rect2], [P.sq("P", "X"), rect2]))
    L2 = rectangle_whole_and_part(t, A, Pp, B, "AB is cut at P: the rectangle AB, BP equals the rectangle AP, PB with the square on PB (II.3)", away=X)
    g3 = t.step("ax.subst", [g2, L2], "the square on PB with the rectangle AP, PB is the rectangle AB, BP",
                result=gt([P.rect("A", "B", "B", "P")], [P.sq("P", "X"), rect2]))
    g4 = t.step("ax.subst", [g3, mA], "and the square on PX with the rectangle BP, PA is the rectangle YX, XP",
                result=gt([P.rect("A", "B", "B", "P")], [P.rect("X", "Y", "X", "P")]))
    t.step("ax.subst", [g4, main], "the rectangle XY, XP is the given square: the rectangle AB, BP, the upper limit, is "
           "greater than the square", out=P.rect("X", "Y", "X", "P"))
    return g, [("square_less_the_rectangle", t)]
