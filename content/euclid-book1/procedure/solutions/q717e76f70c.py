KIND = "relation"

# The triangle ABC with AX, BY, CZ the perpendiculars from the vertices on the opposite sides. What is asked: at
# each vertex the two rectangles the perpendiculars from the other vertices cut off are equal.
#
# Squares are described outwards on the three sides, as in Euclid's I.47, and at each vertex the perpendiculars
# produced cut off from the two squares there parallelograms that are the two rectangles; each is double one of
# two triangles equal by I.4 (lem:rectangles_cut_off_by_perpendiculars). Where the steps differ is where the
# perpendiculars fall, which turns on the angles of the triangle: every angle acute (each foot within its side);
# one angle obtuse, at A by a letter swap (the feet Y and Z on CA and BA produced beyond A); one angle right, at A
# (the perpendiculars from B and C are BA and CA themselves, Y and Z falling at A, stated as the given right
# angle). In the right-angled triangle the rectangles at A have no breadth, and at B and C the rectangles BA, BZ and
# CA, CY are the squares on BA and CA: what is asked there is that the square on BA equals the rectangle BC, BX
# and the square on CA the rectangle CB, CX (lem:square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment,
# the halves of I.47's proof). Two angles cannot be right or obtuse, so these are all the configurations.


def _foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    k = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + k * d[0], a[1] + k * d[1])


GOAL = [eq([P.rect("A", "C", "A", "Y")], [P.rect("A", "B", "A", "Z")]),
        eq([P.rect("B", "C", "B", "X")], [P.rect("B", "A", "B", "Z")]),
        eq([P.rect("C", "A", "C", "Y")], [P.rect("C", "B", "C", "X")])]
# the angle at A right: Y and Z at A, the rectangles BA, BZ and CA, CY the squares on BA and CA
GOAL_RIGHT = [eq([P.rect("B", "C", "B", "X")], [P.sq("B", "A")]),
              eq([P.rect("C", "B", "C", "X")], [P.sq("C", "A")])]

FIGURES = {"acute": ((0.46, 0.66), (0.26, 0.32), (0.7, 0.3)),
           "obtuse": ((0.42, 0.44), (0.18, 0.3), (0.78, 0.26)),
           # A on the circle on the diameter BC, 60 degrees round from C
           "right": ((0.65, 0.3 + 0.3 * 3 ** 0.5 / 2), (0.2, 0.3), (0.8, 0.3))}


def _figure(case):
    """The triangle ABC and the feet of the perpendiculars from A, B, C, each given on its straight line in the order
    it lies; where the angle at A is right, the right angle is given and the perpendiculars from B and C are BA and
    CA, with no feet of their own."""
    A0, B0, C0 = FIGURES[case]
    m = {"A": A0, "B": B0, "C": C0, "X": _foot(A0, B0, C0)}
    if case != "right":
        m.update(Y=_foot(B0, C0, A0), Z=_foot(C0, A0, B0))
    g = {k: pt(k, *v) for k, v in m.items()}
    g.update(segs("AB", "BC", "CA", "AX"))
    g.update(l1=P.line_fact(*P.order_on_line("BXC", m)), h1=eq([ang("A", "X", "B")], ["R"]))
    if case == "right":
        g.update(h0=eq([ang("B", "A", "C")], ["R"]), goal=GOAL_RIGHT)
        return g
    g.update(segs("BY", "CZ"))
    g.update(l2=P.line_fact(*P.order_on_line("CYA", m)), l3=P.line_fact(*P.order_on_line("AZB", m)),
             h2=eq([ang("B", "Y", "C")], ["R"]), h3=eq([ang("C", "Z", "A")], ["R"]), goal=GOAL)
    return g


def _feature(s, a, b):
    return (f"where the perpendicular from {s} falls on the straight line {a}{b}: between {a} and {b}, beyond either, "
            f"or at either end, which is where the triangle's angle at that end is right")


def _trace(g, case):
    t, (A, B, C, X) = setup(g, *"ABCX")
    # where each perpendicular falls: the configuration
    place = {}
    if case == "right":
        for s, a, b in (("B", "C", "A"), ("C", "A", "B")):
            place[s] = t.step("rec.foot", [t.points[s], t.points[a], t.points[b], t.g("h0")],
                              f"the angle BAC is right: the perpendicular from {s} on {a}{b} is {s}A, and falls at A",
                              decision=(P.foot_options(a, b), _feature(s, a, b))).value
    else:
        for s, a, b, ln, hk, ft in (("B", "C", "A", "l2", "h2", "Y"), ("C", "A", "B", "l3", "h3", "Z")):
            place[s] = t.step("rec.foot", [t.points[s], t.points[a], t.points[b], t.g(ln), t.g(hk)], "",
                              decision=(P.foot_options(a, b), _feature(s, a, b))).value
            t.steps[-1]["reason"] = (f"the perpendicular {s}{ft} falls within {a}{b}" if place[s].startswith("between")
                                     else f"the perpendicular {s}{ft} falls on {a}{b} produced, {place[s]}")
    place["A"] = t.step("rec.foot", [A, B, C, t.g("l1"), t.g("h1")], "the perpendicular AX falls within BC",
                        decision=(P.foot_options("B", "C"), _feature("A", "B", "C"))).value
    assert place["A"] == "between B and C"

    def at_foot(s, foot, a, b, hk):
        """The perpendicular s-foot stands at foot on the straight line ab, the angle s foot b given right: the
        angle s foot a is right. Where the foot falls within ab, by I.13; where a lies on the ray from the foot
        through b (the foot on the side produced beyond a), it is the same angle; which, the step that saw where
        the perpendicular falls has read."""
        S_, F_, A_, B_ = (t.points[x] for x in (s, foot, a, b))
        if place[s].startswith("between"):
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
    if case == "right":
        square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(
            t, B, A, C, X, t.g("h0"), t.g("h1"), sq["BA"], sq["BC"],
            "the triangle BAC is right-angled at A and AX is the perpendicular on BC: the square on BA equals the "
            "rectangle BC, BX")
        rXC = at_foot("A", "X", "C", "B", "h1")
        square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(
            t, C, A, B, X, t.g("h0"), rXC, sq["CA"], sq["CB"],
            "and the square on CA equals the rectangle CB, CX")
        t.goal = g["goal"]
        return t
    Y, Z = t.points["Y"], t.points["Z"]
    rYA = at_foot("B", "Y", "A", "C", "h2")
    rectangles_cut_off_by_perpendiculars(t, A, B, C, Y, Z, rYA, t.g("h3"), sq["AB"], sq["AC"],
                                         "the perpendiculars from B and C cut off at A the rectangles AC, AY and AB, AZ: they are equal")
    rZB = at_foot("C", "Z", "B", "A", "h3")
    rectangles_cut_off_by_perpendiculars(t, B, C, A, Z, X, rZB, t.g("h1"), sq["BC"], sq["BA"],
                                         "the perpendiculars from C and A cut off at B the rectangles BA, BZ and BC, BX: they are equal")
    rXC = at_foot("A", "X", "C", "B", "h1")
    rectangles_cut_off_by_perpendiculars(t, C, A, B, X, Y, rXC, t.g("h2"), sq["CA"], sq["CB"],
                                         "the perpendiculars from A and B cut off at C the rectangles CB, CX and CA, CY: they are equal")
    t.goal = g["goal"]
    return t


def solve():
    out = [("squares_on_the_sides", _trace(_figure(case), case)) for case in ("acute", "obtuse", "right")]
    return _figure("acute"), out
