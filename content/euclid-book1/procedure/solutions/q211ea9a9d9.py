KIND = "construction"


def solve():
    # three given straight lines AB, CD, EF, any two greater than the third, unequal and laid apart
    g = place([("A", (0.0, 0.0)), ("B", (0.5, 0.0)),
               ("C", (-0.05, -0.2)), ("D", (0.37, -0.2)),
               ("E", (-0.05, -0.32)), ("F", (0.31, -0.32))], 7.0)
    g.update(segs("AB", "CD", "EF"))
    s = seg
    g.update(h1=gt([s("A", "B"), s("C", "D")], [s("E", "F")]), h2=gt([s("A", "B"), s("E", "F")], [s("C", "D")]),
             h3=gt([s("C", "D"), s("E", "F")], [s("A", "B")]))
    t, (A, B, C, D, Ee, Fp) = setup(g, "A", "B", "C", "D", "E", "F")
    k = s9_letters(t, 1)[0]
    K = t.tool("c.I22", [A, B, C, D, Ee, Fp, t.g("h1"), t.g("h2"), t.g("h3")], k,
               f"any two of the three given straight lines are together greater than the third: on AB construct the triangle AB{k} with A{k} equal to CD and B{k} equal to EF")
    t.step("g.join", [A, K], f"join A{k}")
    t.step("g.join", [B, K], f"join B{k}: AB{k} is the triangle whose sides equal AB, CD, EF")
    feet = []
    for P_, U, V in ((K, A, B), (A, B, K), (B, K, A)):
        p, u, v = (x.value["pt"] for x in (P_, U, V))
        f = s9_letters(t, 1)[0]
        Ft = t.tool("c.I12", [P_, U, V], f, f"from the corner {p} draw {p}{f} perpendicular to the opposite side {u}{v}")
        t.step("g.join", [P_, Ft], f"join {p}{f}, the perpendicular from {p}")
        feet.append(P.facts_of(Ft.value)[0])
    g["goal"] = [eq([s("A", k)], [s("C", "D")]), eq([s("B", k)], [s("E", "F")])] + feet
    return g, [("I.22_I.12", t)]
