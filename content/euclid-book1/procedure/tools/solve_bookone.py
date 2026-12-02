"""Group "bookone": full traces for witnesses of I.14, I.18, I.21 and c.I2
(note 134 C2-C3). solve.py runs this file in its own namespace, so solver,
P, Trace, pt, setup, segs, place, pick and the term helpers are its own."""


# ---------------------------------------------------------------- point_within_lines_less_than_sides (I.21)

@solver("point_within_lines_less_than_sides")
def point_within_lines(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABCO"}
    g.update(segs("AB", "BC", "CA"))
    g.update(goal=gt([seg("A", "B"), seg("B", "C"), seg("C", "A")], [seg("O", "A"), seg("O", "B"), seg("O", "C")]))
    t, (A, B, C, O) = setup(g, "A", "B", "C", "O")
    t.step("g.join", [O, A], "join OA")
    t.step("g.join", [O, B], "join OB")
    t.step("g.join", [O, C], "join OC")
    s4 = t.step("I.21", [A, B, C, O], "BO and OC are drawn from the ends of the side BC to O within the triangle, so they are together less than BA and AC")
    s5 = t.step("I.21", [B, C, A, O], "CO and OA are drawn from the ends of the side CA to O within the triangle, so they are together less than CB and BA")
    s6 = t.step("I.21", [C, A, B, O], "AO and OB are drawn from the ends of the side AB to O within the triangle, so they are together less than AC and CB")
    s7 = t.step("ax.add_unequal", [pick(s4, gt([seg("B", "A"), seg("A", "C")], [seg("B", "O"), seg("O", "C")])),
                                   pick(s5, gt([seg("C", "B"), seg("B", "A")], [seg("C", "O"), seg("O", "A")]))],
                "adding: BA, AC, CB, BA together are greater than BO, OC, CO, OA together")
    s8 = t.step("ax.add_unequal", [s7, pick(s6, gt([seg("A", "C"), seg("C", "B")], [seg("A", "O"), seg("O", "B")]))],
                "adding: twice the three sides are greater than twice OA, OB, OC together")
    t.step("ax.halves_unequal", [s8], "halving: the three sides are together greater than OA, OB, OC together")
    return g, [("I.21_three_times", t)]


# ---------------------------------------------------------------- point_in_base_greater_side (I.18)

@solver("point_in_base_greater_side")
def point_in_base(params):
    k = params["k"]
    g = {n: pt(n, params[n + "x"], params[n + "y"]) for n in "ABC"}
    b, c = (params["Bx"], params["By"]), (params["Cx"], params["Cy"])
    g["D"] = pt("D", b[0] + k * (c[0] - b[0]), b[1] + k * (c[1] - b[1]))
    g.update(segs("AB", "BC", "CA", "AD"))
    # the item names "the greater of AB, AC": the family names it AB
    g.update(h1=gt([seg("A", "B")], [seg("A", "C")]), goal=gt([seg("A", "B")], [seg("A", "D")]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    s1 = t.step("I.18", [t.g("h1")], "AB is greater than AC, so in the triangle ABC the angle ACB, opposite AB, is greater than the angle ABC, opposite AC")
    s2 = t.step("I.16", [A, C, D, B], "CD of the triangle ACD is produced to B, so the exterior angle ADB is greater than the interior opposite angle ACD")
    s3 = t.step("fig.same_angle", [B, C, A, D], "D is on CB, so the angle ACD is the angle ACB")
    s4 = t.step("fig.same_angle", [C, B, A, D], "D is on BC, so the angle ABD is the angle ABC")
    s5 = t.step("ax.subst", [pick(s2, gt([ang("A", "D", "B")], [ang("A", "C", "D")])), s3],
                "so the angle ADB is greater than the angle ACB")
    s6 = t.step("ax.trans_unequal", [s5, s1], "the angle ACB is greater than the angle ABC, so the angle ADB is greater than the angle ABC")
    s7 = t.step("ax.subst", [s6, s4], "the angle ABC is the angle ABD: the angle ADB is greater than the angle ABD")
    t.step("I.19", [s7], "in the triangle ABD the greater angle ADB has the greater side opposite it: AB is greater than AD")
    return g, [("angles", t)]


# ---------------------------------------------------------------- rhombus_diagonal_through_middle (I.14)

@solver("rhombus_diagonal_through_middle")
def rhombus_middle(params):
    s, th, turn = params["side"], math.radians(params["angle_A_deg"]), params["turn_deg"]
    D0 = (s * math.cos(th), s * math.sin(th))
    C0 = (s + D0[0], D0[1])
    g = place([("A", (0, 0)), ("B", (s, 0)), ("C", C0), ("D", D0), ("O", (C0[0] / 2, C0[1] / 2))], turn)
    g.update(segs("AB", "BC", "CD", "DA", "AC", "OB", "OD"))
    g.update(h1=["rh", P.fig_name("rh", "ABCD")], h2=eq([seg("A", "O")], [seg("O", "C")]),
             goal=P.norm(["line", "BOD"]))
    t, (A, B, C, D, O) = setup(g, "A", "B", "C", "D", "O")
    h = t.g("h1")
    s1 = t.step("def.rhombus", [h], "a rhombus has all its sides equal: AB equals CB", result=eq([seg("A", "B")], [seg("B", "C")]))
    s2 = t.step("def.rhombus", [h], "and AD equals CD", result=eq([seg("A", "D")], [seg("C", "D")]))
    s3 = t.step("ax.common", [O, B], "OB is common to the triangles AOB and COB")
    s4 = t.step("I.8", [t.g("h2"), s3, s1], "AO, OB equal CO, OB, and the bases AB, CB are equal: the angles AOB and COB are equal")
    s5 = t.step("ax.common", [O, D], "OD is common to the triangles AOD and COD")
    s6 = t.step("I.8", [t.g("h2"), s5, s2], "AO, OD equal CO, OD, and the bases AD, CD are equal: the angles AOD and COD are equal")
    s7 = t.step("def.right", [s4, A, O, C, B], "BO stands on AC making the adjacent angles equal, so each is a right angle")
    s8 = t.step("def.right", [s6, A, O, C, D], "DO stands on AC making the adjacent angles equal, so each is a right angle")
    s9 = t.step("ax.add", [pick(s7, eq([ang("A", "O", "B")], ["R"])), pick(s8, eq([ang("A", "O", "D")], ["R"]))],
                "adding: the angles AOB and AOD together equal two right angles",
                result=eq([ang("A", "O", "B"), ang("A", "O", "D")], ["R", "R"]))
    t.step("I.14", [s9, A, O, B, D], "at the point O of AO, the straight lines OB and OD on opposite sides of it make the adjacent angles together equal to two right angles, so OB and OD are in one straight line")
    return g, [("right_angles", t)]


# ---------------------------------------------------------------- equilateral_at_point (c.I2)

@solver("equilateral_at_point")
def equilateral_at_point(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABC"}
    g.update(segs("BC"))
    g.update(goal=[eq([seg("A", "E")], [seg("B", "C")]), eq([seg("A", "F")], [seg("B", "C")]),
                   eq([seg("E", "F")], [seg("B", "C")])])
    t, (A, B, C) = setup(g, "A", "B", "C")
    Ee = t.tool("c.I2", [A, B, C], "E", "at the point A place AE equal to the given straight line BC",
                free="the end of BC A is joined to, and the side of the equilateral triangle: the same argument")
    t.step("g.join", [A, Ee], "draw AE")
    F = t.tool("c.I1", [A, Ee], "F", "on AE describe the equilateral triangle AEF", free="either side of AE: the same argument")
    t.step("g.join", [A, F], "draw its side AF")
    t.step("g.join", [Ee, F], "draw its side EF")
    eAE = pick(Ee, eq([seg("A", "E")], [seg("B", "C")]))
    s1 = t.step("ax.trans", [pick(F, eq([seg("A", "F")], [seg("A", "E")])), eAE], "AF equals AE, and AE equals BC: AF equals BC")
    s2 = t.step("ax.trans", [pick(F, eq([seg("E", "F")], [seg("A", "E")])), eAE], "EF equals AE, and AE equals BC: EF equals BC")
    t.step("g.state", [eAE, s1, s2], "the triangle AEF has its three sides each equal to BC, and its corner A at the given point")
    return g, [("I.2_then_I.1", t)]
