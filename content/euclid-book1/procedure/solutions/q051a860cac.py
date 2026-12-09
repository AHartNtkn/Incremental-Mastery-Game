KIND = "relation"


def solve():
    import math
    A0, B0, C0 = (0.36, 0.86), (0.1, 0.15), (0.92, 0.22)
    ab, ac = math.dist(A0, B0), math.dist(A0, C0)
    k = ab / (ab + ac)   # the bisector cuts BC where BD : DC is AB : AC
    D0 = (B0[0] + k * (C0[0] - B0[0]), B0[1] + k * (C0[1] - B0[1]))
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0)}
    g.update(segs("AB", "AC", "BC", "AD"))
    g.update(l1=P.line_fact("B", "D", "C"),
             h1=eq([ang("B", "A", "D")], [ang("D", "A", "C")]),
             goal=[gt([seg("A", "B")], [seg("B", "D")]), gt([seg("A", "C")], [seg("C", "D")])])
    t, (A, B, C, D) = setup(g, *"ABCD")
    x1 = t.step("I.16", [A, C, D, B],
                "CD of the triangle ADC is produced to B: the exterior angle ADB is greater than the interior "
                "opposite angle CAD")
    y1 = t.step("ax.trans_unequal", [pick(x1, gt([ang("A", "D", "B")], [ang("C", "A", "D")])), t.g("h1")],
                "the angle CAD equals the angle BAD, so the angle ADB is greater than the angle BAD")
    t.step("I.19", [y1], "in the triangle ABD the greater angle ADB has the greater side AB opposite it: "
                         "AB is greater than BD")
    x2 = t.step("I.16", [A, B, D, C],
                "BD of the triangle ADB is produced to C: the exterior angle ADC is greater than the interior "
                "opposite angle BAD")
    y2 = t.step("ax.trans_unequal", [pick(x2, gt([ang("A", "D", "C")], [ang("B", "A", "D")])), t.g("h1")],
                "the angle BAD equals the angle DAC, so the angle ADC is greater than the angle DAC")
    t.step("I.19", [y2], "in the triangle ADC the greater angle ADC has the greater side AC opposite it: "
                         "AC is greater than CD")
    return g, [("exterior_angle", t)]
