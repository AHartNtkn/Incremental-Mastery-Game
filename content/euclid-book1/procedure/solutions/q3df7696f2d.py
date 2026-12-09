KIND = "relation"


def solve():
    # a scalene triangle with AC greater than AB; D in AB and E in AC with BD equal to CE
    g = {"A": pt("A", 0.38, 0.82), "B": pt("B", 0.12, 0.22), "C": pt("C", 0.9, 0.18)}
    k = 0.3
    ab = (0.38 - 0.12, 0.82 - 0.22)
    lab = math.hypot(*ab)
    ac = (0.38 - 0.9, 0.82 - 0.18)
    lac = math.hypot(*ac)
    g["D"] = pt("D", 0.12 + k * ab[0] / lab, 0.22 + k * ab[1] / lab)
    g["E"] = pt("E", 0.9 + k * ac[0] / lac, 0.18 + k * ac[1] / lac)
    g.update(segs("AB", "AC", "BC", "CD", "BE"))
    g.update(l1=P.line_fact("A", "D", "B"), l2=P.line_fact("A", "E", "C"),
             h1=gt([seg("A", "C")], [seg("A", "B")]), h2=eq([seg("B", "D")], [seg("C", "E")]),
             goal=gt([seg("C", "D")], [seg("B", "E")]))
    t, (A, B, C, D, E) = setup(g, *"ABCDE")
    s1 = t.step("I.18", [t.g("h1")], "AC is greater than AB, so the angle ABC opposite AC is greater than the angle ACB opposite AB")
    s2 = t.step("fig.same_angle", [A, B, C, D], "D is on BA, so the angle DBC is the angle ABC")
    s3 = t.step("fig.same_angle", [A, C, B, E], "E is on CA, so the angle ECB is the angle ACB")
    s4 = t.step("ax.subst", [s1, s2], "put the angle DBC for the angle ABC: the angle DBC is greater than the angle ACB",
                result=gt([ang("D", "B", "C")], [ang("A", "C", "B")]))
    s5 = t.step("ax.subst", [s4, s3], "put the angle ECB for the angle ACB: the angle DBC is greater than the angle ECB",
                result=gt([ang("D", "B", "C")], [ang("E", "C", "B")]))
    s6 = t.step("ax.common", [B, C], "BC is common to the triangles DBC and ECB")
    t.step("I.24", [t.g("h2"), s6, s5],
           "DB, BC equal EC, CB, and the angle DBC they contain is greater than the angle ECB: so the base CD is greater than the base BE")
    return g, [("greater_angle", t)]
