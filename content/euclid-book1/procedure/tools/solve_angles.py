"""Group "angles": full traces for witnesses of pick keys on angles (note 134
C2-C3; note 54 C1-C3): I.26 read for its angle, and for its sides and angle;
I.34 read for its angles, and for its sides, angles and halves; the halves,
remainders and parts of unequal angles. solve.py runs this file in its own
namespace, so solver, P, Trace, pt, setup, segs, place, pick and the term
helpers are its own."""


def _meet_xy(p, u, q, w):
    """The meeting of the straight lines p + s u and q + t w."""
    det = u[0] * (-w[1]) - u[1] * (-w[0])
    s = ((q[0] - p[0]) * (-w[1]) - (q[1] - p[1]) * (-w[0])) / det
    return (p[0] + s * u[0], p[1] + s * u[1])


# ---------------------------------------------------------------- crossed_triangles_equal (I.26, sides and angle)

@solver("crossed_triangles_equal")
def crossed_triangles(params):
    L, u, h = params["AB"], params["u"], params["h"]
    D0 = (L * (1 - u), h)
    R0 = _meet_xy((0, 0), D0, (L, 0), (u * L - L, h))
    g = place([("A", (0, 0)), ("B", (L, 0)), ("C", (u * L, h)), ("D", D0), ("R", R0)], params["turn_deg"])
    g.update(segs("AB", "AC", "BD", "AD", "BC"))
    g.update(h1=eq([seg("A", "C")], [seg("B", "D")]), h2=eq([seg("A", "D")], [seg("B", "C")]))
    t, (A, B, C, D, R) = setup(g, "A", "B", "C", "D", "R")
    s1 = t.step("ax.common", [A, B], "AB is a side of both the triangles ACB and BDA")
    s2 = t.step("I.8", [t.g("h1"), t.g("h2"), s1],
                "the triangles ACB and BDA have AC, CB equal to BD, DA, and the base AB common: the angles ACB and BDA are equal")
    s3 = t.step("fig.same_angle", [B, C, A, R], "R is on CB, so the angle ACB is the angle ACR")
    s4 = t.step("fig.same_angle", [A, D, B, R], "R is on DA, so the angle BDA is the angle BDR")
    s5 = t.step("ax.trans", [s3, s2], "so the angle ACR equals the angle BDA")
    s6 = t.step("ax.trans", [s5, s4], "and so equals the angle BDR")
    s7 = t.step("I.15", [A, D, C, B, R], "AD and BC cut at R: the vertical angles ARC and BRD are equal")
    t.step("I.26", [s7, s6, t.g("h1"), A, R, C, B, R, D],
           "the triangles ARC and BRD have the angles at R equal, the angles at C and D equal, and the sides AC, BD, "
           "opposite the equal angles at R, equal: so the remaining sides are equal, AR to BR and RC to RD, and the "
           "remaining angles RAC and RBD are equal")
    return g, [("equal_angles_at_C_and_D", t)]


# ---------------------------------------------------------------- isosceles_perpendiculars_bisect (I.26, its angle)

def _foot_xy(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    k = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + k * d[0], a[1] + k * d[1])


