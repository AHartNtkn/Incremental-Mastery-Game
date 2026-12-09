KIND = "relation"


def solve():
    # the equilateral triangle ABC; AD perpendicular from A on BC, BE from B on CA, meeting at O
    import math
    A0, B0 = (0.27, 0.18), (0.79, 0.31)
    u = (B0[0] - A0[0], B0[1] - A0[1])
    c, s = math.cos(math.radians(60)), math.sin(math.radians(60))
    C0 = (A0[0] + c * u[0] - s * u[1], A0[1] + s * u[0] + c * u[1])
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    D0, E0 = mid(B0, C0), mid(C0, A0)
    O0 = ((A0[0] + B0[0] + C0[0]) / 3, (A0[1] + B0[1] + C0[1]) / 3)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0), "E": pt("E", *E0),
         "O": pt("O", *O0)}
    g.update(segs("AB", "BC", "CA", "AD", "BE"))
    g.update(l1=P.line_fact("B", "D", "C"), l2=P.line_fact("C", "E", "A"),
             l3=P.line_fact("A", "O", "D"), l4=P.line_fact("B", "O", "E"),
             h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "A")]),
             h3=eq([seg("C", "A")], [seg("A", "B")]),
             h4=eq([ang("A", "D", "B")], ["R"]), h5=eq([ang("B", "E", "C")], ["R"]),
             goal=["circle_about", "OA", "ABC"])
    t, (A, B, C, D, E, O) = setup(g, *"ABCDEO")
    R_ = t.points
    # D bisects BC
    b1 = t.step("I.5", [t.g("h3")], "AB equals AC, so the angles ABC and ACB at the base are equal")
    a1 = t.step("fig.same_angle", [C, B, A, D], "D is on BC, so the angle ABC is the angle ABD")
    a2 = t.step("fig.same_angle", [B, C, A, D], "D is on CB, so the angle ACB is the angle ACD")
    e = t.step("ax.subst", [b1, a1], "so the angle ABD equals the angle ACB", out=ang("A", "B", "C"))
    e = t.step("ax.subst", [e, a2], "so the angle ABD equals the angle ACD", out=ang("A", "C", "B"))
    rDC = _right_transfer(t, R_, "D", "B", "A", "C", "A", t.g("h4"))
    r = t.step("ax.trans", [t.g("h4"), rDC], "the angles ADB and ADC are right angles, so they are equal")
    k = t.step("I.26", [e, r, t.g("h3"), A, B, D, A, C, D],
               "two angles of the triangle ABD equal two angles of ACD each to each, and the sides AB, AC opposite the right angles are equal: BD equals DC")
    eBD = pick(k, eq([seg("B", "D")], [seg("C", "D")]))
    # O is equally distant from B and C
    t.step("g.join", [O, C], "join OC")
    rODB = _right_transfer(t, R_, "D", "B", "A", "B", "O", t.g("h4"))
    rODC = _right_transfer(t, R_, "D", "C", "A", "C", "O", rDC)
    r2 = t.step("ax.trans", [rODB, rODC], "the angles ODB and ODC are right angles, so they are equal")
    c1 = t.step("ax.common", [O, D], "OD is common to the triangles ODB and ODC")
    k2 = t.step("I.4", [eBD, c1, r2], "BD, DO equal CD, DO and contain equal angles: so OB equals OC")
    eOB = pick(k2, eq([seg("O", "B")], [seg("O", "C")]))
    # E bisects CA
    b2 = t.step("I.5", [t.g("h1")], "BA equals BC, so the angles BAC and BCA at the base are equal")
    a3 = t.step("fig.same_angle", [A, C, B, E], "E is on CA, so the angle BCA is the angle BCE")
    a4 = t.step("fig.same_angle", [C, A, B, E], "E is on AC, so the angle BAC is the angle BAE")
    e2 = t.step("ax.subst", [b2, a3], "so the angle BCE equals the angle BAC", out=ang("B", "C", "A"))
    e2 = t.step("ax.subst", [e2, a4], "so the angle BCE equals the angle BAE", out=ang("B", "A", "C"))
    rEA = _right_transfer(t, R_, "E", "C", "B", "A", "B", t.g("h5"))
    r3 = t.step("ax.trans", [t.g("h5"), rEA], "the angles BEC and BEA are right angles, so they are equal")
    k3 = t.step("I.26", [e2, r3, t.g("h1"), B, C, E, B, A, E],
                "two angles of the triangle BCE equal two angles of BAE each to each, and the sides BC, BA opposite the right angles are equal: CE equals EA")
    eCE = pick(k3, eq([seg("C", "E")], [seg("A", "E")]))
    # O is equally distant from C and A
    rOEC = _right_transfer(t, R_, "E", "C", "B", "C", "O", t.g("h5"))
    rOEA = _right_transfer(t, R_, "E", "A", "B", "A", "O", rEA)
    r4 = t.step("ax.trans", [rOEC, rOEA], "the angles OEC and OEA are right angles, so they are equal")
    c2 = t.step("ax.common", [O, E], "OE is common to the triangles OEC and OEA")
    k4 = t.step("I.4", [eCE, c2, r4], "CE, EO equal AE, EO and contain equal angles: so OC equals OA")
    eOC = pick(k4, eq([seg("O", "C")], [seg("O", "A")]))
    eOA = t.step("ax.trans", [eOB, eOC], "OB equals OC and OC equals OA: so OB equals OA")
    kO = t.step("g.circle", [O, A], "with centre O and distance OA describe a circle")
    oB = t.step("def.circle", [kO, O, A, B, eOA], "OB equals OA, the radius: B is on the circle")
    oC = t.step("def.circle", [kO, O, A, C, eOC], "OC equals OA, the radius: C is on the circle")
    t.step("def.IV.6", [kO, A, B, C, oB, oC],
           "the circle about O through A passes through each angle A, B, C of the triangle: it is the circle described about ABC, and OA is its radius")
    return g, [("equally_distant_from_the_angles", t)]
