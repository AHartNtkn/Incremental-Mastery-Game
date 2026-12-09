KIND = "relation"


def _foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    k = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + k * d[0], a[1] + k * d[1])


GOAL = [eq([P.rect("A", "C", "A", "Y")], [P.rect("A", "B", "A", "Z")]),
        eq([P.rect("B", "C", "B", "X")], [P.rect("B", "A", "B", "Z")]),
        eq([P.rect("C", "A", "C", "Y")], [P.rect("C", "B", "C", "X")])]


def _figure(A0, B0, C0):
    """The triangle ABC and the feet X, Y, Z of the perpendiculars from A, B, C, each given on its straight line in
    the order it lies."""
    m = {"A": A0, "B": B0, "C": C0, "X": _foot(A0, B0, C0), "Y": _foot(B0, C0, A0), "Z": _foot(C0, A0, B0)}
    g = {k: pt(k, *v) for k, v in m.items()}
    g.update(segs("AB", "BC", "CA", "AX", "BY", "CZ"))
    g.update(l1=P.line_fact(*P.order_on_line("BXC", m)), l2=P.line_fact(*P.order_on_line("CYA", m)),
             l3=P.line_fact(*P.order_on_line("AZB", m)),
             h1=eq([ang("A", "X", "B")], ["R"]), h2=eq([ang("B", "Y", "C")], ["R"]), h3=eq([ang("C", "Z", "A")], ["R"]))
    return g


def _trace(g):
    t, (A, B, C, X, Y, Z) = setup(g, *"ABCXYZ")
    m = t.coords

    def at_foot(s, foot, a, b, hk):
        """The perpendicular s-foot stands at foot on the straight line ab, the angle s foot b given right: the
        angle s foot a is right."""
        S_, F_, A_, B_ = (t.points[x] for x in (s, foot, a, b))
        if P.between(m[a], m[foot], m[b]):
            k = t.step("I.13", [S_, F_, A_, B_],
                       f"{s}{foot} stands on {a}{b}: the angles {s}{foot}{a}, {s}{foot}{b} together equal two right angles")
            k = t.step("ax.subst", [k, t.g(hk)], f"the angle {s}{foot}{b} is a right angle", out=ang(s, foot, b))
            return t.step("ax.cancel", [k], f"take one right angle from both: the angle {s}{foot}{a} is a right angle")
        k = t.step("fig.same_angle", [B_, F_, S_, A_], f"{a} is on {foot}{b}, so the angle {s}{foot}{a} is the angle {s}{foot}{b}")
        return t.step("ax.trans", [k, t.g(hk)], f"so the angle {s}{foot}{a} is a right angle")
    sq = {}
    for a, b, c in (("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B")):
        st, nm, na, nb = square_out(t, a, b, c)
        sq[a + b], sq[b + a] = (st, nm, na, nb), (st, nm, nb, na)
    rYA = at_foot("B", "Y", "A", "C", "h2")
    rectangles_cut_off_by_perpendiculars(t, A, B, C, Y, Z, rYA, t.g("h3"), sq["AB"], sq["AC"],
                            "the perpendiculars from B and C cut off at A the rectangles AC, AY and AB, AZ: they are equal")
    rZB = at_foot("C", "Z", "B", "A", "h3")
    rectangles_cut_off_by_perpendiculars(t, B, C, A, Z, X, rZB, t.g("h1"), sq["BC"], sq["BA"],
                            "the perpendiculars from C and A cut off at B the rectangles BA, BZ and BC, BX: they are equal")
    rXC = at_foot("A", "X", "C", "B", "h1")
    rectangles_cut_off_by_perpendiculars(t, C, A, B, X, Y, rXC, t.g("h2"), sq["CA"], sq["CB"],
                            "the perpendiculars from A and B cut off at C the rectangles CB, CX and CA, CY: they are equal")
    return t


def solve():
    # every angle acute: each foot on its side
    g = _figure((0.46, 0.66), (0.26, 0.32), (0.7, 0.3))
    g["goal"] = GOAL
    t = _trace(g)
    return g, [("squares_on_the_sides", t)]
