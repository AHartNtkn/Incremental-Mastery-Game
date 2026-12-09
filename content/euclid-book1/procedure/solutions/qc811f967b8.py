KIND = "relation"


def solve():
    sq = P.sq
    # AB equals BC (the angle at B is 50 degrees, so the angles at A and B are acute and the altitude from C
    # falls within AB); N is the foot of the perpendicular from C on AB
    B0 = (0.62, 0.18)
    A0 = (0.12, 0.2)
    r = math.dist(A0, B0)
    th = math.atan2(A0[1] - B0[1], A0[0] - B0[0]) - math.radians(50)
    C0 = (B0[0] + r * math.cos(th), B0[1] + r * math.sin(th))
    u = P.sub(B0, A0)
    k = P.dot(P.sub(C0, A0), u) / P.dot(u, u)
    N0 = (A0[0] + k * u[0], A0[1] + k * u[1])
    g = {k_: pt(k_, *v) for k_, v in zip("ABCN", (A0, B0, C0, N0))}
    g.update(segs("AB", "BC", "CA", "CN"))
    g.update(l1=P.line_fact("A", "N", "B"),
             h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([ang("C", "N", "A")], ["R"]),
             goal=eq([sq("B", "C"), sq("C", "A"), sq("A", "B")],
                     [sq("A", "N"), sq("B", "N"), sq("B", "N"), sq("C", "N"), sq("C", "N"), sq("C", "N")]))
    t, (A, B, C, N) = setup(g, *"ABCN")
    s1 = t.step("I.13", [C, N, A, B], "CN stands on the straight line AB: the angles CNA and CNB together equal two right angles")
    s2 = t.step("ax.subst", [s1, t.g("h2")], "the angle CNA is a right angle", out=ang("C", "N", "A"))
    s3 = t.step("ax.cancel", [s2], "take one right angle from both: the angle CNB is a right angle")
    s4 = t.step("I.47", [t.g("h2")], "the triangle CNA is right-angled at N: the square on CA equals the squares on AN and NC")
    s5 = t.step("I.47", [s3], "the triangle CNB is right-angled at N: the square on BC equals the squares on BN and NC")
    s6 = t.step("lem.sq_of_equal", [t.g("h1")], "AB equals BC, so the squares on them are equal")
    s7 = t.step("ax.trans", [s6, s5], "so the square on AB also equals the squares on BN and NC")
    s8 = t.step("ax.add", [s5, s4], "add: the squares on BC and CA together equal the squares on BN, NC, AN, NC together",
                result=eq([sq("B", "C"), sq("C", "A")], [sq("B", "N"), sq("C", "N"), sq("A", "N"), sq("C", "N")]))
    t.step("ax.add", [s8, s7],
           "add the square on AB and its equal: the squares on BC, CA, AB together equal the square on AN, twice the square on BN and three times the square on CN",
           result=eq([sq("B", "C"), sq("C", "A"), sq("A", "B")],
                     [sq("A", "N"), sq("B", "N"), sq("B", "N"), sq("C", "N"), sq("C", "N"), sq("C", "N")]))
    return g, [("pythagoras_twice", t)]
