KIND = "relation"

# Two statements, each its own trace on its own given figure: the squares ABCD, EFGH on the equal straight lines
# AB, EF are equal; and conversely the equal squares KLMN, PQTU stand on equal straight lines KL, PQ (by
# supposing either side the greater: the greater side has the greater square).


def _square(names_, x0, y0, side, deg):
    th = math.radians(deg)
    u, w = (side * math.cos(th), side * math.sin(th)), (-side * math.sin(th), side * math.cos(th))
    at = [(x0, y0), (x0 + u[0], y0 + u[1]), (x0 + u[0] + w[0], y0 + u[1] + w[1]), (x0 + w[0], y0 + w[1])]
    return {n: pt(n, *a) for n, a in zip(names_, at)}


def _sq_sides(t, h, nm):
    """The parts of the square h named nm (corners in order) the argument reads: each side equal to the first,
    and the angles at the first and third corners right angles."""
    a, b, c, d = nm
    side = {}
    for x, y in ((b, c), (c, d), (d, a)):
        side[seg(x, y)] = t.step("def.square", [h], f"{nm} is a square, so its side {x}{y} equals its side {a}{b}",
                                 result=eq([seg(a, b)], [seg(x, y)]))
    right = {}
    for x, y, z in ((d, a, b), (b, c, d)):
        right[y] = t.step("def.square", [h], f"{nm} is a square, so its angle {x}{y}{z} is a right angle",
                          result=eq([ang(x, y, z)], ["R"]))
    return side, right