@solver("isosceles_perpendiculars_bisect")
def isosceles_perpendiculars_bisect(params):
    b, th = params["BC"], math.radians(params["base_angle_deg"])
    B0, C0, A0 = (-b / 2, 0.0), (b / 2, 0.0), (0.0, b / 2 * math.tan(th))
    E0, F0 = _foot_xy(B0, A0, C0), _foot_xy(C0, A0, B0)
    O0 = _meet_xy(B0, (E0[0] - B0[0], E0[1] - B0[1]), C0, (F0[0] - C0[0], F0[1] - C0[1]))
    g = place([("A", A0), ("B", B0), ("C", C0), ("E", E0), ("F", F0), ("O", O0)], params["turn_deg"])
    g.update(segs("AB", "AC", "BC", "BE", "CF", "AO"))
    g.update(h1=eq([seg("A", "B")], [seg("A", "C")]), h2=eq([ang("B", "E", "C")], ["R"]),
             h3=eq([ang("C", "F", "B")], ["R"]))
    t, (A, B, C, Ee, F, O) = setup(g, "A", "B", "C", "E", "F", "O")
    s1 = t.step("I.5", [t.g("h1")], "AB equals AC, so the angles ABC and ACB at the base are equal")
    s2 = t.step("fig.same_angle", [A, C, B, Ee], "E is on CA, so the angle ACB is the angle ECB")
    s3 = t.step("fig.same_angle", [A, B, C, F], "F is on BA, so the angle ABC is the angle FBC")
    s4 = t.step("ax.trans", [s1, s2], "so the angle ABC equals the angle ECB")
    s5 = t.step("ax.trans", [s4, s3], "and the angle ECB equals the angle FBC")
    s6 = t.step("ax.trans", [t.g("h2"), t.g("h3")], "the angles BEC and CFB are both right angles, so they are equal")
    s7 = t.step("ax.common", [B, C], "BC is a side of both the triangles BEC and CFB")
    s8 = t.step("I.26", [s6, s5, s7, B, Ee, C, C, F, B],
                "the triangles BEC and CFB have the right angles at E and F equal, the angles at C and B equal, and the side "
                "BC, opposite the right angles, common: so the remaining angles EBC and FCB are equal")
    s9 = t.step("fig.same_angle", [Ee, B, C, O], "O is on BE, so the angle EBC is the angle OBC")
    s10 = t.step("fig.same_angle", [F, C, B, O], "O is on CF, so the angle FCB is the angle OCB")
    s11 = t.step("ax.trans", [pick(s8, eq([ang("E", "B", "C")], [ang("F", "C", "B")])), s9],
                 "so the angle OBC equals the angle FCB")
    s12 = t.step("ax.trans", [s11, s10], "and so equals the angle OCB")
    s13 = t.step("I.6", [s12], "the angles OBC and OCB of the triangle OBC are equal, so the sides OB and OC opposite them are equal")
    s14 = t.step("ax.common", [A, O], "AO is a side of both the triangles ABO and ACO")
    s15 = t.step("I.8", [t.g("h1"), s14, s13],
                 "the triangles ABO and ACO have AB, AO equal to AC, AO, and the bases BO, CO equal: the angles BAO and CAO "
                 "are equal, so AO bisects the angle at the vertex")
    s16 = t.step("I.8", [s14, s13, t.g("h1")],
                 "in the same triangles the angles AOB and AOC, contained by the equal sides about O, are equal")
    s17 = t.step("I.13", [A, O, F, C], "AO stands on the straight line FC: the angles AOF and AOC together equal two right angles")
    s18 = t.step("I.13", [A, O, Ee, B], "AO stands on the straight line EB: the angles AOE and AOB together equal two right angles")
    s19 = t.step("ax.trans", [s17, s18], "both equal two right angles")
    s20 = t.step("ax.subst", [s19, s16], "put the angle AOC for its equal AOB", out=ang("A", "O", "B"))
    s21 = t.step("ax.cancel", [s20], "take the angle AOC from both: the angles AOF and AOE are equal, so AO bisects the angle "
                 "FOE between the perpendiculars")
    t.step("g.state", [s15, s21], "AO bisects the vertical angle BAC and the angle FOE between the perpendiculars")
    return g, [("equal_triangles_on_the_base", t)]


# ---------------------------------------------------------------- parallelogram_one_right_angle (I.34, its angles)

