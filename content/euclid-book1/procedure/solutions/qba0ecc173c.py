KIND = "position"


def solve():
    A0, B0, C0 = (0.3, 0.8), (0.15, 0.2), (0.62, 0.27)
    k = 0.55
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0),
         "P": pt("P", B0[0] + k * (A0[0] - B0[0]), B0[1] + k * (A0[1] - B0[1]))}
    g.update(segs("AB", "BC", "CA"))
    g.update(l1=P.line_fact("A", "P", "B"), goal=eq([tri("B", "P", "Q")], [tri("A", "B", "C")]))
    t, (A, B, C, Pp) = setup(g, *"ABCP")
    t.step("g.join", [Pp, C], "join PC, which cuts the triangle ABC into PBC and APC")
    Q, f, _ = parallel_meet(t, A, Pp, C, B, C, "Q", None,
                            line_reason="through A draw a straight line parallel to PC, so that a triangle on PC with its vertex on it equals APC")
    t.step("g.join", [Pp, Q], "join PQ")
    s1 = t.step("I.37", [f, Pp, C, A, Q], "the triangles PCA and PCQ are on the same base PC and between the same parallels PC, AQ: they are equal")
    s2 = t.step("fig.area_split_tri", [C, B, A, Pp], "P is on AB: the triangle ABC is the triangles CBP, CPA together")
    s3 = t.step("fig.area_split_tri", [Pp, B, Q, C], "C is on BQ: the triangle BPQ is the triangles PBC, PCQ together")
    s4 = t.step("ax.subst", [s3, s1], "put the triangle PCA for its equal PCQ: the triangle BPQ equals the triangles PBC, PCA together",
                result=eq([tri("B", "P", "Q")], [tri("P", "B", "C"), tri("P", "C", "A")]))
    t.step("ax.trans", [s4, s2], "so the triangle BPQ equals the triangle ABC")
    return g, [("equal_triangles_on_one_base", t)]