def _greater_square_absurd(sub, s_, args, big, small):
    """In the supposed figure: the side of the square `big` (corners in order) is greater than the side of the
    square `small`, so the square big is greater than the square small, against the squares given equal."""
    hb, hs, he = args
    K, L, M, N = big
    Pn, Q, T, U = small
    R = {n: sub.g(n) for n in big + small}
    # the parts of the two squares the argument uses
    eKN = sub.step("def.square", [hb], f"{big} is a square, so its side {K}{N} equals its side {K}{L}",
                   result=eq([seg(K, L)], [seg(K, N)]))
    eMN = sub.step("def.square", [hb], f"{big} is a square, so its side {M}{N} equals its side {K}{L}",
                   result=eq([seg(K, L)], [seg(M, N)]))
    eML = sub.step("def.square", [hb], f"{big} is a square, so its side {L}{M} equals its side {K}{N}",
                   result=eq([seg(K, N)], [seg(L, M)]))
    rK = sub.step("def.square", [hb], f"{big} is a square, so its angle {N}{K}{L} is a right angle", result=eq([ang(N, K, L)], ["R"]))
    rM = sub.step("def.square", [hb], f"{big} is a square, so its angle {L}{M}{N} is a right angle", result=eq([ang(L, M, N)], ["R"]))
    ePU = sub.step("def.square", [hs], f"{small} is a square, so its side {Pn}{U} equals its side {Pn}{Q}",
                   result=eq([seg(Pn, Q)], [seg(Pn, U)]))
    eTU = sub.step("def.square", [hs], f"{small} is a square, so its side {T}{U} equals its side {Pn}{Q}",
                   result=eq([seg(Pn, Q)], [seg(T, U)]))
    eQT = sub.step("def.square", [hs], f"{small} is a square, so its side {Q}{T} equals its side {Pn}{U}",
                   result=eq([seg(Pn, U)], [seg(Q, T)]))
    rP = sub.step("def.square", [hs], f"{small} is a square, so its angle {U}{Pn}{Q} is a right angle", result=eq([ang(U, Pn, Q)], ["R"]))
    rT = sub.step("def.square", [hs], f"{small} is a square, so its angle {Q}{T}{U} is a right angle", result=eq([ang(Q, T, U)], ["R"]))
    # cut off from the sides at K the sides of the less square
    X = sub.tool("c.I3.on", [R[L], R[K], R[Pn], R[Q], s_], "X", f"{K}{L} is greater than {Pn}{Q}: from {K}{L} cut off {K}X equal to {Pn}{Q}")
    g1 = sub.step("ax.trans_unequal", [s_, eKN], f"{K}{N} equals {K}{L}, so {K}{N} is greater than {Pn}{Q}")
    g2 = sub.step("ax.trans_unequal", [g1, ePU], f"and {Pn}{Q} equals {Pn}{U}, so {K}{N} is greater than {Pn}{U}")
    Y = sub.tool("c.I3.on", [R[N], R[K], R[Pn], R[U], g2], "Y", f"from {K}{N} cut off {K}Y equal to {Pn}{U}")
    sub.step("g.join", [X, Y], "join XY")
    sub.step("g.join", [R[L], R[N]], f"join the diagonal {L}{N}")
    sub.step("g.join", [R[Q], R[U]], f"join the diagonal {Q}{U}")
    a1 = sub.step("fig.same_angle", [R[L], R[K], R[N], X], f"X is on {K}{L}, so the angle X{K}{N} is the angle {L}{K}{N}")
    a2 = sub.step("fig.same_angle", [R[N], R[K], X, Y], f"Y is on {K}{N}, so the angle X{K}Y is the angle X{K}{N}")
    a3 = sub.step("ax.trans", [a2, a1], f"so the angle X{K}Y is the angle {L}{K}{N}")
    a4 = sub.step("ax.trans", [a3, rK], f"which is a right angle")
    a5 = sub.step("ax.trans", [a4, rP], f"so the angle X{K}Y equals the right angle {U}{Pn}{Q}")
    c1 = sub.step("I.4", [pick(X, P.facts_of(X.value)[0]), pick(Y, P.facts_of(Y.value)[0]), a5],
                  f"{K}X, {K}Y equal {Pn}{Q}, {Pn}{U} and contain equal angles: the triangles X{K}Y and {Q}{Pn}{U} are equal")
    w1 = sub.step("fig.area_split_tri", [R[N], R[K], R[L], X], f"X is on {K}{L}: the triangle {K}{L}{N} is the triangles {K}X{N} and X{L}{N}")
    w2 = sub.step("fig.area_split_tri", [X, R[K], R[N], Y], f"Y is on {K}{N}: the triangle {K}X{N} is the triangles {K}XY and XY{N}")
    p1 = sub.step("ax.whole_part_sum", [w1], f"so the triangle {K}{L}{N} is greater than its part {K}X{N}")
    p1 = pick(p1, gt([tri(K, L, N)], [tri(K, "X", N)]))
    p2 = sub.step("ax.whole_part_sum", [w2], f"and the triangle {K}X{N} is greater than its part {K}XY")
    p2 = pick(p2, gt([tri(K, "X", N)], [tri(K, "X", "Y")]))
    p3 = sub.step("ax.trans_unequal", [p1, p2], f"so the triangle {K}{L}{N} is greater than the triangle {K}XY")
    tK = sub.step("ax.trans_unequal", [p3, pick(c1, eq([tri(K, "X", "Y")], [tri(Pn, Q, U)]))],
                  f"which equals the triangle {Pn}{Q}{U}: the triangle {K}{L}{N} is greater than the triangle {Pn}{Q}{U}")
    # each diagonal halves its square
    d1 = sub.step("I.4", [eMN, eML, sub.step("ax.trans", [rK, rM], f"the angles {N}{K}{L} and {L}{M}{N} are right angles, so they are equal")],
                  f"{K}{L}, {K}{N} equal {M}{N}, {M}{L} and contain equal angles: the triangles {K}{L}{N} and {M}{N}{L} are equal")
    d2 = sub.step("I.4", [eTU, eQT, sub.step("ax.trans", [rP, rT], f"the angles {U}{Pn}{Q} and {Q}{T}{U} are right angles, so they are equal")],
                  f"{Pn}{Q}, {Pn}{U} equal {T}{U}, {T}{Q} and contain equal angles: the triangles {Pn}{Q}{U} and {T}{U}{Q} are equal")
    tM = sub.step("ax.trans_unequal", [tK, pick(d1, eq([tri(K, L, N)], [tri(L, M, N)]))],
                  f"the triangle {L}{M}{N} equals {K}{L}{N}, so it too is greater than the triangle {Pn}{Q}{U}")
    tM = sub.step("ax.trans_unequal", [tM, pick(d2, eq([tri(Pn, Q, U)], [tri(Q, T, U)]))],
                  f"and {Pn}{Q}{U} equals {T}{U}{Q}: the triangle {L}{M}{N} is greater than the triangle {Q}{T}{U}")
    s1 = sub.step("ax.add_unequal", [tK, tM], f"add the greaters: the triangles {K}{L}{N}, {L}{M}{N} together are greater than {Pn}{Q}{U}, {Q}{T}{U} together")
    q1 = sub.step("fig.area_split", [R[K], R[L], R[M], R[N], R[L], R[N]], f"the diagonal {L}{N} cuts the square {big} into the triangles {K}{L}{N} and {L}{M}{N}")
    q2 = sub.step("fig.area_split", [R[Pn], R[Q], R[T], R[U], R[Q], R[U]], f"the diagonal {Q}{U} cuts the square {small} into the triangles {Pn}{Q}{U} and {Q}{T}{U}")
    s2 = sub.step("ax.subst", [s1, q1], f"the two triangles make up the square {big}", out=tri(K, L, N))
    s3 = sub.step("ax.subst", [s2, q2], f"and the other two the square {small}: the square {big} is greater than the square {small}", out=tri(Pn, Q, U))
    sub.step("ax.absurd", [he, s3], f"but the squares {big} and {small} are equal: impossible")


