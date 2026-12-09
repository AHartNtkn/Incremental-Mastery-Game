KIND = "construction"


def solve():
    # three straight lines AB, CD, EF, any two together greater than the third
    g = place([("A", (0.0, 0.0)), ("B", (0.62, 0.0)),
               ("C", (-0.05, -0.25)), ("D", (0.43, -0.25)),
               ("E", (-0.05, -0.38)), ("F", (0.48, -0.38))], 8)
    g.update(segs("AB", "CD", "EF"))
    s = seg
    g.update(h1=gt([s("A", "B"), s("C", "D")], [s("E", "F")]), h2=gt([s("A", "B"), s("E", "F")], [s("C", "D")]),
             h3=gt([s("C", "D"), s("E", "F")], [s("A", "B")]))
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    K = t.tool("c.I22", [A, B, C, D, E, F, t.g("h1"), t.g("h2"), t.g("h3")], "K",
               "any two of the three given straight lines are together greater than the third: on AB construct the triangle ABK with AK equal to CD and BK equal to EF")
    jAK = t.step("g.join", [A, K], "join AK")
    jBK = t.step("g.join", [B, K], "join BK")
    k1, c1, ins = s0_circle_inscribed_in_triangle(t, A, B, K, {"AB": t.g("sAB"), "AK": jAK, "BK": jBK},
                                                   "inscribe a circle in the triangle ABK")
    k2, c2, about, _ = s0_circle_described_about_triangle(t, A, B, K, "describe a circle about the triangle ABK")
    goal = P.facts_of(K.value) + P.facts_of(ins.value) + P.facts_of(about.value)
    g["goal"] = goal
    t.step("g.state", [pick(K, P.facts_of(K.value)[0]), pick(K, P.facts_of(K.value)[1]), ins, about],
           "ABK is the triangle whose sides equal the three given straight lines, with the circle inscribed in it and the circle described about it")
    return g, [("I.22_IV.4_IV.5", t)]
