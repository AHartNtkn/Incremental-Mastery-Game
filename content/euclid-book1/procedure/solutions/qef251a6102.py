KIND = "relation"


def _foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    k = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + k * d[0], a[1] + k * d[1])


def solve():
    A0, B0, C0 = (0.42, 0.85), (0.1, 0.15), (0.9, 0.22)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0),
         "D": pt("D", *_foot(A0, B0, C0)), "E": pt("E", *_foot(B0, C0, A0)), "F": pt("F", *_foot(C0, A0, B0))}
    # H, where the perpendiculars meet: the triangle HBC is obtuse-angled at H, and its perpendiculars HD, BF, CE
    # (F on CH produced, E on BH produced) have the same feet, so DEF is its pedal triangle too; every
    # obtuse-angled triangle is so related to the acute-angled triangle whose perpendiculars meet at its obtuse
    # corner, so this one figure is general for both cases
    D_, E_ = g["D"]["at"], g["E"]["at"]
    den = (A0[0] - D_[0]) * (B0[1] - E_[1]) - (A0[1] - D_[1]) * (B0[0] - E_[0])
    u = ((A0[0] - B0[0]) * (B0[1] - E_[1]) - (A0[1] - B0[1]) * (B0[0] - E_[0])) / den
    g["H"] = pt("H", A0[0] + u * (D_[0] - A0[0]), A0[1] + u * (D_[1] - A0[1]))
    g.update(segs("AB", "BC", "CA", "AD", "BE", "CF", "DE", "EF", "FD"))
    g.update(l1=P.line_fact("B", "D", "C"), l2=P.line_fact("C", "E", "A"), l3=P.line_fact("A", "F", "B"),
             l4=P.line_fact("A", "H", "D"), l5=P.line_fact("B", "H", "E"), l6=P.line_fact("C", "H", "F"),
             h1=eq([ang("A", "D", "C")], ["R"]), h2=eq([ang("A", "E", "B")], ["R"]), h3=eq([ang("B", "F", "C")], ["R"]),
             goal=[eq([ang("F", "D", "B")], [ang("E", "D", "C")]), eq([ang("D", "E", "C")], [ang("F", "E", "A")]),
                   eq([ang("E", "F", "A")], [ang("D", "F", "B")]),
                   eq([ang("D", "E", "H")], [ang("H", "E", "F")]), eq([ang("D", "F", "H")], [ang("H", "F", "E")])])
    t, (A, B, C, D, E, F, H) = setup(g, *"ABCDEFH")
    # the right angles on the other sides of the perpendiculars
    def other(h, X, V, Y, Z, x, v, y, z):
        s = t.step("I.13", [X, V, Y, Z], f"{x}{v} stands on {y}{z}: the angles {x}{v}{y}, {x}{v}{z} together equal two right angles")
        return t.step("ax.subtract", [s, h], f"the angle at {v} on one side is right, so the other is right",
                      result=eq([ang(x, v, y if ang(x, v, z) in h.value[1] + h.value[2] else z)], ["R"]))
    rADB = other(t.g("h1"), A, D, B, C, "A", "D", "B", "C")
    rBEC = other(t.g("h2"), B, E, C, A, "B", "E", "C", "A")
    rCFA = other(t.g("h3"), C, F, A, B, "C", "F", "A", "B")
    a1, a2 = joined_feet_of_perpendiculars_make_angles_equal_to_opposite_angles(t, B, A, C, F, D, rCFA, t.g("h1"),
                                    "F, D are the feet of the perpendiculars from C, A: the angles BDF, BFD equal the angles BAC, BCA")
    b1, b2 = joined_feet_of_perpendiculars_make_angles_equal_to_opposite_angles(t, C, B, A, D, E, rADB, t.g("h2"),
                                    "D, E are the feet of the perpendiculars from A, B: the angles CED, CDE equal the angles CBA, CAB")
    c1, c2 = joined_feet_of_perpendiculars_make_angles_equal_to_opposite_angles(t, A, C, B, E, F, rBEC, t.g("h3"),
                                    "E, F are the feet of the perpendiculars from B, C: the angles AFE, AEF equal the angles ACB, ABC")
    t.step("ax.trans", [a1, b2], "the angles FDB and EDC both equal the angle BAC: BC makes equal angles with DF and DE, "
           "so it bisects the angle of the pedal triangle at D without")
    dec_fea = t.step("ax.trans", [b1, c2], "the angles DEC and FEA both equal the angle ABC: CA bisects the angle at E without")
    efa_dfb = t.step("ax.trans", [c1, a2], "the angles EFA and DFB both equal the angle ACB: AB bisects the angle at F without")
    # the obtuse-angled triangle HBC: its sides HB, HC are BE, CF, at right angles to CA, AB
    e1 = t.step("fig.ang_sum", [B, E, C, D], "ED is within the angle BEC: it is the angles BED, DEC together")
    e2 = t.step("ax.trans", [rBEC, e1], "the angle BEC is right: the angles BED, DEC together equal a right angle")
    e3 = t.step("fig.ang_sum", [B, E, A, F], "EF is within the angle BEA: it is the angles BEF, FEA together")
    e4 = t.step("ax.trans", [t.g("h2"), e3], "the angle BEA is right: the angles BEF, FEA together equal a right angle")
    e5 = t.step("ax.trans", [e2, e4], "so the angles BED, DEC together equal the angles BEF, FEA together")
    e6 = t.step("ax.subtract", [e5, dec_fea], "take away the equal angles DEC, FEA: the angle BED equals the angle BEF",
                result=eq([ang("B", "E", "D")], [ang("B", "E", "F")]))
    e7 = t.step("fig.same_angle", [B, E, D, H], "H is on EB: the angle BED is the angle HED")
    e8 = t.step("fig.same_angle", [B, E, F, H], "and the angle BEF is the angle HEF")
    e9 = t.step("ax.trans", [e7, e6], "so the angle HED equals the angle BEF")
    t.step("ax.trans", [e9, e8], "and so the angle DEH equals the angle HEF: HB, a side about the obtuse angle, bisects the angle of the pedal triangle at E")
    f1 = t.step("fig.ang_sum", [C, F, B, D], "FD is within the angle CFB: it is the angles CFD, DFB together")
    f2 = t.step("ax.trans", [t.g("h3"), f1], "the angle CFB is right: the angles CFD, DFB together equal a right angle")
    f3 = t.step("fig.ang_sum", [C, F, A, E], "FE is within the angle CFA: it is the angles CFE, EFA together")
    f4 = t.step("ax.trans", [rCFA, f3], "the angle CFA is right: the angles CFE, EFA together equal a right angle")
    f5 = t.step("ax.trans", [f2, f4], "so the angles CFD, DFB together equal the angles CFE, EFA together")
    f6 = t.step("ax.subtract", [f5, efa_dfb], "take away the equal angles DFB, EFA: the angle CFD equals the angle CFE",
                result=eq([ang("C", "F", "D")], [ang("C", "F", "E")]))
    f7 = t.step("fig.same_angle", [C, F, D, H], "H is on FC: the angle CFD is the angle HFD")
    f8 = t.step("fig.same_angle", [C, F, E, H], "and the angle CFE is the angle HFE")
    f9 = t.step("ax.trans", [f7, f6], "so the angle HFD equals the angle CFE")
    t.step("ax.trans", [f9, f8], "and so the angle DFH equals the angle HFE: HC, the other side about the obtuse angle, bisects the angle at F")
    return g, [("feet_on_circles", t)]
