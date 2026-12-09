KIND = "relation"


def _fig():
    th = math.radians(22)
    A0 = (0.52, 0.47)
    u, w = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    b, c = 0.27, 0.2
    at = lambda x, y: (A0[0] + x * u[0] + y * w[0], A0[1] + x * u[1] + y * w[1])
    B0, C0 = at(b, 0), at(0, c)
    # the square on BC away from A: D next to B, E next to C
    n = (c, b)
    nl = math.hypot(*n)
    bc = math.hypot(b, c)
    n = (n[0] / nl * bc, n[1] / nl * bc)
    D0, E0 = at(b + n[0], n[1]), at(n[0], c + n[1])
    # L on DE with AL parallel to BD: A moved along BD's direction to DE
    # (in the frame, DE is the line through (b + n0, n1) with direction (-b, c))
    # solve s*n = (b + n0, n1) + k*(-b, c)
    det = n[0] * c - (-b) * n[1]
    s = ((b + n[0]) * c - (-b) * n[1]) / det
    L0 = at(s * n[0], s * n[1])
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0), "E": pt("E", *E0),
         "F": pt("F", *at(b, -b)), "G": pt("G", *at(0, -b)), "K": pt("K", *at(-c, c)), "H": pt("H", *at(-c, 0)),
         "L": pt("L", *L0)}
    g.update(segs("AB", "AC", "BC", "BD", "DE", "CE", "BF", "FG", "AG", "CK", "HK", "AH", "AL"))
    g.update(h1=eq([ang("B", "A", "C")], ["R"]),
             h2=P.norm(["sq", "BDEC"]), h3=P.norm(["sq", "ABFG"]), h4=P.norm(["sq", "ACKH"]),
             h5=P.par("AL", "BD"), l1=P.norm(["line", "DLE"]),
             # the figure of I.47: GA, AC and HA, AB are each one straight line (I.47 shows it by I.14)
             l2=P.norm(["line", "GAC"]), l3=P.norm(["line", "HAB"]))
    return g


def solve():
    g = _fig()
    goal = P.norm(["line", "LAM"])
    t, (A, B, C, D, E, F, G, H, K, L) = setup(g, *"ABCDEFGHKL")
    sq = lambda k, a: t.step("def.square", [t.g(k)], f"{P.facts_of(t.g(k).value)[0][1]} is a square, so the angle {a[2:]} is a right angle", result=eq([a], ["R"]))
    gab = sq("h3", ang("G", "A", "B"))
    agf = sq("h3", ang("A", "G", "F"))
    cah = sq("h4", ang("C", "A", "H"))
    ahk = sq("h4", ang("A", "H", "K"))
    s = t.step("ax.add", [gab, agf], "the angles BAG, AGF are each a right angle: together they are two right angles",
               result=eq([ang("B", "A", "G"), ang("A", "G", "F")], ["R", "R"]))
    p1 = t.step("I.28.int", [s, A, B, G, F, A, G], "AG falls on AB and GF making the interior angles on one side two right angles: AB is parallel to GF")
    s = t.step("ax.add", [cah, ahk], "the angles CAH, AHK are each a right angle: together they are two right angles",
               result=eq([ang("C", "A", "H"), ang("A", "H", "K")], ["R", "R"]))
    p2 = t.step("I.28.int", [s, A, C, H, K, A, H], "AH falls on AC and HK making the interior angles on one side two right angles: AC is parallel to HK")
    M = line_meet(t, F, G, K, H, "M")
    s = t.step("fig.par_on_line", [p1, G, F, M], "M is on FG produced, so GM is parallel to AB")
    q1 = t.step("fig.par_on_line", [s, A, B, H], "H is on the straight line AB, so AH is parallel to GM")
    s = t.step("fig.par_on_line", [p2, H, K, M], "M is on KH produced, so HM is parallel to AC")
    q2 = t.step("fig.par_on_line", [s, A, C, G], "G is on the straight line AC, so AG is parallel to HM")
    pg = t.step("def.parallelogram_from", [A, G, M, H, q2, q1], "AGMH has its opposite sides parallel: it is a parallelogram")
    hm = pick(t.step("I.34", [pg], "the opposite sides of the parallelogram AGMH are equal: HM equals AG"), eq([seg("A", "G")], [seg("M", "H")]))
    ag = t.step("def.square", [t.g("h3")], "ABFG is a square, so AG equals AB", result=eq([seg("A", "B")], [seg("A", "G")]))
    hm = t.step("ax.trans", [hm, ag], "so HM equals AB")
    ah = t.step("def.square", [t.g("h4")], "ACKH is a square, so AH equals AC", result=eq([seg("A", "C")], [seg("A", "H")]))
    s = t.step("I.13", [A, H, K, M], "AH stands on the straight line KM: the angles AHK, AHM together are two right angles")
    ahm = t.step("ax.subtract", [s, ahk], "take away the right angle AHK: the angle AHM is a right angle", result=eq([ang("A", "H", "M")], ["R"]))
    s = t.step("ax.trans", [ahm, t.g("h1")], "the angles AHM and BAC are both right angles, so they are equal")
    tri4 = t.step("I.4", [hm, ah, s], "MH, HA equal BA, AC and contain equal angles: the triangles MHA and BAC are equal in every respect")
    ham = pick(tri4, eq([ang("H", "A", "M")], [ang("A", "C", "B")]))
    s1 = t.step("I.29.int", [t.g("h5"), A, L, B, D, A, B], "AB falls on the parallels AL, BD: the interior angles LAB, ABD on one side together are two right angles")
    s2 = t.step("fig.ang_sum", [A, B, D, C], "BC is within the angle ABD: the angle ABD is the angles ABC, CBD together")
    s3 = t.step("ax.subst", [s1, s2], "so the angles LAB, ABC, CBD together are two right angles", out=ang("A", "B", "D"))
    cbd = t.step("def.square", [t.g("h2")], "BDEC is a square, so the angle CBD is a right angle", result=eq([ang("C", "B", "D")], ["R"]))
    s4 = t.step("ax.subst", [s3, cbd], "the angle CBD is a right angle", out=ang("C", "B", "D"))
    s5 = t.step("ax.cancel", [s4], "take away the right angle: the angles LAB, ABC together are one right angle")
    s6 = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together are two right angles")
    s7 = t.step("ax.subst", [s6, t.g("h1")], "the angle BAC is a right angle", out=ang("B", "A", "C"))
    s8 = t.step("ax.cancel", [s7], "take away the right angle: the angles ABC, ACB together are one right angle")
    s9 = t.step("ax.trans", [s5, s8], "so the angles LAB, ABC together equal the angles ABC, ACB together")
    s10 = t.step("ax.cancel", [s9], "take away the common angle ABC: the angle LAB equals the angle ACB")
    s11 = t.step("ax.trans", [s10, ham], "the angle HAM equals the angle ACB, so the angle LAB equals the angle HAM")
    s12 = t.step("I.13", [M, A, H, B], "MA stands on the straight line HB: the angles MAH, MAB together are two right angles")
    s13 = t.step("ax.subst", [s12, s11], "the angle MAH equals the angle LAB: the angles MAB, BAL together are two right angles", out=ang("H", "A", "M"))
    t.step("I.14", [s13, B, A, M, L], "with BA, at A, AM and AL on opposite sides make the adjacent angles two right angles: MA, AL are one straight line, so FG, HK and AL meet in the point M")
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, [("rectangle", t)]
