KIND = "relation"


def solve():
    # the triangle ABC; BE bisects the exterior angle ABD (D on CB produced), CF the exterior angle ACH (H on
    # BC produced); AE, AF perpendicular on them; the straight line EF joining the feet
    import math
    A0, B0, C0 = (0.43, 0.74), (0.30, 0.32), (0.78, 0.30)

    def unit(p, q):
        d = math.dist(p, q)
        return ((q[0] - p[0]) / d, (q[1] - p[1]) / d)

    def foot(Vx, w):
        # the foot of the perpendicular from A on the straight line through Vx in the direction w
        k = (A0[0] - Vx[0]) * w[0] + (A0[1] - Vx[1]) * w[1]
        return (Vx[0] + k * w[0], Vx[1] + k * w[1])

    uBA, uBD = unit(B0, A0), unit(C0, B0)
    wB = unit((0, 0), (uBA[0] + uBD[0], uBA[1] + uBD[1]))
    uCA, uCH = unit(C0, A0), unit(B0, C0)
    wC = unit((0, 0), (uCA[0] + uCH[0], uCA[1] + uCH[1]))
    E0, F0 = foot(B0, wB), foot(C0, wC)
    a, c = math.dist(A0, B0), math.dist(A0, C0)
    D0 = (B0[0] + 1.35 * a * uBD[0], B0[1] + 1.35 * a * uBD[1])
    H0 = (C0[0] + 1.35 * c * uCH[0], C0[1] + 1.35 * c * uCH[1])
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0), "H": pt("H", *H0),
         "E": pt("E", *E0), "F": pt("F", *F0)}
    g.update(segs("AB", "AC", "DH", "BE", "CF", "AE", "AF", "EF"))
    g.update(l1=P.line_fact("D", "B", "C"), l2=P.line_fact("B", "C", "H"),
             h1=eq([ang("A", "B", "E")], [ang("E", "B", "D")]), h2=eq([ang("A", "C", "F")], [ang("F", "C", "H")]),
             h3=eq([ang("A", "E", "B")], ["R"]), h4=eq([ang("A", "F", "C")], ["R"]),
             goal=P.par("EF", "BC"))
    t, (A, B, C, D, H, E, F) = setup(g, *"ABCDHEF")
    R_ = t.points
    # AE produced meets the base produced at G, and E bisects AG
    G = line_meet(t, A, E, D, H, "G")
    a1 = t.step("fig.same_angle", [D, B, E, G], "G is on BD, so the angle EBD is the angle EBG")
    e1 = t.step("ax.trans", [t.g("h1"), a1], "so the angle ABE equals the angle EBG")
    rG = _right_transfer(t, R_, "E", "A", "B", "G", "B", t.g("h3"))
    r1 = t.step("ax.trans", [t.g("h3"), rG], "the angles AEB and GEB are right angles, so they are equal")
    c1 = t.step("ax.common", [B, E], "BE is common to the triangles ABE and GBE")
    k1 = t.step("I.26", [e1, r1, c1, A, B, E, G, B, E],
                "two angles of the triangle ABE equal two angles of GBE each to each, and the side BE between them is common: AE equals EG")
    eE = pick(k1, eq([seg("A", "E")], [seg("E", "G")]))
    # AF produced meets the base produced at L, and F bisects AL
    L = line_meet(t, A, F, D, H, "L")
    a2 = t.step("fig.same_angle", [H, C, F, L], "L is on CH, so the angle FCH is the angle FCL")
    e2 = t.step("ax.trans", [t.g("h2"), a2], "so the angle ACF equals the angle FCL")
    rL = _right_transfer(t, R_, "F", "A", "C", "L", "C", t.g("h4"))
    r2 = t.step("ax.trans", [t.g("h4"), rL], "the angles AFC and LFC are right angles, so they are equal")
    c2 = t.step("ax.common", [C, F], "CF is common to the triangles ACF and LCF")
    k2 = t.step("I.26", [e2, r2, c2, A, C, F, L, C, F],
                "two angles of the triangle ACF equal two angles of LCF each to each, and the side CF between them is common: AF equals FL")
    eF = pick(k2, eq([seg("A", "F")], [seg("F", "L")]))
    # E and F are the middle points of AG and AL
    p, _ = line_joining_middles_of_two_sides_parallel_and_half(t, A, G, L, E, F, eE, eF,
                      "E and F are the middle points of the sides AG and AL of the triangle AGL: EF is parallel to GL")
    p = t.step("fig.par_on_line", [p, G, L, B], "B is on the straight line GL: EF is parallel to GB")
    t.step("fig.par_on_line", [p, B, G, C], "C is on the straight line GB: EF is parallel to BC")
    return g, [("reflect_the_vertex_in_the_bisectors", t)]
