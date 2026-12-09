KIND = "construction"


def solve():
    # the given straight line AB, and the given area: the triangle CDE, less than the square on AB
    g = {"A": pt("A", 0.12, 0.42), "B": pt("B", 0.78, 0.46),
         "C": pt("C", 0.2, 0.75), "D": pt("D", 0.62, 0.82), "E": pt("E", 0.3, 1.15)}
    g.update(segs("AB", "CD", "DE", "EC"))
    g["h1"] = gt([P.sq("A", "B")], [tri("C", "D", "E")])
    g["goal"] = eq([P.sq("A", "P")], [P.sq("P", "B"), tri("C", "D", "E")])
    t, (A, B, C, D, E) = setup(g, *"ABCDE")
    # the breadth of the area applied to a straight line equal to AB, placed apart, in a right angle
    G = t.tool("c.I2", [C, A, B], "G", "at the point C place a straight line CG equal to AB")
    t.step("g.join", [C, G], "join CG")
    F = free_point(t, "c.I11", [C, G, C], "F", "at C draw CF at right angles to CG, so as to have a right angle to apply the area in")
    t.step("g.join", [C, F], "join CF")
    rF = pick(F, F.value["facts"][0])
    app = t.tool("c.I44", [C, G, F, C, G, C, D, E], "XY",
                 "to the straight line CG apply, in the right angle FCG, the parallelogram CGXY equal to the triangle CDE")
    X, Y = t.points["X"], t.points["Y"]
    for x, y in ((G, X), (X, Y), (Y, C)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    pg = pick(app, ["pg", P.fig_name("pg", "CGXY")])
    area = pick(app, eq([P.quad("C", "G", "X", "Y")], [tri("C", "D", "E")]))
    rX = t.step("ax.trans", [pick(app, eq([ang("C", "G", "X")], [ang("F", "C", "G")])), rF], "so the angle CGX is a right angle")
    eCG = pick(G, G.value["facts"][0])
    r1 = t.step("def.II.1", [pg, rX, eCG],
                "CGXY is right-angled at G: it is contained by CG, GX, and CG equals AB, so it is the rectangle AB, GX")
    # the breadth GX is less than AB, since the area is less than the square on AB
    w = t.step("ax.subst", [t.g("h1"), area], "the triangle CDE is the parallelogram CGXY: the square on AB is greater than CGXY",
               out=tri("C", "D", "E"))
    w = t.step("ax.subst", [w, r1], "which is the rectangle AB, GX: the square on AB is greater than the rectangle AB, GX",
               out=P.quad("C", "G", "X", "Y"))
    less = rectangle_less_than_square_on_one_side_has_other_side_less(
        t, w, "the rectangle AB, GX is less than the square on AB, so GX is less than AB")
    # AP exceeds PB by GX: cut off AK equal to GX from AB and bisect the rest KB
    K = t.tool("c.I3.on", [B, A, G, X, less], "K", "from AB, the greater, cut off AK equal to GX, the less")
    eAK = pick(K, K.value["facts"][0])
    Pm = t.tool("c.I10", [K, B], "P", "bisect KB at P: P falls within KB, and so within AB")
    half = pick(Pm, Pm.value["facts"][0])
    r2 = t.step("def.II.1", [pg, rX, eCG, eAK],
                "CGXY is contained by CG, GX, which equal AB, AK: it is the rectangle AB, AK")
    out = rectangle_on_line_produced_with_square_on_half(
        t, B, K, Pm, A, half, "BK is bisected at P and produced to A: the rectangle BA, AK with the square on PK equals the square on PA")
    s = t.step("ax.subst", [out, r2], "the rectangle AB, AK is the parallelogram CGXY", out=P.rect("A", "B", "A", "K"))
    s = t.step("ax.subst", [s, area], "which equals the triangle CDE", out=P.quad("C", "G", "X", "Y"))
    sPK = t.step("lem.sq_of_equal", [half], "PK equals PB, so the squares on them are equal")
    t.step("ax.subst", [s, sPK], "so the square on AP equals the square on PB with the triangle CDE: the difference of the squares "
           "on AP and PB is the given area", out=P.sq("P", "K"))
    return g, [("breadth_cut_off_and_rest_halved", t)]
