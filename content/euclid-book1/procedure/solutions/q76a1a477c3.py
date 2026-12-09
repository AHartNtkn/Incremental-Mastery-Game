KIND = "relation"


def solve():
    # a quadrilateral ABCD with AB equal to AD and CB equal to CD, and its diagonals AC, BD. B and D are
    # reflections of each other in AC. The quadrilateral is convex (the diagonals cut one another) or re-entrant
    # at C (C within the triangle ABD, and BD meets AC produced beyond C); re-entrant at A is that figure with
    # A and C exchanged. The steps differ (AC is produced to meet BD), so each is its own trace.
    g, t1 = figure(0.31, 0.62)
    g2, t2 = figure(0.45, 0.24)
    return g, [("equal_triangles", trace(g, t1, False)), ("re_entrant", trace(g2, t2, True))]


def figure(f, c):
    """B's foot along AC at f from A, C at c from A: c greater than f makes the quadrilateral convex."""
    import math
    Ax, Ay = 0.18, 0.32
    ux, uy = 0.68, 0.26
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    h = 0.27          # B's distance off AC
    B = (Ax + f * ux - h * uy, Ay + f * uy + h * ux)
    D = (Ax + f * ux + h * uy, Ay + f * uy - h * ux)
    C = (Ax + c * ux, Ay + c * uy)
    g = {"A": pt("A", Ax, Ay), "B": pt("B", *B), "C": pt("C", *C), "D": pt("D", *D)}
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD"))
    g.update(h1=eq([seg("A", "B")], [seg("A", "D")]), h2=eq([seg("C", "B")], [seg("C", "D")]),
             goal=[eq([ang("B", "A", "C")], [ang("C", "A", "D")]),
                   eq([ang("B", "C", "A")], [ang("A", "C", "D")]),
                   eq([seg("B", "O")], [seg("O", "D")])])
    return g, (Ax + f * ux, Ay + f * uy)


def trace(g, O, reentrant):
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    t.step("rec.meets", [A, C, B, D], "BD meets AC produced beyond C: the quadrilateral is re-entrant at C" if reentrant
           else "the diagonals AC and BD cut one another",
           decision=(P.meets_options("A", "C", "B", "D"), "where the straight line BD meets the straight line AC"))
    s1 = t.step("ax.common", [A, C], "AC is common to the triangles ABC and ADC")
    s2 = t.step("I.8", [t.g("h1"), s1, t.g("h2")],
                "the triangles BAC and DAC have BA, AC equal to DA, AC and the base BC equal to DC: the angles BAC and DAC are equal")
    s3 = t.step("I.8", [t.g("h2"), s1, t.g("h1")],
                "the triangles BCA and DCA have BC, CA equal to DC, CA and the base BA equal to DA: the angles BCA and DCA are equal")
    if reentrant:
        ray = t.produce(A, C, "produce AC beyond C, to meet BD")
        Or = t.step("g.mark", [ray, t.segs["BD"], A, C, B, D], "mark O, where AC produced meets BD", result=pt("O", *O))
        s5 = t.step("fig.same_angle", [C, A, B, Or], "O is on AC produced, so the angle BAO is the angle BAC")
        s6 = t.step("fig.same_angle", [C, A, D, Or], "and the angle DAO is the angle DAC")
    else:
        Or = t.step("g.mark", [t.segs["AC"], t.segs["BD"], A, C, B, D], "mark O, where the diagonals AC and BD cut one another",
                    result=pt("O", *O))
        s5 = t.step("fig.same_angle", [C, A, B, Or], "O is on AC, so the angle BAO is the angle BAC")
        s6 = t.step("fig.same_angle", [C, A, D, Or], "and the angle DAO is the angle DAC")
    s7 = t.step("ax.trans", [s5, s2], "so the angle BAO equals the angle DAC")
    s8 = t.step("ax.trans", [s7, s6], "and so equals the angle DAO")
    s9 = t.step("ax.common", [A, Or], "AO is common to the triangles BAO and DAO")
    t.step("I.4", [t.g("h1"), s9, s8],
           "BA, AO equal DA, AO and contain equal angles: the triangles BAO and DAO are equal in every respect, so BO equals OD")
    return t