@solver("parallelogram_one_right_angle")
def parallelogram_one_right(params):
    a, d = params["AB"], params["AD"]
    g = place([("A", (0, 0)), ("B", (a, 0)), ("C", (a, d)), ("D", (0, d))], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=eq([ang("D", "A", "B")], ["R"]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    s1 = t.step("def.parallelogram", [t.g("h1")], "ABCD is a parallelogram: AD is parallel to BC", result=P.par("AD", "BC"))
    s2 = t.step("I.29.int", [s1, A, D, B, C, A, B],
                "AB falls on the parallels AD and BC: the interior angles DAB and ABC together equal two right angles")
    s3 = t.step("ax.subst", [s2, t.g("h2")], "the angle DAB is a right angle", out=ang("D", "A", "B"))
    s4 = t.step("ax.cancel", [s3], "take the right angle DAB from both: the angle ABC is a right angle")
    s5 = t.step("I.34", [t.g("h1")], "the opposite angles of the parallelogram are equal: BCD to DAB, and CDA to ABC")
    s6 = t.step("ax.trans", [pick(s5, eq([ang("D", "A", "B")], [ang("B", "C", "D")])), t.g("h2")],
                "the angle BCD equals DAB, a right angle")
    s7 = t.step("ax.trans", [pick(s5, eq([ang("A", "B", "C")], [ang("C", "D", "A")])), s4],
                "the angle CDA equals ABC, a right angle")
    t.step("g.state", [s4, s6, s7], "the angles ABC, BCD and CDA are right angles, as DAB is")
    return g, [("interior_angles_then_opposite", t)]


# ---------------------------------------------------------------- angle_exceeds_the_others_obtuse (halves of unequal angles)

@solver("angle_exceeds_the_others_obtuse")
def angle_exceeds_others(params):
    A_, share, ab = math.radians(params["angle_A_deg"]), params["B_share"], params["AB"]
    B_ = (math.pi - A_) * share
    C_ = math.pi - A_ - B_
    ac = ab * math.sin(B_) / math.sin(C_)
    g = place([("A", (0, 0)), ("B", (ab, 0)), ("C", (ac * math.cos(A_), ac * math.sin(A_)))], params["turn_deg"])
    g.update(segs("AB", "BC", "CA"))
    g.update(h1=gt([ang("B", "A", "C")], [ang("A", "B", "C"), ang("A", "C", "B")]))
    t, (A, B, C) = setup(g, "A", "B", "C")
    s1 = t.step("ax.common", [B, A, C], "the angle BAC equals itself")
    s2 = t.step("ax.add_unequal", [t.g("h1"), s1],
                "add the angle BAC to both: BAC taken twice is greater than the three angles BAC, ABC, ACB together")
    s3 = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together equal two right angles")
    s4 = t.step("ax.subst", [s2, s3], "put two right angles for the three angles: BAC taken twice is greater than two right angles")
    t.step("ax.halves_unequal", [s4], "halves of unequals: the angle BAC is greater than a right angle, so the triangle is obtuse-angled")
    return g, [("add_the_angle", t)]


# ---------------------------------------------------------------- quadrilateral_two_adjacent_sides_equal (remainders of unequal angles)

@solver("quadrilateral_two_adjacent_sides_equal")
def quad_adjacent_equal(params):
    s, beta = params["AB"], math.radians(params["angle_B_deg"])
    alpha, gamma = math.radians(params["angle_A_deg"]), math.radians(params["angle_C_deg"])
    B0, A0, C0 = (0.0, 0.0), (s, 0.0), (s * math.cos(beta), s * math.sin(beta))
    rot_ = lambda v, a: (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))
    # from A, the side AD turns from AB through alpha towards C; from C, CD turns from CB through gamma towards A
    dA = rot_((-1.0, 0.0), -alpha)
    dC = rot_((-math.cos(beta), -math.sin(beta)), gamma)
    D0 = _meet_xy(A0, dA, C0, dC)
    g = place([("A", A0), ("B", B0), ("C", C0), ("D", D0)], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=eq([seg("A", "B")], [seg("B", "C")]), h2=gt([ang("D", "A", "B")], [ang("B", "C", "D")]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    t.step("g.join", [A, C], "join AC")
    s2 = t.step("I.5", [t.g("h1")], "BA equals BC, so the angles BAC and BCA at the base of the triangle ABC are equal")
    s3 = t.step("fig.ang_sum", [D, A, B, C], "AC lies inside the angle DAB, so that angle is made up of DAC and CAB")
    s4 = t.step("fig.ang_sum", [B, C, D, A], "CA lies inside the angle BCD, so that angle is made up of BCA and ACD")
    s5 = t.step("ax.subst", [t.g("h2"), s3], "write the angle DAB as its two parts", out=ang("D", "A", "B"))
    s6 = t.step("ax.subst", [s5, s4], "write the angle BCD as its two parts", out=ang("B", "C", "D"))
    s7 = t.step("ax.subtract_unequal", [s6, s2],
                "take the equal angles CAB and BCA from the unequal wholes: the remainder DAC is greater than ACD")
    t.step("I.19", [s7], "in the triangle ACD the greater angle DAC has the greater side CD opposite it: CD is longer than AD")
    return g, [("join_the_diagonal", t)]


# ---------------------------------------------------------------- equilateral_side_produced (the whole angle and its part)

@solver("equilateral_side_produced")
def equilateral_produced(params):
    a, k = params["AB"], params["CQ_over_BC"]
    g = place([("B", (0, 0)), ("C", (a, 0)), ("A", (a / 2, a * math.sqrt(3) / 2)), ("Q", (a + k * a, 0))], params["turn_deg"])
    g.update(segs("AB", "BC", "CA", "CQ"))
    g.update(h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "A")]))
    t, (A, B, C, Q) = setup(g, "A", "B", "C", "Q")
    t.step("g.join", [A, Q], "join AQ")
    s1 = t.step("ax.whole_part_ang", [B, A, Q, C], "AC lies inside the angle BAQ: the whole angle BAQ is greater than its part BAC")
    s2 = t.step("I.5", [t.g("h2")], "CA equals CB, so the angles CAB and CBA are equal")
    s3 = t.step("ax.subst", [s1, s2], "put the angle CBA for its equal BAC: the angle BAQ is greater than CBA", out=ang("B", "A", "C"))
    s4 = t.step("fig.same_angle", [C, B, A, Q], "Q is on BC produced, so the angle CBA is the angle QBA")
    s5 = t.step("ax.subst", [s3, s4], "so the angle BAQ is greater than the angle QBA", out=ang("A", "B", "C"))
    t.step("I.19", [s5], "in the triangle ABQ the greater angle BAQ has the greater side QB opposite it: Q is nearer to A than to B")
    return g, [("whole_and_part", t)]


