KIND = "relation"


def solve():
    # The item states two hypotheses, so two traces, each on its own figure: (1) a quadrilateral ABCD whose
    # diagonal AC bisects BD at M (the diagonals then cut one another, so ABCD is convex), with P, Q, R, S the
    # middle points of DA, AB, BC, CD and PR, QS cutting at O: AC passes through O. (2) AB equal to AD and CB
    # equal to CD (AC then bisects BD, so the figure is again convex): PQRS is a rectangle.
    g1 = figure(False)
    g2 = figure(True)
    return g1, [("midlines", through_o(g1)), ("rectangle", rectangle(g2))]


def figure(kite):
    """A and C on an oblique line, M on AC nearer A than C (so M is not the middle of AC), B and D at equal
    distances from M on a straight line through M: oblique to AC in the first figure, at right angles to it
    in the kite, where B and D are reflections of each other in AC."""
    import math
    A0, C0 = (0.14, 0.3), (0.9, 0.62)
    u = (C0[0] - A0[0], C0[1] - A0[1])
    L = math.hypot(*u)
    e = (u[0] / L, u[1] / L)
    th = math.radians(90 if kite else 63)
    n = (e[0] * math.cos(th) - e[1] * math.sin(th), e[0] * math.sin(th) + e[1] * math.cos(th))
    f, h = 0.36 * L, 0.33 * L
    M0 = (A0[0] + f * e[0], A0[1] + f * e[1])
    B0 = (M0[0] + h * n[0], M0[1] + h * n[1])
    D0 = (M0[0] - h * n[0], M0[1] - h * n[1])
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    P0, Q0, R0, S0 = mid(D0, A0), mid(A0, B0), mid(B0, C0), mid(C0, D0)
    pts = (("A", A0), ("B", B0), ("C", C0), ("D", D0), ("P", P0), ("Q", Q0), ("R", R0), ("S", S0))
    g = {k: pt(k, *v) for k, v in pts + ((() if kite else (("M", M0),)))}
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD") if kite else segs("AB", "BC", "CD", "DA", "AC", "BD", "PR", "QS"))
    g.update(l3=P.line_fact("D", "P", "A"), l4=P.line_fact("A", "Q", "B"), l5=P.line_fact("B", "R", "C"),
             l6=P.line_fact("C", "S", "D"),
             h2=eq([seg("D", "P")], [seg("P", "A")]), h3=eq([seg("A", "Q")], [seg("Q", "B")]),
             h4=eq([seg("B", "R")], [seg("R", "C")]), h5=eq([seg("C", "S")], [seg("S", "D")]))
    if kite:
        g.update(h6=eq([seg("A", "B")], [seg("A", "D")]), h7=eq([seg("C", "B")], [seg("C", "D")]),
                 goal=[["pg", P.fig_name("pg", "PQRS")],
                       eq([ang("P", "Q", "R")], ["R"]), eq([ang("R", "S", "P")], ["R"]),
                       eq([ang("S", "P", "Q")], ["R"]), eq([ang("Q", "R", "S")], ["R"])])
        g["_M"] = M0
    else:
        g.update(l1=P.line_fact("A", "M", "C"), l2=P.line_fact("B", "M", "D"), h1=eq([seg("B", "M")], [seg("M", "D")]),
                 goal=[P.norm(["line", "AOC"])])
        g["_O"] = mid(P0, R0)
    return g


def parallelogram(t, A, B, C, D, Pp, Q, R, S):
    """PQRS is a parallelogram: its sides join the middle points of the sides of ABCD. Returns the
    parallelogram's step and the parallels QP | BD, QR | AC."""
    h = t.g
    pQP, _ = line_joining_middles_of_two_sides_parallel_and_half(t, A, B, D, Q, Pp, h("h3"), h("h2"),
                        "Q and P are the middle points of AB and AD: QP is parallel to BD")
    pRS, _ = line_joining_middles_of_two_sides_parallel_and_half(t, C, B, D, R, S, h("h4"), h("h5"),
                        "R and S are the middle points of CB and CD: RS is parallel to BD")
    pQR, _ = line_joining_middles_of_two_sides_parallel_and_half(t, B, A, C, Q, R, h("h3"), h("h4"),
                        "Q and R are the middle points of BA and BC: QR is parallel to AC")
    pPS, _ = line_joining_middles_of_two_sides_parallel_and_half(t, D, A, C, Pp, S, h("h2"), h("h5"),
                        "P and S are the middle points of DA and DC: PS is parallel to AC")
    a1 = t.step("I.30", i30(t, pQP, pRS), "QP and RS are both parallel to BD, so QP is parallel to RS")
    a2 = t.step("I.30", i30(t, pQR, pPS), "QR and PS are both parallel to AC, so QR is parallel to PS")
    pg = t.step("def.parallelogram_from", [Pp, Q, R, S, a1, a2],
                "its opposite sides are parallel: PQRS is a parallelogram")
    return pg, pQP, pQR, a2


