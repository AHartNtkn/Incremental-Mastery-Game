KIND = "relation"

# AB equals BC; N is the foot of the perpendicular from C on AB. The angles at A and C are equal (I.5), so
# both acute, and the foot never falls beyond A; it falls within AB where the angle ABC is acute and on AB
# produced beyond B where it is obtuse: two figures, two traces. (Where the angle ABC is right the foot is B
# itself and BN is no straight line, so the statement does not arise.)


def _figure(b_deg):
    B0 = (0.62, 0.18) if b_deg < 90 else (0.52, 0.2)
    A0 = (0.12, 0.2)
    r = math.dist(A0, B0)
    th = math.atan2(A0[1] - B0[1], A0[0] - B0[0]) - math.radians(b_deg)
    C0 = (B0[0] + r * math.cos(th), B0[1] + r * math.sin(th))
    u = P.sub(B0, A0)
    k = P.dot(P.sub(C0, A0), u) / P.dot(u, u)
    N0 = (A0[0] + k * u[0], A0[1] + k * u[1])
    sq = P.sq
    g = {k_: pt(k_, *v) for k_, v in zip("ABCN", (A0, B0, C0, N0))}
    g.update(segs("AB", "BC", "CA", "CN"))
    g.update(l1=P.line_fact("A", "N", "B") if b_deg < 90 else P.line_fact("A", "B", "N"),
             h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([ang("C", "N", "A")], ["R"]),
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
    where = t.step("rec.ray", [B, A, N], "the foot N falls on BA, within AB: the angle ABC is acute" if b_deg < 90 else
                   "the foot N falls on AB produced beyond B: the angle ABC is obtuse",
                   decision=(["same", "opposite"], "whether the perpendicular from C falls within AB or on AB produced beyond B"))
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


def solve():
    g, t1 = _trace(50)
    _, t2 = _trace(118)
    return g, [("pythagoras_twice", t1), ("pythagoras_twice", t2)]