# ---------------------------------------------------------------- parallelograms_two_sides_and_angle (I.34, sides, angles and halves)

@solver("parallelograms_two_sides_and_angle")
def parallelograms_sas(params):
    a, d, th = params["AB"], params["AD"], math.radians(params["angle_A_deg"])
    one = lambda n: [(n[0], (0, 0)), (n[1], (a, 0)), (n[2], (a + d * math.cos(th), d * math.sin(th))),
                     (n[3], (d * math.cos(th), d * math.sin(th)))]
    g = place(one("ABCD"), params["turn1_deg"], cx=0.28)
    g.update(place(one("EFGH"), params["turn2_deg"], cx=0.72))
    g.update(segs("AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=["pg", P.fig_name("pg", "EFGH")],
             h3=eq([seg("A", "B")], [seg("E", "F")]), h4=eq([seg("A", "D")], [seg("E", "H")]),
             h5=eq([ang("D", "A", "B")], [ang("H", "E", "F")]))
    t, (A, B, C, D, Ee, F, G, H) = setup(g, *"ABCDEFGH")
    k1 = t.step("I.34", [t.g("h1")], "the opposite sides and angles of the parallelogram ABCD are equal, and the diameter BD bisects it")
    k2 = t.step("I.34", [t.g("h2")], "the opposite sides and angles of the parallelogram EFGH are equal, and the diameter FH bisects it")
    # the sides
    x = t.step("ax.trans", [pick(k1, eq([seg("A", "D")], [seg("B", "C")])), t.g("h4")], "BC equals AD, which equals EH")
    sBC = t.step("ax.trans", [x, pick(k2, eq([seg("E", "H")], [seg("F", "G")]))], "and EH equals FG: BC equals FG")
    x = t.step("ax.trans", [pick(k1, eq([seg("A", "B")], [seg("C", "D")])), t.g("h3")], "CD equals AB, which equals EF")
    sCD = t.step("ax.trans", [x, pick(k2, eq([seg("E", "F")], [seg("G", "H")]))], "and EF equals GH: CD equals GH")
    # the angles opposite the given angles
    x = t.step("ax.trans", [pick(k1, eq([ang("D", "A", "B")], [ang("B", "C", "D")])), t.g("h5")],
               "the angle BCD equals DAB, which equals HEF")
    aC = t.step("ax.trans", [x, pick(k2, eq([ang("H", "E", "F")], [ang("F", "G", "H")]))], "and HEF equals FGH: BCD equals FGH")
    # the angles at B and F, from the interior angles on the parallels
    p1 = t.step("def.parallelogram", [t.g("h1")], "AD is parallel to BC", result=P.par("AD", "BC"))
    p2 = t.step("def.parallelogram", [t.g("h2")], "EH is parallel to FG", result=P.par("EH", "FG"))
    i1 = t.step("I.29.int", [p1, A, D, B, C, A, B], "AB falls on the parallels AD and BC: the angles DAB and ABC together equal two right angles")
    i2 = t.step("I.29.int", [p2, Ee, H, F, G, Ee, F], "EF falls on the parallels EH and FG: the angles HEF and EFG together equal two right angles")
    x = t.step("ax.trans", [i1, i2], "both equal two right angles")
    x = t.step("ax.subst", [x, t.g("h5")], "put the angle HEF for its equal DAB", out=ang("D", "A", "B"))
    aB = t.step("ax.cancel", [x], "take the angle HEF from both: the angles ABC and EFG are equal")
    x = t.step("ax.trans", [pick(k1, eq([ang("A", "B", "C")], [ang("C", "D", "A")])), aB], "the angle CDA equals ABC, which equals EFG")
    aD = t.step("ax.trans", [x, pick(k2, eq([ang("E", "F", "G")], [ang("G", "H", "E")]))], "and EFG equals GHE: CDA equals GHE")
    # the areas
    t.step("g.join", [B, D], "join the diameter BD")
    t.step("g.join", [F, H], "join the diameter FH")
    e = t.step("I.4", [t.g("h3"), t.g("h4"), t.g("h5")],
               "the triangles ABD and EFH have AB, AD equal to EF, EH and the included angles equal: the triangles are equal")
    q1 = t.step("fig.area_split", [A, B, C, D, B, D], "the diameter BD divides ABCD into the triangles ABD and BCD")
    q2 = t.step("fig.area_split", [Ee, F, G, H, F, H], "the diameter FH divides EFGH into the triangles EFH and FGH")
    q1 = t.step("ax.subst", [q1, pick(k1, eq([tri("A", "B", "D")], [tri("B", "C", "D")]))],
                "the triangle BCD equals ABD: ABCD is twice the triangle ABD", out=tri("B", "C", "D"))
    q2 = t.step("ax.subst", [q2, pick(k2, eq([tri("E", "F", "H")], [tri("F", "G", "H")]))],
                "the triangle FGH equals EFH: EFGH is twice the triangle EFH", out=tri("F", "G", "H"))
    d = t.step("ax.doubles", [pick(e, eq([tri("A", "B", "D")], [tri("E", "F", "H")]))],
               "doubles of equals: twice the triangle ABD equals twice the triangle EFH")
    q1 = t.step("ax.trans", [q1, d], "so ABCD is twice the triangle EFH")
    q = t.step("ax.trans", [q1, q2], "and so is EFGH: the parallelograms ABCD and EFGH are equal")
    t.step("g.state", [sBC, sCD, aB, aC, aD, q],
           "the remaining sides, the remaining angles and the areas are equal: the parallelograms are equal in every respect")
    return g, [("opposite_parts_and_halves", t)]
