KIND = "relation"

# AB equals BC; N is the foot of the perpendicular from C on AB. The angles at A and C are equal (I.5), and two
# angles of a triangle are less than two right angles (I.17), so both are acute: the foot falls neither at A nor
# beyond A. It falls within AB where the angle ABC is acute, on AB produced beyond B where it is obtuse, and at B
# itself where it is right (the boundary, read only from the datum that the angle ABC is right): there the
# altitude is CB, AN is AB, CN is CB and BN is no straight line, so the squares on BC, CA, AB together equal the
# square on AB with three times the square on CB. Three figures, three traces, each opening with the step that
# sees where the perpendicular falls.

FOOT = ("where the perpendicular from C on AB falls: between A and B, beyond B, or at B itself (the equal angles at "
        "A and C are acute, so it falls neither at A nor beyond A)")


def _figure(b_deg):
    B0 = (0.62, 0.18) if b_deg < 90 else (0.52, 0.2)
    A0 = (0.12, 0.2)
    r = math.dist(A0, B0)
    th = math.atan2(A0[1] - B0[1], A0[0] - B0[0]) - math.radians(b_deg)
    C0 = (B0[0] + r * math.cos(th), B0[1] + r * math.sin(th))
    sq = P.sq
    g = {k_: pt(k_, *v) for k_, v in zip("ABC", (A0, B0, C0))}
    g.update(segs("AB", "BC", "CA"))
    g["h1"] = eq([seg("A", "B")], [seg("B", "C")])
    if b_deg == 90:
        # the boundary: the angle ABC right; the altitude from C is CB itself, N is B
        g["h2"] = eq([ang("A", "B", "C")], ["R"])
        g["goal"] = eq([sq("B", "C"), sq("C", "A"), sq("A", "B")],
                       [sq("A", "B"), sq("B", "C"), sq("B", "C"), sq("B", "C")])
        return g
    u = P.sub(B0, A0)
    k = P.dot(P.sub(C0, A0), u) / P.dot(u, u)
    g["N"] = pt("N", A0[0] + k * u[0], A0[1] + k * u[1])
    g.update(segs("CN"))
    g.update(l1=P.line_fact("A", "N", "B") if b_deg < 90 else P.line_fact("A", "B", "N"),
             h2=eq([ang("C", "N", "A")], ["R"]),
             goal=eq([sq("B", "C"), sq("C", "A"), sq("A", "B")],
                     [sq("A", "N"), sq("B", "N"), sq("B", "N"), sq("C", "N"), sq("C", "N"), sq("C", "N")]))
    if b_deg > 90:
        # the perpendicular CN falls on AB produced
        g.update(segs("BN"))
    return g


def _trace(b_deg):
    sq = P.sq
    g = _figure(b_deg)
    t, (A, B, C, N) = setup(g, *"ABCN")
    t.step("rec.foot", [C, A, B], "the perpendicular CN from C falls between A and B, at N" if b_deg < 90 else
           "the perpendicular CN from C falls on AB produced beyond B, at N", decision=(P.foot_options("A", "B"), FOOT))
    if b_deg < 90:
        s1 = t.step("I.13", [C, N, A, B], "CN stands on the straight line AB: the angles CNA and CNB together equal two right angles")
        s2 = t.step("ax.subst", [s1, t.g("h2")], "the angle CNA is a right angle", out=ang("C", "N", "A"))
        s3 = t.step("ax.cancel", [s2], "take one right angle from both: the angle CNB is a right angle")
    else:
        s1 = t.step("fig.same_angle", [A, N, C, B], "B is on NA, so the angle CNB is the angle CNA")
        s3 = t.step("ax.trans", [t.g("h2"), s1], "so the angle CNB is a right angle")
    s4 = t.step("I.47", [t.g("h2")], "the triangle CNA is right-angled at N: the square on CA equals the squares on AN and NC")
    s5 = t.step("I.47", [s3], "the triangle CNB is right-angled at N: the square on BC equals the squares on BN and NC")
    s6 = t.step("lem.sq_of_equal", [t.g("h1")], "AB equals BC, so the squares on them are equal")
    s7 = t.step("ax.trans", [s6, s5], "so the square on AB also equals the squares on BN and NC")
    s8 = t.step("ax.add", [s5, s4], "add: the squares on BC and CA together equal the squares on BN, NC, AN, NC together",
                result=eq([sq("B", "C"), sq("C", "A")], [sq("B", "N"), sq("C", "N"), sq("A", "N"), sq("C", "N")]))
    t.step("ax.add", [s8, s7],
           "add the square on AB and its equal: the squares on BC, CA, AB together equal the square on AN, twice the square on BN and three times the square on CN",
           result=g["goal"])
    return g, t


def _right_at_B():
    """The boundary: the angle ABC is given right. The perpendicular from C on AB is CB itself, its foot N is B,
    and BN is no straight line: AN is AB and CN is CB."""
    sq = P.sq
    g = _figure(90)
    t, (A, B, C) = setup(g, *"ABC")
    t.step("rec.foot", [C, A, B, t.g("h2")],
           "the angle ABC is given right: the perpendicular from C on AB is CB itself, and falls at B, so N is B, "
           "AN is AB and CN is CB", decision=(P.foot_options("A", "B"), FOOT))
    s1 = t.step("I.47", [t.g("h2")], "the triangle ABC is right-angled at B: the square on CA equals the squares on AB and BC")
    s2 = t.step("ax.common_square", [B, C], "the square on BC is common")
    s3 = t.step("ax.add", [s1, s2], "add the square on BC to each: the squares on BC and CA together equal the square on AB and twice the square on BC",
                result=eq([sq("B", "C"), sq("C", "A")], [sq("A", "B"), sq("B", "C"), sq("B", "C")]))
    s4 = t.step("lem.sq_of_equal", [t.g("h1")], "AB equals BC, so the squares on them are equal")
    t.step("ax.add", [s3, s4],
           "add the square on AB and its equal, the square on BC: the squares on BC, CA, AB together equal the square on AB "
           "(the square on AN) and three times the square on BC (the square on CN), BN being no straight line",
           result=g["goal"])
    t.goal = g["goal"]
    return g, t


def solve():
    g, t1 = _trace(50)
    _, t2 = _trace(118)
    _, t3 = _right_at_B()
    return g, [("pythagoras_twice", t1), ("pythagoras_twice", t2), ("pythagoras_once", t3)]
