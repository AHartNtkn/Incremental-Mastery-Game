KIND = "construction"


def solve():
    # the limiting points A, B of the system; the given straight line CD (the radius)
    g = place([("A", (0.36, 0.55)), ("B", (0.56, 0.55)), ("C", (0.12, 0.12)), ("D", (0.31, 0.16))], 4.0)
    g.update(segs("CD"))
    g["goal"] = [eq([seg("X", "P")], [seg("C", "D")]), ["coaxal", "XP", "AB"],
                 eq([seg("Y", "Q")], [seg("C", "D")]), ["coaxal", "YQ", "AB"]]
    t, (A, B, C, D) = setup(g, *"ABCD")
    m = t.coords
    t.step("g.join", [A, B], "join AB")
    M = t.tool("c.I10", [A, B], "M", "bisect AB at M")
    eAM = pick(M, eq([seg("A", "M")], [seg("M", "B")]))
    # a right-angled triangle on the radius CD and the half AM of AB
    K = free_point(t, "c.I11", [C, D, C], "K", "at C draw CK at right angles to CD")
    jK = t.step("g.join", [C, K], "join CK")
    N0 = t.tool("c.I2", [C, A, M], "E", "at C place CE equal to AM")
    k0 = t.step("g.circle", [C, N0], "with centre C and distance CE describe a circle")
    u = P.sub(m["K"], m["C"])
    N = t.step("g.mark", [k0, jK, C, N0, C, K], "mark N where the circle meets CK",
               result=pt("N", *P.add_at(m["C"], u, P.dist(m["C"], m["E"]))))
    eN = t.step("def.circle", [k0, C, N0, N], "CN is drawn from the centre to the circle, so it equals CE")
    eN = t.step("ax.trans", [eN, pick(N0, eq([seg("C", "E")], [seg("A", "M")]))], "CN and AM both equal CE, so CN equals AM")
    t.step("g.join", [D, N], "join DN")
    # the centres: on AB produced either way, as far from M as DN
    O0 = t.tool("c.I2", [M, D, N], "F", "at M place MF equal to DN")
    k = t.step("g.circle", [M, O0], "with centre M and distance MF describe a circle")
    rB = t.produce(A, B, "produce AB beyond B")
    rA = t.step("g.produce", [t.segs["AB"], B, A], "produce BA beyond A")
    mn = P.dist(m["M"], m["F"])
    w = P.sub(m["B"], m["A"])
    X = t.step("g.mark", [k, rB, M, O0, A, B], "mark X where the circle cuts AB produced beyond B", result=pt("X", *P.add_at(m["M"], w, mn)))
    Y = t.step("g.mark", [k, rA, M, O0, B, A], "mark Y where the circle cuts BA produced beyond A", result=pt("Y", *P.add_at(m["M"], (-w[0], -w[1]), mn)))
    Pp = t.tool("c.I2", [X, C, D], "P", "at X place XP equal to CD")
    kX = t.step("g.circle", [X, Pp], "with centre X and distance XP describe a circle")
    Q = t.tool("c.I2", [Y, C, D], "Q", "at Y place YQ equal to CD")
    kY = t.step("g.circle", [Y, Q], "with centre Y and distance YQ describe a circle")
    # the square on DN is the squares on the radius and on AM
    q = t.step("I.47", [_right_at_C(t, K, N)],
               "DCN is right-angled at C: the square on DN equals the squares on DC, CN")
    s = t.step("lem.sq_of_equal", [eN], "CN equals AM, so the squares on them are equal")
    q = t.step("ax.subst", [q, s], "put the square on AM for the square on CN", out=P.sq("C", "N"))
    sMB = t.step("lem.sq_of_equal", [eAM], "AM equals MB, so the squares on them are equal")
    # MX, MY are equal, so XB equals YA and XA equals YB
    eX = t.step("def.circle", [k, M, O0, X], "MX is drawn from the centre to the circle, so it equals MF")
    eY = t.step("def.circle", [k, M, O0, Y], "MY is drawn from the centre to the circle, so it equals MF")
    eXY = t.step("ax.trans", [eX, eY], "MX and MY both equal MF, so they are equal")
    a1 = t.step("fig.seg_sum", [M, B, X], "B is on MX: MX is MB and BX together")
    a2 = t.step("fig.seg_sum", [M, A, Y], "A is on MY: MY is MA and AY together")
    s = t.step("ax.trans", [a1, eXY], "so MB, BX together equal MY")
    s = t.step("ax.trans", [s, a2], "so MB, BX together equal MA, AY together")
    eXB = t.step("ax.subtract", [s, eAM], "take the equals MB, MA away: XB equals YA", result=eq([seg("B", "X")], [seg("A", "Y")]))
    b1 = t.step("fig.seg_sum", [A, M, X], "M is on AX: AX is AM and MX together")
    b2 = t.step("fig.seg_sum", [B, M, Y], "M is on BY: BY is BM and MY together")
    s = t.step("ax.add", [eAM, eXY], "add the equals MX, MY to the equals AM, MB: AM, MX together equal MB, MY together",
               result=eq([seg("A", "M"), seg("M", "X")], [seg("B", "M"), seg("M", "Y")]))
    s = t.step("ax.trans", [b1, s], "so AX equals MB, MY together")
    eXA = t.step("ax.trans", [s, b2], "so AX equals BY")
    # the rectangle AX, XB (and YB, YA, contained by straight lines equal to them)
    w, wY = rectangle_on_line_produced_with_square_on_half(t, A, B, M, X, eAM,
                             "AB is bisected at M and produced to X: the rectangle AX, XB with the square on MB equals the square on MX",
                             also=(eXA, eXB))
    e1 = t.step("ax.trans", [eX, pick(O0, eq([seg("M", "F")], [seg("D", "N")]))], "MX and DN both equal MF, so MX equals DN")
    e1 = t.step("lem.sq_of_equal", [e1], "so the squares on MX, DN are equal")
    for O, Z, w_, kk, first in ((X, Pp, w, kX, (A, B)), (Y, Q, wY, kY, (B, A))):
        o, z_ = O.value["pt"], Z.value["pt"]
        w_ = t.step("ax.trans", [w_, e1], f"so the rectangle {o}A, {o}B with the square on MB equals the square on DN")
        w_ = t.step("ax.trans", [w_, q], f"so the rectangle {o}A, {o}B with the square on MB equals the squares on DC, AM")
        w_ = t.step("ax.subst", [w_, sMB], "put the square on AM for the square on MB", out=P.sq("M", "B"))
        w_ = t.step("ax.cancel", [w_], f"take the square on AM from both: the rectangle {o}A, {o}B equals the square on CD")
        s = t.step("lem.sq_of_equal", [pick(Z, eq([seg(o, z_)], [seg("C", "D")]))], f"{o}{z_} equals CD, so the squares on them are equal")
        w_ = t.step("ax.trans", [w_, s], f"so the rectangle contained by {o}A, {o}B equals the square on the radius {o}{z_}")
        t.step("def.coaxal", [kk, O, Z, first[0], first[1], w_],
               f"A and B lie on one ray from the centre {o}, and the rectangle contained by {o}A, {o}B is the square on the radius {o}{z_}: the circle is of the system whose limiting points are A, B")
    return g, [("hypotenuse", t)]


def _right_at_C(t, K, N):
    """The angle DCN is the angle DCK, a right angle."""
    s = t.step("fig.same_angle", [K, t.points["C"], t.points["D"], N], "N is on CK, so the angle DCN is the angle DCK")
    return t.step("ax.trans", [pick(K, P.facts_of(K.value)[0]), s], "so the angle DCN is a right angle")