def solve():
    g = {}
    g.update(_square("ABCD", 0.05, 0.08, 0.22, 8))
    g.update(_square("EFGH", 0.42, 0.05, 0.22, 31))
    g.update(segs("AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE"))
    g.update(h1=["sq", "ABCD"], h2=["sq", "EFGH"], h3=eq([seg("A", "B")], [seg("E", "F")]),
             goal=[eq([P.quad(*"ABCD")], [P.quad(*"EFGH")])])
    t, refs = setup(g, *"ABCDEFGH")
    R = dict(zip("ABCDEFGH", refs))
    # ---- the squares on equal straight lines are equal
    sA, rA = _sq_sides(t, t.g("h1"), "ABCD")
    sE, rE = _sq_sides(t, t.g("h2"), "EFGH")
    t.step("g.join", [R["B"], R["D"]], "join the diagonal BD")
    t.step("g.join", [R["F"], R["H"]], "join the diagonal FH")
    e1 = t.step("ax.trans", [sA[seg("D", "A")], t.g("h3")], "AD equals AB, which equals EF, so AD equals EF")
    e2 = t.step("ax.trans", [e1, sE[seg("H", "E")]], "and EF equals EH, so AD equals EH")
    a1 = t.step("ax.trans", [rA["A"], rE["E"]], "the angles DAB and HEF are right angles, so they are equal")
    c1 = t.step("I.4", [t.g("h3"), e2, a1], "AB, AD equal EF, EH and contain equal angles: the triangles ABD and EFH are equal")
    e3 = t.step("ax.trans", [sA[seg("B", "C")], t.g("h3")], "CB equals AB, which equals EF, so CB equals EF")
    e4 = t.step("ax.trans", [e3, sE[seg("F", "G")]], "and EF equals GF, so CB equals GF")
    e5 = t.step("ax.trans", [sA[seg("C", "D")], t.g("h3")], "CD equals AB, which equals EF, so CD equals EF")
    e6 = t.step("ax.trans", [e5, sE[seg("G", "H")]], "and EF equals GH, so CD equals GH")
    a2 = t.step("ax.trans", [rA["C"], rE["G"]], "the angles BCD and FGH are right angles, so they are equal")
    c2 = t.step("I.4", [e4, e6, a2], "CB, CD equal GF, GH and contain equal angles: the triangles CBD and GFH are equal")
    w1 = t.step("fig.area_split", [R["A"], R["B"], R["C"], R["D"], R["B"], R["D"]], "the diagonal BD cuts the square ABCD into the triangles ABD and BCD")
    w2 = t.step("fig.area_split", [R["E"], R["F"], R["G"], R["H"], R["F"], R["H"]], "the diagonal FH cuts the square EFGH into the triangles EFH and FGH")
    s1 = t.step("ax.add", [pick(c1, eq([tri("A", "B", "D")], [tri("E", "F", "H")])), pick(c2, eq([tri("B", "C", "D")], [tri("F", "G", "H")]))],
                "add the equal triangles: ABD, BCD together equal EFH, FGH together",
                result=eq([tri("A", "B", "D"), tri("B", "C", "D")], [tri("E", "F", "H"), tri("F", "G", "H")]))
    s2 = t.step("ax.subst", [s1, w1], "the triangles ABD, BCD make up the square ABCD", out=tri("A", "B", "D"))
    t.step("ax.subst", [s2, w2], "and EFH, FGH the square EFGH: the squares ABCD and EFGH on the equal lines AB, EF are equal",
           out=tri("E", "F", "H"))
    # ---- conversely: the equal squares KLMN, PQTU stand on equal straight lines (its own hypothesis and figure)
    g2 = {}
    g2.update(_square("KLMN", 0.07, 0.62, 0.2, -12))
    g2.update(_square("PQTU", 0.52, 0.55, 0.2, 22))
    g2.update(segs("KL", "LM", "MN", "NK", "PQ", "QT", "TU", "UP"))
    g2.update(h4=["sq", "KLMN"], h5=["sq", "PQTU"], h6=eq([P.quad(*"KLMN")], [P.quad(*"PQTU")]),
              goal=[eq([seg("K", "L")], [seg("P", "Q")])])
    t2 = Trace(g2)
    carried = [t2.g("h4"), t2.g("h5"), t2.g("h6")]

    def figure(big_side, small_side):
        f = {}
        f.update(_square("KLMN", 0.07, 0.62, big_side, -12))
        f.update(_square("PQTU", 0.52, 0.55, small_side, 22))
        f.update(segs("KL", "LM", "MN", "NK", "PQ", "QT", "TU", "UP"))
        return f

    n1 = t2.suppose(gt([seg("K", "L")], [seg("P", "Q")]), figure(0.24, 0.16), carried,
                    "suppose KL were greater than PQ",
                    lambda sub, s_, args: _greater_square_absurd(sub, s_, args, "KLMN", "PQTU"))
    n2 = t2.suppose(gt([seg("P", "Q")], [seg("K", "L")]), figure(0.16, 0.24), carried,
                    "suppose PQ were greater than KL",
                    lambda sub, s_, args: _greater_square_absurd(sub, s_, [args[1], args[0], args[2]], "PQTU", "KLMN"))
    t2.step("ax.trichotomy", [n1, n2], "KL is neither greater nor less than PQ, so it is equal to it: the equal squares stand on equal lines")
    t2.goal = g2["goal"]
    return g, [("equal_triangles", t), ("greater_square_on_greater_line", t2)]
