KIND = "construction"


def solve():
    # the given straight line AB, and the given area: the triangle CDE
    g = {"A": pt("A", 0.12, 0.42), "B": pt("B", 0.78, 0.46),
         "C": pt("C", 0.2, 0.75), "D": pt("D", 0.62, 0.82), "E": pt("E", 0.3, 1.15)}
    g.update(segs("AB", "CD", "DE", "EC"))
    g["goal"] = eq([P.sq("A", "P")], [P.sq("P", "B"), tri("C", "D", "E")])
    t, (A, B, C, D, E) = setup(g, *"ABCDE")
    # a straight line equal to AB, placed apart, to apply the area to in a right angle
    G = t.tool("c.I2", [C, A, B], "G", "at the point C place a straight line CG equal to AB")
    t.step("g.join", [C, G], "join CG")
    F = free_point(t, "c.I11", [C, G, C], "F", "at C draw CF at right angles to CG, so as to have a right angle to apply the area in")
    t.step("g.join", [C, F], "join CF")
    rF = pick(F, F.value["facts"][0])
    app = t.tool("c.I44", [C, G, F, C, G, C, D, E], "XY",
                 "to the straight line CG apply, in the right angle FCG, the parallelogram CGXY equal to the triangle CDE")
    X, Y = t.points["X"], t.points["Y"]
    for x, y in ((G, X), (X, Y), (Y, C)):
        if not t.drawn(x.value["pt"], y.value["pt"]):
            t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    pg = pick(app, ["pg", P.fig_name("pg", "CGXY")])
    area = pick(app, eq([P.quad("C", "G", "X", "Y")], [tri("C", "D", "E")]))
    rX = t.step("ax.trans", [pick(app, eq([ang("C", "G", "X")], [ang("F", "C", "G")])), rF], "so the angle CGX is a right angle")
    ray = t.produce(A, B, "produce AB beyond B")
    Q = t.tool("c.I3", [ray, A, B, G, X], "Q", "from AB produced cut off BQ equal to GX, the breadth of the applied area")
    Pm = t.tool("c.I10", [A, Q], "P", "bisect AQ at P; P falls within AB, since the area is less than the square on AB, so that GX is less than AB")
    eBQ = pick(Q, Q.value["facts"][0])
    eCG = pick(G, G.value["facts"][0])
    rect = t.step("def.II.1", [pg, rX, eCG, eBQ],
                  "CGXY is right-angled at G: it is contained by CG, GX, and CG equals AB, GX equals BQ, so it is the rectangle AB, BQ")
    half = pick(Pm, Pm.value["facts"][0])
    out = s5_half_and_unequal_parts(t, A, Q, Pm, B, half, "AQ is cut equally at P and unequally at B: the rectangle AB, BQ with the square on PB equals the square on PQ")
    s = t.step("ax.subst", [out, rect], "the rectangle AB, BQ is the parallelogram CGXY", out=P.rect("A", "B", "B", "Q"))
    s = t.step("ax.subst", [s, area], "which equals the triangle CDE", out=P.quad("C", "G", "X", "Y"))
    sAP = t.step("lem.sq_of_equal", [half], "AP equals PQ, so the squares on them are equal")
    t.step("ax.subst", [s, sAP], "so the square on AP equals the square on PB with the triangle CDE: the difference of the squares on AP and PB is the given area",
           out=P.sq("P", "Q"))
    return g, [("rectangle_applied_and_halved", t)]
