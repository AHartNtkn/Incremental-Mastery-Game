KIND = "relation"


def solve():
    A0, B0, C0 = (0.46, 0.66), (0.26, 0.32), (0.7, 0.3)

    def foot(p, a, b):
        d = (b[0] - a[0], b[1] - a[1])
        k = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
        return (a[0] + k * d[0], a[1] + k * d[1])
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0),
         "X": pt("X", *foot(A0, B0, C0)), "Y": pt("Y", *foot(B0, C0, A0)), "Z": pt("Z", *foot(C0, A0, B0))}
    g.update(segs("AB", "BC", "CA", "AX", "BY", "CZ"))
    g.update(l1=P.line_fact("B", "X", "C"), l2=P.line_fact("C", "Y", "A"), l3=P.line_fact("A", "Z", "B"),
             h1=eq([ang("A", "X", "B")], ["R"]), h2=eq([ang("B", "Y", "C")], ["R"]), h3=eq([ang("C", "Z", "A")], ["R"]),
             goal=[eq([P.rect("A", "C", "A", "Y")], [P.rect("A", "B", "A", "Z")]),
                   eq([P.rect("B", "C", "B", "X")], [P.rect("B", "A", "B", "Z")]),
                   eq([P.rect("C", "A", "C", "Y")], [P.rect("C", "B", "C", "X")])])
    t, (A, B, C, X, Y, Z) = setup(g, *"ABCXYZ")

    def other_right(h, s, foot, a, b, hk):
        """The perpendicular s-foot stands on ab at foot: the angle s foot b is right, given s foot a right."""
        k = t.step("I.13", [t.points[s], t.points[foot], t.points[a], t.points[b]],
                   f"{s}{foot} stands on {a}{b}: the angles {s}{foot}{a}, {s}{foot}{b} together equal two right angles")
        k = t.step("ax.subst", [k, t.g(hk)], f"the angle {s}{foot}{a} is a right angle", out=ang(s, foot, a))
        return t.step("ax.cancel", [k], f"take one right angle from both: the angle {s}{foot}{b} is a right angle")
    sq = {}
    for a, b, c in (("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B")):
        st, nm, na, nb = s2_square_out(t, a, b, c)
        sq[a + b], sq[b + a] = (st, nm, na, nb), (st, nm, nb, na)
    rYA = other_right(None, "B", "Y", "C", "A", "h2")
    s2_rectangles_at_vertex(t, A, B, C, Y, Z, rYA, t.g("h3"), sq["AB"], sq["AC"],
                            "the perpendiculars from B and C cut off at A the rectangles AC, AY and AB, AZ: they are equal")
    rZB = other_right(None, "C", "Z", "A", "B", "h3")
    s2_rectangles_at_vertex(t, B, C, A, Z, X, rZB, t.g("h1"), sq["BC"], sq["BA"],
                            "the perpendiculars from C and A cut off at B the rectangles BA, BZ and BC, BX: they are equal")
    rXC = other_right(None, "A", "X", "B", "C", "h1")
    s2_rectangles_at_vertex(t, C, A, B, X, Y, rXC, t.g("h2"), sq["CA"], sq["CB"],
                            "the perpendiculars from A and B cut off at C the rectangles CB, CX and CA, CY: they are equal")
    return g, [("squares_on_the_sides", t)]
