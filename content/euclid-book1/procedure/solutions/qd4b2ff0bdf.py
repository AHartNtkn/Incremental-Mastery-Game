KIND = "construction"


def _figure(cd, ef, ab):
    # three straight lines AB, CD, EF, any two together greater than the third
    g = place([("A", (0.0, 0.0)), ("B", (ab, 0.0)),
               ("C", (-0.05, -0.25)), ("D", (cd - 0.05, -0.25)),
               ("E", (-0.05, -0.38)), ("F", (ef - 0.05, -0.38))], 8)
    g.update(segs("AB", "CD", "EF"))
    s = seg
    g.update(h1=gt([s("A", "B"), s("C", "D")], [s("E", "F")]), h2=gt([s("A", "B"), s("E", "F")], [s("C", "D")]),
             h3=gt([s("C", "D"), s("E", "F")], [s("A", "B")]))
    return g


def _solve(g, right):
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    K = t.tool("c.I22", [A, B, C, D, E, F, t.g("h1"), t.g("h2"), t.g("h3")], "K",
               "any two of the three given straight lines are together greater than the third: on AB construct the triangle ABK with AK equal to CD and BK equal to EF")
    jAK = t.step("g.join", [A, K], "join AK")
    jBK = t.step("g.join", [B, K], "join BK")
    eK = P.facts_of(K.value)
    rK = None
    if right:
        # the square on AB is the squares on CD, EF: the triangle is right-angled at K, and the centre of the
        # circle about it is the middle point of AB
        s1 = t.step("lem.sq_of_equal", [pick(K, eK[0])], "AK equals CD, so the square on AK equals the square on CD")
        s2 = t.step("lem.sq_of_equal", [pick(K, eK[1])], "BK equals EF, so the square on BK equals the square on EF")
        h = t.step("ax.subst", [t.g("h4"), s1], "so the square on AB equals the squares on AK, EF", out="S:CD")
        h = t.step("ax.subst", [h, s2], "so the square on AB equals the squares on AK, BK", out="S:EF")
        rK = t.step("I.48", [h], "the square on AB equals the squares on AK, KB: the angle AKB is a right angle")
    k1, c1, ins = s0_circle_inscribed_in_triangle(t, A, B, K, {"AB": t.g("sAB"), "AK": jAK, "BK": jBK},
                                                   "inscribe a circle in the triangle ABK")
    k2, c2, about, _ = s0_circle_described_about_triangle(t, A, B, K, "describe a circle about the triangle ABK", right=rK)
    goal = eK + P.facts_of(ins.value) + P.facts_of(about.value)
    t.step("g.state", [pick(K, eK[0]), pick(K, eK[1]), ins, about],
           "ABK is the triangle whose sides equal the three given straight lines, with the circle inscribed in it and the circle described about it")
    return t, goal


def solve():
    # the square on AB not equal to the squares on CD, EF: the perpendiculars at the middle points of two sides
    # meet within the triangle or without it, and the steps are the same
    g = _figure(0.43 + 0.05, 0.48 + 0.05, 0.62)
    t, goal = _solve(g, False)
    g["goal"] = goal
    # the square on AB equal to the squares on CD, EF: the angle at K is right, the centre on AB
    g2 = _figure(0.3, 0.4, 0.5)
    g2["h4"] = eq(["S:AB"], ["S:CD", "S:EF"])
    t2, goal2 = _solve(g2, True)
    g2["goal"] = goal2
    t2.goal = goal2
    return g, [("I.22_IV.4_IV.5", t), ("I.22_IV.4_IV.5_right_angle", t2)]
