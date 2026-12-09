KIND = "construction"


def solve():
    # the two rectilineal figures ABCD and EFGH, apart
    g = {"A": pt("A", 0.08, 0.34), "B": pt("B", 0.36, 0.22), "C": pt("C", 0.44, 0.50), "D": pt("D", 0.16, 0.62),
         "E": pt("E", 0.70, 0.56), "F": pt("F", 0.90, 0.64), "G": pt("G", 0.88, 0.86), "H": pt("H", 0.66, 0.80)}
    g.update(segs("AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE"))
    g["goal"] = [["pg", P.fig_name("pg", "ABZW")], eq([P.quad(*"ABZW")], [P.quad(*"ABCD"), P.quad(*"EFGH")])]
    t, (A, B, C, D, E, F, G, H) = setup(g, *"ABCDEFGH")
    # one figure equal to the two: a triangle equal to each on DE, on opposite sides of it
    t.step("g.join", [D, E], "join DE, a straight line on which to set the two figures side by side")
    M = t.tool("c.I10", [D, E], "M", "bisect DE at M")
    eDM = pick(M, eq([seg("D", "M")], [seg("M", "E")]))
    X, w1 = triangle_on_base_equal_to_figure(t, D, E, M, eDM, [A, D, C], [A, B, C, D], "XY",
                                "on DE, on the side of it away from the figure EFGH, describe the triangle DEX equal to the figure ABCD")
    K, w2 = triangle_on_base_equal_to_figure(t, D, E, M, eDM, [C, D, A], [E, F, G, H], "KL",
                                "on DE, on the other side of it, describe the triangle DEK equal to the figure EFGH")
    s1 = t.step("fig.area_split", [D, X, E, K, D, E], "DE divides the four-sided figure DXEK into the triangles DEX and DEK")
    s2 = t.step("ax.subst", [s1, w1], "the triangle DEX equals the figure ABCD", out=tri("D", "E", "X"))
    s3 = t.step("ax.subst", [s2, w2], "and the triangle DEK equals the figure EFGH: so the figure DXEK equals ABCD and EFGH together",
                out=tri("D", "E", "K"))
    # a parallelogram equal to that one figure
    r = t.tool("c.I45", [A, B, B, A, D, D, X, E, K], "ZW",
               "to the straight line AB apply, in the angle DAB, the parallelogram ABZW equal to the figure DXEK")
    Z, W = t.points["Z"], t.points["W"]
    for x, y in ((B, Z), (Z, W), (W, A)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    e2 = t.step("ax.trans", [pick(r, eq([P.quad(*"ABZW")], [P.quad(*"DXEK")])), s3],
                "ABZW equals the figure DXEK, which equals ABCD and EFGH together: so ABZW equals ABCD and EFGH together")
    t.step("g.state", [pick(r, ["pg", P.fig_name("pg", "ABZW")]), e2], "so ABZW is a parallelogram, and it is equal to the figures ABCD and EFGH together")
    return g, [("one_figure_then_I45", t)]
