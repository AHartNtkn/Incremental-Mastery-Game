KIND = "relation"


def solve():
    # the parallelogram ABCD, oblique, with unequal sides; O within it, taken where the angles OBA and ODA are
    # equal (found along the vertical through x = 0.33), apart from both diameters
    import math
    A0, B0, D0 = (0.085, 0.17), (0.68, 0.17), (0.2975, 0.6375)
    C0 = (B0[0] + D0[0] - A0[0], B0[1] + D0[1] - A0[1])

    def angle(p, v, q):
        a = math.atan2(p[1] - v[1], p[0] - v[0]) - math.atan2(q[1] - v[1], q[0] - v[0])
        a = abs(a) % (2 * math.pi)
        return min(a, 2 * math.pi - a)

    x = 0.33
    f = lambda y: angle((x, y), B0, A0) - angle((x, y), D0, A0)
    lo, hi = 0.35, 0.42
    assert (f(lo) > 0) != (f(hi) > 0)
    for _ in range(100):
        mid = (lo + hi) / 2
        if (f(lo) > 0) == (f(mid) > 0):
            lo = mid
        else:
            hi = mid
    O0 = (x, (lo + hi) / 2)
    g = {k: pt(k, *v) for k, v in (("A", A0), ("B", B0), ("C", C0), ("D", D0), ("O", O0))}
    g.update(segs("AB", "BC", "CD", "DA", "OA", "OB", "OC", "OD"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=eq([ang("O", "B", "A")], [ang("O", "D", "A")]),
             goal=eq([ang("O", "A", "D")], [ang("O", "C", "D")]))
    t, (A, B, C, D, O) = setup(g, *"ABCDO")
    # ---- carry the triangle BOC along BA: the point P with ABOP a parallelogram. Names are taken as each
    # point is made, since a cited proposition's proof may name points of its own
    P0 = (O0[0] + A0[0] - B0[0], O0[1] + A0[1] - B0[1])
    (M,) = fresh_names(t, 1, avoid="R")
    Mr = free_point(t, "c.I31.line", [A, B, O], M, f"through A draw a straight line A{M} parallel to BO", avoid=[P0])
    if not t.drawn("A", M):
        t.step("g.join", [A, Mr], f"draw the parallel A{M}")
    (N,) = fresh_names(t, 1, avoid="R")
    Nr = free_point(t, "c.I31.line", [O, B, A], N, f"through O draw a straight line O{N} parallel to BA", avoid=[P0])
    if not t.drawn("O", N):
        t.step("g.join", [O, Nr], f"draw the parallel O{N}")
    (Pn,) = fresh_names(t, 1, avoid="R")
    Pp = line_meet(t, O, Nr, A, Mr, Pn)
    pAM = pick(Mr, P.par("A" + M, "BO"))
    pOP = pick(Nr, P.par("O" + N, "BA"))
    pg1 = t.step("def.parallelogram_from", [A, B, O, Pp, pOP, pAM, Mr, Nr],
                 f"AB is parallel to O{Pn} and BO to {Pn}A: the opposite sides of ABO{Pn} are parallel, so it is a parallelogram")
    k1 = t.step("I.34", [pg1], f"the opposite sides and angles of the parallelogram ABO{Pn} are equal")
    e = t.step("ax.trans", [pick(k1, eq([ang("A", "B", "O")], [ang("O", Pn, "A")])), t.g("h2")],
               f"the angle O{Pn}A equals the angle ABO, which is given equal to the angle ODA: so the angles A{Pn}O and ADO are equal")
    # ---- OCDP is a parallelogram too
    k0 = t.step("I.34", [t.g("h1")], "the opposite sides of the parallelogram ABCD are equal")
    eOP = t.step("ax.trans", [pick(k1, eq([seg("A", "B")], [seg("O", Pn)])), pick(k0, eq([seg("A", "B")], [seg("C", "D")]))],
                 f"O{Pn} and CD both equal AB, so they are equal")
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides of the parallelogram ABCD are parallel",
                 result=P.par("AB", "CD"))
    pOC = t.step("I.30", i30(t, pOP, pAB), f"O{Pn} and CD are both parallel to AB, so they are parallel to one another")
    t.step("g.join", [Pp, D], f"join {Pn}D")
    k33 = t.step("I.33", [eOP, pOC, O, Pp, C, D, Nr],
                 f"O{Pn} and CD are equal and parallel, and OC, {Pn}D join their ends towards the same parts: OC and {Pn}D are equal and parallel")
    pg2 = t.step("def.parallelogram_from", [O, C, D, Pp, pick(k33, P.par("OC", Pn + "D")), pOC, Nr],
                 f"OC is parallel to D{Pn} and CD to {Pn}O: the opposite sides of OCD{Pn} are parallel, so it is a parallelogram")
    k2 = t.step("I.34", [pg2], f"the opposite angles of the parallelogram OCD{Pn} are equal")
    eC = pick(k2, eq([ang("O", "C", "D")], [ang("D", Pn, "O")]))
    # ---- A, O, D, P on one circle
    kc, F, about, ons = s0_circle_described_about_triangle(t, A, O, D, "describe the circle through A, O and D")
    m = t.coords
    mid = ((m["A"][0] + m["O"][0]) / 2, (m["A"][1] + m["O"][1]) / 2)
    dP = P.sub(m[Pn], mid)
    oP = s0_concyclic_by_equal_angles(t, kc, F, A, O, D, Pp, e, ons["O"], ons["D"],
                                      (mid[0] + 0.55 * dP[0], mid[1] + 0.55 * dP[1]),
                                      (mid[0] + 2.2 * dP[0], mid[1] + 2.2 * dP[1]),
                                      f"{Pn} and D see AO under equal angles on the same side of it: {Pn} is on the circle through A, O, D")
    ons = dict(ons, **{Pn: oP})
    s = s0_angles_in_same_segment(t, kc, F, A, O, D, A, Pp, ons,
                                  reason=f"A and {Pn} are in the same segment on OD: the angles OAD and O{Pn}D are equal")
    t.step("ax.trans", [s, eC], f"the angles OAD and OCD both equal the angle O{Pn}D, so they are equal")
    return g, [("carry_the_triangle_along_a_side", t)]