def through_o(g):
    O0 = g.pop("_O")
    t, (A, B, C, D, M, Pp, Q, R, S) = setup(g, *"ABCDMPQRS")
    h = t.g
    O = t.step("g.mark", [t.segs["PR"], t.segs["QS"], Pp, R, Q, S], "mark O, where PR and QS cut one another", result=pt("O", *O0))
    pg = parallelogram(t, A, B, C, D, Pp, Q, R, S)[0]
    _, eQO = parallelogram_diagonals_bisect_one_another(t, pg, Pp, Q, R, S, O,
                                    "PR and QS are the diagonals of the parallelogram PQRS and cut at O: they bisect one another, so QO equals OS")
    # ---- AC passes through O
    N = t.tool("c.I10", [A, C], "N", "bisect AC at N")
    eAN = pick(N, eq([seg("A", "N")], [seg("N", "C")]))
    pQM, dQM = line_joining_middles_of_two_sides_parallel_and_half(t, B, A, D, Q, M, h("h3"), h("h1"),
                          "Q and M are the middle points of BA and BD: QM is parallel to AD and half of it")
    pNS, dNS = line_joining_middles_of_two_sides_parallel_and_half(t, C, A, D, N, S, eAN, h("h5"),
                          "N and S are the middle points of CA and CD: NS is parallel to AD and half of it")
    b1 = t.step("I.30", i30(t, pQM, pNS), "QM and NS are both parallel to AD, so QM is parallel to NS")
    b2 = t.step("ax.trans", [dQM, dNS], "AD is twice QM and twice NS, so twice QM equals twice NS")
    b3 = t.step("ax.halves", [b2], "halves of equals are equal: QM equals NS")
    b4 = t.step("I.29.alt", [b1, M, Q, S, N, Q, S],
                "QS falls on the parallels QM, NS: the alternate angles MQS and QSN are equal")
    b5 = t.step("fig.same_angle", [S, Q, M, O], "O is on QS, so the angle MQS is the angle MQO")
    b6 = t.step("fig.same_angle", [Q, S, N, O], "O is on SQ, so the angle QSN is the angle OSN")
    b7 = t.step("ax.trans", [b5, b4], "so the angle MQO equals the angle QSN")
    b8 = t.step("ax.trans", [b7, b6], "and so equals the angle OSN")
    b9 = t.step("I.4", [eQO, b3, b8],
                "OQ, QM equal OS, SN and contain equal angles: the triangles OQM and OSN are equal in every respect, "
                "so the angles QOM and SON are equal")
    c1 = t.step("I.13", [M, O, Q, S], "MO stands on the straight line QS: the angles MOQ and MOS together equal two right angles")
    c2 = t.step("ax.subst", [c1, pick(b9, eq([ang("M", "O", "Q")], [ang("N", "O", "S")]))],
                "put the equal angle SON for MOQ: the angles SON and MOS together equal two right angles", out=ang("M", "O", "Q"))
    c3 = t.step("I.14", [c2, S, O, M, N],
                "at the point O of OS the straight lines OM and ON, on opposite sides of it, make the adjacent angles "
                "together equal to two right angles: MO and ON are in one straight line")
    t.step("post.1.one_line", [c3, M, N, A, C, O],
           "M and N are on AC, and two straight lines cannot enclose a space: the straight line MON is AC, so AC passes through O")
    return t


