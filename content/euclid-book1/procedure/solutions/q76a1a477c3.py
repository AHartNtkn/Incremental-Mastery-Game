KIND = "relation"


def solve():
    # a quadrilateral ABCD with AB equal to AD and CB equal to CD (a convex one), and its diagonals AC, BD.
    # B and D are reflections of each other in AC; the figure is otherwise general (AC is not the longer
    # side's double, no right angle at A or C, the diagonals not equal)
    import math
    Ax, Ay, Cx, Cy = 0.18, 0.32, 0.86, 0.58
    ux, uy = Cx - Ax, Cy - Ay
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    f, h = 0.31, 0.27          # B's foot along AC from A, and its distance off AC
    B = (Ax + f * ux - h * uy, Ay + f * uy + h * ux)
    D = (Ax + f * ux + h * uy, Ay + f * uy - h * ux)
    g = {"A": pt("A", Ax, Ay), "B": pt("B", *B), "C": pt("C", Cx, Cy), "D": pt("D", *D)}
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD"))
    O = (Ax + f * ux, Ay + f * uy)
    g.update(h1=eq([seg("A", "B")], [seg("A", "D")]), h2=eq([seg("C", "B")], [seg("C", "D")]),
             goal=[eq([ang("B", "A", "C")], [ang("C", "A", "D")]),
                   eq([ang("B", "C", "A")], [ang("A", "C", "D")]),
                   eq([seg("B", "O")], [seg("O", "D")])])
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    s1 = t.step("ax.common", [A, C], "AC is common to the triangles ABC and ADC")
    s2 = t.step("I.8", [t.g("h1"), s1, t.g("h2")],
                "the triangles BAC and DAC have BA, AC equal to DA, AC and the base BC equal to DC: the angles BAC and DAC are equal")
    s3 = t.step("I.8", [t.g("h2"), s1, t.g("h1")],
                "the triangles BCA and DCA have BC, CA equal to DC, CA and the base BA equal to DA: the angles BCA and DCA are equal")
    Or = t.step("g.mark", [t.segs["AC"], t.segs["BD"], A, C, B, D], "mark O, where the diagonals AC and BD cut one another",
                result=pt("O", *O))
    s5 = t.step("fig.same_angle", [C, A, B, Or], "O is on AC, so the angle BAO is the angle BAC")
    s6 = t.step("fig.same_angle", [C, A, D, Or], "and the angle DAO is the angle DAC")
    s7 = t.step("ax.trans", [s5, s2], "so the angle BAO equals the angle DAC")
    s8 = t.step("ax.trans", [s7, s6], "and so equals the angle DAO")
    s9 = t.step("ax.common", [A, Or], "AO is common to the triangles BAO and DAO")
    t.step("I.4", [t.g("h1"), s9, s8],
           "BA, AO equal DA, AO and contain equal angles: the triangles BAO and DAO are equal in every respect, so BO equals OD")
    return g, [("equal_triangles", t)]
