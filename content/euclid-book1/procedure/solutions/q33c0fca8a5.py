KIND = "relation"


def solve():
    # the triangle ABC; E and F beyond BC, within the angle BAC, each making ABXC a four-sided figure; the
    # difference of AEB and BEC equal to the difference of AFB and BFC, stated as the equal sums the
    # differences give (the greater of one with the less of the other)
    A0, B0, C0 = (0.30, 0.82), (0.16, 0.36), (0.80, 0.42)
    E0 = (0.36, 0.25)
    lam = 0.42
    F0 = (E0[0] + lam * (C0[0] - A0[0]), E0[1] + lam * (C0[1] - A0[1]))
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "E": pt("E", *E0), "F": pt("F", *F0)}
    g.update(segs("AB", "BC", "CA", "AE", "BE", "CE", "AF", "BF", "CF"))
    g.update(h1=eq([tri("A", "E", "B"), tri("B", "F", "C")], [tri("A", "F", "B"), tri("B", "E", "C")]),
             goal=P.par("EF", "AC"))
    t, (A, B, C, E, F) = setup(g, *"ABCEF")
    e1 = t.step("fig.area_split", [A, B, E, C, A, E], "the diagonal AE divides the four-sided figure ABEC into the triangles ABE and AEC")
    e2 = t.step("fig.area_split", [A, B, E, C, B, C], "the diagonal BC divides the four-sided figure ABEC into the triangles ABC and BEC")
    e3 = t.step("ax.trans", [e1, e2], "so the triangles ABE, AEC together equal the triangles ABC, BEC together")
    f1 = t.step("fig.area_split", [A, B, F, C, A, F], "the diagonal AF divides the four-sided figure ABFC into the triangles ABF and AFC")
    f2 = t.step("fig.area_split", [A, B, F, C, B, C], "the diagonal BC divides the four-sided figure ABFC into the triangles ABC and BFC")
    f3 = t.step("ax.trans", [f1, f2], "so the triangles ABF, AFC together equal the triangles ABC, BFC together")
    s1 = t.step("ax.add", [e3, t.g("h1")], "add these equals to the hypothesis: ABE, AEC, AFB, BEC together equal ABC, BEC, AEB, BFC together",
                result=eq([tri("A", "B", "E"), tri("A", "E", "C"), tri("A", "F", "B"), tri("B", "E", "C")],
                          [tri("A", "B", "C"), tri("B", "E", "C"), tri("A", "E", "B"), tri("B", "F", "C")]))
    s3 = t.step("ax.cancel", [s1], "take the triangles ABE and BEC, which are on both sides, from both: AEC, AFB together equal ABC, BFC together")
    s4 = t.step("ax.trans", [s3, f3], "and ABF, AFC together equal the same: so AFB, AEC together equal ABF, AFC together")
    s5 = t.step("ax.cancel", [s4], "take the triangle ABF from both: the triangles AEC and AFC are equal")
    t.step("I.39", [s5, s5, A, C, A, C, E, F],
           "the equal triangles AEC and AFC stand on the same base AC on the same side of it, so they are between the same parallels: EF is parallel to AC")
    return g, [("equal_triangles_on_one_base", t)]