def rectangle(g):
    M0 = g.pop("_M")
    t, (A, B, C, D, Pp, Q, R, S) = setup(g, *"ABCDPQRS")
    t.goal = g["goal"]
    h = t.g
    pg, pQP, pQR, a2 = parallelogram(t, A, B, C, D, Pp, Q, R, S)
    M = t.step("g.mark", [t.segs["AC"], t.segs["BD"], A, C, B, D], "mark M, where the diagonals AC and BD cut one another",
               result=pt("M", *M0))
    d1 = t.step("ax.common", [A, C], "AC is common to the triangles BAC and DAC")
    d2 = t.step("I.8", [h("h6"), d1, h("h7")],
                "BA, AC equal DA, AC and the base BC equals the base DC: the angles BAC and DAC are equal")
    d3 = t.step("fig.same_angle", [C, A, B, M], "M is on AC, so the angle BAM is the angle BAC")
    d4 = t.step("fig.same_angle", [C, A, D, M], "and the angle DAM is the angle DAC")
    d5 = t.step("ax.trans", [d3, d2], "so the angle BAM equals the angle DAC")
    d6 = t.step("ax.trans", [d5, d4], "and so equals the angle DAM")
    d7 = t.step("ax.common", [A, M], "AM is common to the triangles BAM and DAM")
    d8 = t.step("I.4", [h("h6"), d7, d6],
                "BA, AM equal DA, AM and contain equal angles: the triangles BAM and DAM are equal in every respect, "
                "so the angles AMB and AMD are equal")
    d9 = t.step("def.right", [pick(d8, eq([ang("A", "M", "B")], [ang("A", "M", "D")])), B, M, D, A],
                "AM stands on BD making the adjacent angles AMB and AMD equal: each is a right angle")
    t.step("g.join", [Pp, Q], "join QP")
    X = t.step("g.mark", [t.segs["PQ"], t.segs["AC"], Pp, Q, A, C], "mark X, where QP cuts AC",
               result=pt("X", *line_x(t, "P", "Q", "A", "C")))
    e1 = t.step("I.29.alt", [pQP, Q, Pp, B, D, X, M],
                "AC falls on the parallels QP, BD: the alternate angles QXM and XMD are equal")
    e2 = t.step("fig.same_angle", [A, M, D, X], "X is on MA, so the angle XMD is the angle AMD")
    e3 = t.step("ax.trans", [e1, e2], "so the angle QXM equals the angle AMD")
    e4 = t.step("ax.trans", [e3, pick(d9, eq([ang("A", "M", "D")], ["R"]))], "and so is a right angle")
    e5 = t.step("I.29.int", [pQR, Q, R, A, C, Q, X],
                "QX falls on the parallels QR, AC: the interior angles RQX and QXC on one side together equal two right angles")
    e6 = t.step("fig.same_angle", [C, X, Q, M], "M is on XC, so the angle QXC is the angle QXM")
    e7 = t.step("ax.subst", [e5, e6], "put the angle QXM for QXC", out=ang("Q", "X", "C"))
    e8 = t.step("ax.subst", [e7, e4], "the angle QXM is a right angle", out=ang("Q", "X", "M"))
    e9 = t.step("ax.cancel", [e8], "take one right angle from both: the angle RQX is a right angle")
    e10 = t.step("fig.same_angle", [X, Q, R, Pp], "P is on QX, so the angle RQP is the angle RQX")
    q1 = t.step("ax.trans", [e10, e9], "so the angle PQR is a right angle")
    k = t.step("I.34", [pg], "the opposite angles of the parallelogram PQRS are equal")
    q2 = t.step("ax.trans", [pick(k, eq([ang("P", "Q", "R")], [ang("R", "S", "P")])), q1],
                "the angle RSP equals the angle PQR, so it is a right angle")
    f1 = t.step("I.29.int", [a2, Q, R, Pp, S, Q, Pp],
                "PQ falls on the parallels QR, PS: the interior angles RQP and QPS together equal two right angles")
    f2 = t.step("ax.subst", [f1, q1], "the angle RQP is a right angle", out=ang("P", "Q", "R"))
    q3 = t.step("ax.cancel", [f2], "take one right angle from both: the angle SPQ is a right angle")
    t.step("ax.trans", [pick(k, eq([ang("S", "P", "Q")], [ang("Q", "R", "S")])), q3],
           "the angle QRS equals the angle SPQ, so it is a right angle: the parallelogram PQRS has all its angles right, "
           "and is a rectangle")
    return t


def line_x(t, a, b, c, d):
    m = t.coords
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = m[a], m[b], m[c], m[d]
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    u = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return x1 + u * (x2 - x1), y1 + u * (y2 - y1)
