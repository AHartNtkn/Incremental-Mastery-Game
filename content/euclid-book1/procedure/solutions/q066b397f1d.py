KIND = "relation"


def solve():
    g = {"A": pt("A", 0.5, 0.8), "B": pt("B", 0.2, 0.2), "C": pt("C", 0.8, 0.2)}
    k = 0.35
    g["D"] = pt("D", 0.2 + k * 0.3, 0.2 + k * 0.6)
    g["E"] = pt("E", 0.8 - k * 0.3, 0.2 + k * 0.6)
    g.update(segs("AB", "AC", "BC", "CD", "BE"))
    g.update(l1=P.line_fact("A", "D", "B"), l2=P.line_fact("A", "E", "C"),
             h1=eq([seg("A", "B")], [seg("A", "C")]), h2=eq([seg("B", "D")], [seg("C", "E")]),
             goal=eq([seg("C", "D")], [seg("B", "E")]))
    t, (A, B, C, D, E) = setup(g, *"ABCDE")
    s1 = t.step("I.5", [t.g("h1")], "AB equals AC, so the angles ABC and ACB at the base are equal")
    s2 = t.step("fig.same_angle", [A, B, C, D], "D is on BA, so the angle DBC is the angle ABC")
    s3 = t.step("fig.same_angle", [A, C, B, E], "E is on CA, so the angle ECB is the angle ACB")
    s4 = t.step("ax.trans", [s2, s1], "so the angle DBC equals the angle ACB")
    s5 = t.step("ax.trans", [s4, s3], "and so equals the angle ECB")
    s6 = t.step("ax.common", [B, C], "BC is common to the triangles DBC and ECB")
    s7 = t.step("I.4", [t.g("h2"), s6, s5],
                "DB, BC equal EC, CB and contain equal angles: the triangles DBC and ECB are equal in every respect")
    return g, [("equal_triangles", t)]
