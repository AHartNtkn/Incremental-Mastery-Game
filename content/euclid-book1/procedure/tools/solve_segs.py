"""Group "segs": full traces for witnesses of choice-at-a-step units (pick
keys) on straight lines, circles and arcs (note 134 C2-C3; note 54 C1-C3):
I.33, ax.add, ax.cancel and ax.doubles read for equal straight lines, III
Defs. 4 and 5 read for the perpendiculars, IV Def. 6 read for a corner, and
III Def. 1 applied to arcs. solve.py runs this file in its own namespace, so
solver, P, Trace, pt, setup, segs, place, pick, the term helpers and the
circle group's helpers (_circ_*) are its own."""


def _segs_meet(p, u, q, w):
    """Where the straight line through p along u meets the one through q along w."""
    den = u[0] * w[1] - u[1] * w[0]
    s_ = ((q[0] - p[0]) * w[1] - (q[1] - p[1]) * w[0]) / den
    return (p[0] + s_ * u[0], p[1] + s_ * u[1])


# ---------------------------------------------------------------- parallels_through_outer_point (I.33)

@solver("parallels_through_outer_point")
def parallels_through_outer_point(params):
    ab, a_deg, b_deg = params["AB"], params["angle_A_deg"], params["angle_B_deg"]
    cg, g_deg, turn = params["CG"], params["CG_deg"], params["turn_deg"]
    a, b = math.radians(a_deg), math.radians(b_deg)
    A0, B0 = (0.0, 0.0), (ab, 0.0)
    C0 = _segs_meet(A0, (math.cos(a), math.sin(a)), B0, (-math.cos(b), math.sin(b)))
    v = (cg * math.cos(math.radians(g_deg)), cg * math.sin(math.radians(g_deg)))
    G0 = (C0[0] + v[0], C0[1] + v[1])
    D0, E0 = (A0[0] + v[0], A0[1] + v[1]), (B0[0] + v[0], B0[1] + v[1])
    g = place([("A", A0), ("B", B0), ("C", C0), ("G", G0), ("D", D0), ("E", E0)], turn)
    g.update(segs("AB", "BC", "CA", "CG", "GD", "GE", "AD", "BE"))
    g.update(h1=P.par("GD", "CA"), h2=P.par("GE", "CB"), h3=P.par("AD", "CG"), h4=P.par("BE", "CG"),
             goal=eq([seg("D", "E")], [seg("A", "B")]))
    t, (A, B, C, G, D, Ee) = setup(g, "A", "B", "C", "G", "D", "E")
    t.step("g.join", [D, Ee], "join DE")
    p1 = t.step("def.parallelogram_from", [A, D, G, C, t.g("h3"), t.g("h1")],
                "AD is parallel to CG and DG to CA: ADGC has its opposite sides parallel, so it is a parallelogram")
    k1 = t.step("I.34", [p1], "the opposite sides of the parallelogram ADGC are equal")
    p2 = t.step("def.parallelogram_from", [B, Ee, G, C, t.g("h4"), t.g("h2")],
                "BE is parallel to CG and EG to CB: BEGC has its opposite sides parallel, so it is a parallelogram")
    k2 = t.step("I.34", [p2], "the opposite sides of the parallelogram BEGC are equal")
    e1 = t.step("ax.trans", [pick(k1, eq([seg("A", "D")], [seg("C", "G")])), pick(k2, eq([seg("B", "E")], [seg("C", "G")]))],
                "AD and BE both equal CG, so AD equals BE")
    p3 = t.step("I.30", [t.g("h3"), t.g("h4")], "AD and BE are both parallel to CG, so AD is parallel to BE")
    t.step("I.33", [e1, p3, A, D, B, Ee],
           "AD and BE are equal and parallel, and AB, DE join their ends towards the same parts: so DE equals AB")
    return g, [("equal_and_parallel", t)]


# ---------------------------------------------------------------- half_sum_from_the_middle (ax.add)

@solver("half_sum_from_the_middle")
def half_sum_from_the_middle(params):
    ab, bc, turn = params["AB"], params["BC"], params["turn_deg"]
    g = place([("A", (0.0, 0.0)), ("O", (ab / 2, 0.0)), ("B", (ab, 0.0)), ("C", (ab + bc, 0.0))], turn)
    g.update(segs("AC"))
    g.update(h1=eq([seg("A", "O")], [seg("O", "B")]),
             goal=eq([seg("A", "C"), seg("B", "C")], [seg("O", "C"), seg("O", "C")]))
    t, (A, O, B, C) = setup(g, "A", "O", "B", "C")
    s1 = t.step("fig.seg_sum", [A, O, C], "O is on AC: AC is AO and OC together")
    s2 = t.step("fig.seg_sum", [O, B, C], "B is on OC: OC is OB and BC together")
    s3 = t.step("ax.add", [s1, s2], "to the equals AC and AO, OC add the equals OB, BC and OC: AC, OB, BC together equal AO and twice OC",
                side=[seg("A", "C"), seg("O", "B"), seg("B", "C")])
    t.step("ax.subtract", [s3, t.g("h1")], "take away the equals OB and AO: AC and BC together are twice OC, so OC is half the sum of AC and BC",
           result=eq([seg("A", "C"), seg("B", "C")], [seg("O", "C"), seg("O", "C")]))
    return g, [("add_and_take_away", t)]


# ---------------------------------------------------------------- equally_distant_chords_equal (def.III.4, ax.doubles)

@solver("equally_distant_chords_equal")
def equally_distant_chords_equal(params):
    r, gap, turn = params["OA"], params["gap"], params["turn_deg"]
    O0, P0 = (0, 0), (2 * r + gap, 0)
    a1, a2 = 200.0, 120.0
    th = 2 * math.degrees(math.asin(min(0.95, params["AB"] / (2 * r))))
    g = place([("O", O0), ("A", _circ_polar(O0, r, a1)), ("B", _circ_polar(O0, r, a1 + th)),
               ("P", P0), ("C", _circ_polar(P0, r, a2)), ("D", _circ_polar(P0, r, a2 + th))], turn)
    g["B"] = dict(g["B"], on=[_circ_circle_obj("O", "A")])
    g["D"] = dict(g["D"], on=[_circ_circle_obj("P", "C")])
    g.update(segs("AB", "CD"))
    g.update(k1=_circ_circle_obj("O", "A"), k2=_circ_circle_obj("P", "C"),
             h1=eq(["c:OA"], ["c:PC"]), h2=["eqdist", "OAB", "PCD"])
    t, (O, A, B, Pp, C, D) = setup(g, "O", "A", "B", "P", "C", "D")
    E = t.tool("c.I12", [O, A, B], "E", "from the centre O draw OE perpendicular to AB")
    F = t.tool("c.I12", [Pp, C, D], "F", "from the centre P draw PF perpendicular to CD")
    for x, y in ((O, E), (O, A), (O, B), (Pp, F), (Pp, C), (Pp, D)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    R_ = {"O": O, "A": A, "B": B, "P": Pp, "C": C, "D": D, "E": E, "F": F}
    rE, rF = pick(E, eq([ang("O", "E", "A")], ["R"])), pick(F, eq([ang("P", "F", "C")], ["R"]))
    hE, q1 = _circ_half_chord(t, R_, t.g("k1"), "O", "A", "B", E, rE, "E")
    hF, q2 = _circ_half_chord(t, R_, t.g("k2"), "P", "C", "D", F, rF, "F")
    d = t.step("def.III.4", [t.g("h2"), rE, rF, O, E, A, B, Pp, F, C, D],
               "AB and CD are equally distant from the centres: the perpendiculars OE, PF on them from the centres are equal (III Def. 4)")
    rr = t.step("def.III.1", [t.g("h1")], "the circles are equal, so their radii OA and PC are equal (III Def. 1)")
    sq1 = t.step("lem.sq_of_equal", [rr], "OA equals PC, so the squares on them are equal")
    s4 = t.step("ax.trans", [q1, sq1], "so the square on PC equals the squares on OE and EA")
    s4 = t.step("ax.trans", [s4, q2], "so the squares on OE, EA together equal the squares on PF, FC together")
    sq2 = t.step("lem.sq_of_equal", [d], "OE equals PF, so the squares on them are equal")
    s5 = t.step("ax.subtract", [s4, sq2], "take the equal squares on OE and PF away: the squares on EA and FC are equal")
    eAC = t.step("lem.equal_squares", [s5], "equal squares stand on equal straight lines: AE equals CF")
    dbl = t.step("ax.doubles", [eAC], "doubles of equals are equal: twice AE equals twice CF")
    s1 = t.step("fig.seg_sum", [A, E, B], "E is on AB: AB is AE and EB together")
    s1 = t.step("ax.subst", [s1, hE], "EB equals AE: so AB is twice AE", out=seg("B", "E"))
    s2 = t.step("fig.seg_sum", [C, F, D], "F is on CD: CD is CF and FD together")
    s2 = t.step("ax.subst", [s2, hF], "FD equals CF: so CD is twice CF", out=seg("D", "F"))
    s3 = t.step("ax.trans", [s1, dbl], "AB is twice AE, and twice AE is twice CF: so AB is twice CF")
    t.step("ax.trans", [s3, s2], "and CD is twice CF: so AB equals CD")
    return g, [("perpendiculars_from_the_centres", t)]


# ---------------------------------------------------------------- nearer_chord_greater (def.III.5)

@solver("nearer_chord_greater")
def nearer_chord_greater(params):
    r, ab, cd, turn = params["OA"], params["AB"], params["CD"], params["turn_deg"]
    O0 = (0, 0)
    tA = 2 * math.degrees(math.asin(ab / (2 * r)))
    tC = 2 * math.degrees(math.asin(cd / (2 * r)))
    g = place([("O", O0), ("A", _circ_polar(O0, r, 200)), ("B", _circ_polar(O0, r, 200 + tA)),
               ("C", _circ_polar(O0, r, 30)), ("D", _circ_polar(O0, r, 30 + tC))], turn)
    for x in "BCD":
        g[x] = dict(g[x], on=[_circ_circle_obj("O", "A")])
    g.update(segs("AB", "CD"))
    g.update(k=_circ_circle_obj("O", "A"), h1=["farther", "OCD", "OAB"])
    t, (O, A, B, C, D) = setup(g, "O", "A", "B", "C", "D")
    k = t.g("k")
    E = t.tool("c.I12", [O, A, B], "E", "from the centre O draw OE perpendicular to AB")
    F = t.tool("c.I12", [O, C, D], "F", "from the centre O draw OF perpendicular to CD")
    for x, y in ((O, E), (O, A), (O, B), (O, F), (O, C), (O, D)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    R_ = {"O": O, "A": A, "B": B, "C": C, "D": D, "E": E, "F": F}
    rE, rF = pick(E, eq([ang("O", "E", "A")], ["R"])), pick(F, eq([ang("O", "F", "C")], ["R"]))
    hE, q1 = _circ_half_chord(t, R_, k, "O", "A", "B", E, rE, "E")
    # OC is a radius: the half chord CF by the same steps, read from C
    rFD = _right_transfer(t, R_, "F", "C", "O", "D", "O", rF)
    q2 = t.step("I.47", [rF], "the triangle OFC is right-angled at F: the square on OC equals the squares on OF and FC")
    q3 = t.step("I.47", [rFD], "the triangle OFD is right-angled at F: the square on OD equals the squares on OF and FD")
    rC = t.step("def.circle", [k, O, A, C], "C is on the circle: OC equals OA")
    rD = t.step("def.circle", [k, O, A, D], "D is on the circle: OD equals OA")
    eCD = t.step("ax.trans", [rC, rD], "OC and OD both equal OA: they are equal")
    s = t.step("lem.sq_of_equal", [eCD], "so the squares on OC and OD are equal")
    s = t.step("ax.trans", [q2, s], "so the square on OD equals the squares on OF and FC")
    s = t.step("ax.trans", [s, q3], "and the squares on OF, FC together equal the squares on OF, FD together")
    s = t.step("ax.cancel", [s], "take the square on OF from both: the squares on FC and FD are equal")
    hF = t.step("lem.equal_squares", [s], "equal squares stand on equal straight lines: CF equals FD")
    # the perpendiculars, then their squares
    gOF = t.step("def.III.5", [t.g("h1"), rE, rF, O, E, A, B, O, F, C, D],
                 "CD is farther from the centre than AB: the perpendicular OF on CD is greater than the perpendicular OE on AB (III Def. 5)")
    sqO = t.step("lem.sq_greater", [gOF], "the greater straight line has the greater square: the square on OF is greater than the square on OE")
    sq1 = t.step("lem.sq_of_equal", [rC], "OC equals OA, so the squares on them are equal")
    s4 = t.step("ax.trans", [q1, sq1], "so the square on OC equals the squares on OE and EA")
    s4 = t.step("ax.trans", [s4, q2], "so the squares on OE, EA together equal the squares on OF, FC together")
    cF = t.step("ax.common", [C, F], "CF is common")
    sF = t.step("lem.sq_of_equal", [cF], "so the square on CF is the square on CF")
    s5 = t.step("ax.add_unequal", [sqO, sF], "add the square on CF to both: the squares on OF, CF together are greater than the squares on OE, CF together")
    s6 = t.step("ax.subst", [s5, s4], "the squares on OF, FC together equal the squares on OE, EA together: so the squares on OE, EA together are greater than the squares on OE, CF together",
                result=gt([P.sq("A", "E"), P.sq("E", "O")], [P.sq("C", "F"), P.sq("E", "O")]))
    s7 = t.step("ax.cancel", [s6], "take the square on OE from both: the square on AE is greater than the square on CF")
    gAC = t.step("lem.sq_greater", [s7], "the greater square stands on the greater straight line: AE is greater than CF")
    # AB, CD are the doubles of AE, CF
    s8 = t.step("ax.add_unequal", [gAC, gAC], "add the greater AE to the greater: twice AE is greater than twice CF")
    s1 = t.step("fig.seg_sum", [A, E, B], "E is on AB: AB is AE and EB together")
    s1 = t.step("ax.subst", [s1, hE], "EB equals AE: so AB is twice AE", out=seg("B", "E"))
    s2 = t.step("fig.seg_sum", [C, F, D], "F is on CD: CD is CF and FD together")
    s2 = t.step("ax.subst", [s2, hF], "FD equals CF: so CD is twice CF", out=seg("D", "F"))
    s9 = t.step("ax.subst", [s8, s1], "twice AE is AB: so AB is greater than twice CF", result=gt([seg("A", "B")], [seg("C", "F"), seg("C", "F")]))
    t.step("ax.subst", [s9, s2], "and twice CF is CD: so AB, the chord nearer the centre, is greater than CD",
           result=gt([seg("A", "B")], [seg("C", "D")]))
    return g, [("perpendiculars_from_the_centre", t)]


# ---------------------------------------------------------------- point_on_diameter_greatest_least (ax.cancel)

@solver("point_on_diameter_greatest_least")
def point_on_diameter_greatest_least(params):
    r, ef, g_deg, turn = params["EA"], params["EF"], params["G_deg"], params["turn_deg"]
    E0 = (0, 0)
    g = place([("E", E0), ("A", (-r, 0)), ("F", (ef, 0)), ("D", (r, 0)), ("G", _circ_polar(E0, r, g_deg))], turn)
    for x in "DG":
        g[x] = dict(g[x], on=[_circ_circle_obj("E", "A")])
    g.update(segs("AD"))
    g.update(k=_circ_circle_obj("E", "A"),
             goal=[gt([seg("F", "A")], [seg("F", "G")]), gt([seg("F", "G")], [seg("F", "D")])])
    t, (E, A, F, D, G) = setup(g, "E", "A", "F", "D", "G")
    k = t.g("k")
    t.step("g.join", [F, G], "join FG")
    t.step("g.join", [E, G], "join EG")
    rG = t.step("def.circle", [k, E, A, G], "G is on the circle with centre E: EG equals EA")
    # the greatest
    a1 = t.step("I.20", [F, E, G], "in the triangle FEG the sides FE, EG together are greater than FG")
    a2 = t.step("ax.subst", [a1, rG], "EG equals EA: so FE, EA together are greater than FG", out=seg("E", "G"))
    a3 = t.step("fig.seg_sum", [F, E, A], "E is on FA: FA is FE and EA together")
    big = t.step("ax.subst", [a2, a3], "FE and EA together are FA: so FA is greater than FG",
                 result=gt([seg("A", "F")], [seg("F", "G")]))
    # the least
    rD = t.step("def.circle", [k, E, A, D], "D is on the circle with centre E: ED equals EA")
    b1 = t.step("I.20", [E, F, G], "in the triangle EFG the sides EF, FG together are greater than EG")
    b2 = t.step("ax.subst", [b1, rG], "EG equals EA: so EF, FG together are greater than EA", out=seg("E", "G"))
    b3 = t.step("ax.subst", [b2, rD], "and EA equals ED: so EF, FG together are greater than ED", out=seg("A", "E"))
    b4 = t.step("fig.seg_sum", [E, F, D], "F is on ED: ED is EF and FD together")
    b5 = t.step("ax.subst", [b3, b4], "so EF, FG together are greater than EF, FD together", out=seg("D", "E"))
    least = t.step("ax.cancel", [b5], "take away the common EF: FG is greater than FD")
    t.step("g.state", [big, least], "so FA, through the centre, is the greatest of the lines from F to the circumference, and FD, the rest of the diameter, the least")
    return g, [("I.20_twice", t)]


# ---------------------------------------------------------------- perpendicular_at_middle_through_centre (def.IV.6)

@solver("perpendicular_at_middle_through_centre")
def perpendicular_at_middle_through_centre(params):
    r, b_deg, c_deg, turn = params["OA"], params["B_deg"], params["C_deg"], params["turn_deg"]
    O0 = (0, 0)
    B0, C0 = _circ_polar(O0, r, b_deg), _circ_polar(O0, r, c_deg)
    g = place([("O", O0), ("A", _circ_polar(O0, r, 90)), ("B", B0), ("C", C0),
               ("D", ((B0[0] + C0[0]) / 2, (B0[1] + C0[1]) / 2))], turn)
    g.update(segs("AB", "BC", "CA"))
    g.update(k=_circ_circle_obj("O", "A"), h1=["circle_about", "OA", "ABC"], h2=eq([seg("B", "D")], [seg("D", "C")]),
             goal=eq([ang("B", "D", "O")], ["R"]))
    t, (O, A, B, C, D) = setup(g, "O", "A", "B", "C", "D")
    k, h1 = t.g("k"), t.g("h1")
    for x in (A, B, C, D):
        t.step("g.join", [O, x], f"join O{x.value['pt']}")
    oB = t.step("def.IV.6", [h1, B], "the circle is described about the triangle ABC, so it passes through its angle B (IV Def. 6)")
    rB = t.step("def.circle", [k, O, A, B, oB], "B is on the circle with centre O: OB equals OA")
    oC = t.step("def.IV.6", [h1, C], "and it passes through the angle C")
    rC = t.step("def.circle", [k, O, A, C, oC], "C is on the circle: OC equals OA")
    e = t.step("ax.trans", [rB, rC], "OB and OC both equal OA: they are equal")
    c = t.step("ax.common", [O, D], "OD is common to the triangles OBD and OCD")
    s = t.step("I.8", [t.g("h2"), c, e], "BD, DO equal CD, DO, and the bases OB, OC are equal: the angles BDO and CDO are equal")
    t.step("def.right", [s, B, D, C, O], "OD stands on BC making the adjacent angles equal: each is a right angle, so OD is the perpendicular to BC at its middle point D, and it passes through the centre O")
    return g, [("I.8", t)]


# ---------------------------------------------------------------- equal_chords_at_a_third_trisect (def.III.1.arc)

@solver("equal_chords_at_a_third_trisect")
def equal_chords_at_a_third_trisect(params):
    r, turn = params["OA"], params["turn_deg"]
    O0 = (0, 0)
    g = place([("O", O0), ("A", _circ_polar(O0, r, 180)), ("B", _circ_polar(O0, r, 60)),
               ("C", _circ_polar(O0, r, 300)), ("D", _circ_polar(O0, r, 0))], turn)
    for x in "BCD":
        g[x] = dict(g[x], on=[_circ_circle_obj("O", "A")])
    g.update(segs("AB", "AC", "AD"))
    third = lambda x: eq([x, x, x], ["R"])
    g.update(k=_circ_circle_obj("O", "A"), h1=eq([seg("A", "B")], [seg("A", "C")]),
             h2=third(ang("B", "A", "D")), h3=third(ang("C", "A", "D")))
    t, (O, A, B, C, D) = setup(g, "O", "A", "B", "C", "D")
    k = t.g("k")
    m = t.coords
    for x, y in ((B, C), (O, B), (O, C)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    # the triangle ABC is equilateral
    s1 = t.step("fig.ang_sum", [B, A, C, D], "AD falls within the angle BAC: the angle BAC is the angles BAD, DAC together")
    s2 = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together equal two right angles")
    s3 = t.step("ax.subst", [s2, s1], "so the angles ABC, ACB, BAD, DAC together equal two right angles", out=ang("B", "A", "C"))
    s4 = t.step("I.5", [t.g("h1")], "AB equals AC, so the angles ABC and ACB at the base are equal")
    s5 = t.step("ax.subst", [s3, s4], "so twice the angle ABC and the angles BAD, DAC together equal two right angles", out=ang("A", "C", "B"))
    s6 = t.step("ax.add", [t.g("h2"), t.g("h3")], "the angles BAD and DAC are each a third of a right angle: three times each together are two right angles",
                side=["R", "R"])
    s7 = t.step("ax.trans", [s5, s6], "so twice the angle ABC and the angles BAD, DAC together equal three times BAD and three times DAC")
    s8 = t.step("ax.cancel", [s7], "take away the angles BAD and DAC: twice the angle ABC equals twice the angles BAD, DAC together")
    s9 = t.step("ax.halves", [s8], "halves of equals are equal: the angle ABC equals the angles BAD, DAC together")
    s10 = t.step("ax.trans", [s9, s1], "and those are the angle BAC: the angle ABC equals the angle BAC")
    s11 = t.step("I.6", [s10], "the angles ABC and BAC of the triangle ABC are equal, so the sides opposite them, AC and BC, are equal")
    eAB_BC = t.step("ax.trans", [t.g("h1"), s11], "AB equals AC and AC equals BC: AB equals BC")
    eBC_CA = s11
    # the angles at the centre
    rB = t.step("def.circle", [k, O, A, B], "B is on the circle with centre O: OB equals OA")
    rC = t.step("def.circle", [k, O, A, C], "C is on the circle: OC equals OA")
    eBC = t.step("ax.trans", [rB, rC], "OB and OC both equal OA: they are equal")
    a1 = t.step("I.8", [rB, eBC, eAB_BC], "OA, OB equal OB, OC, and the bases AB, BC are equal: the angles AOB and BOC are equal")
    a2 = t.step("I.8", [eBC, rC, eBC_CA], "OB, OC equal OC, OA, and the bases BC, CA are equal: the angles BOC and COA are equal")
    # the arcs
    X = t.step("g.point", [k, O, A], "take any point X on the arc AB that does not contain C", result=pt("X", *_circ_polar(m["O"], r, 120 + turn)),
               free="any point of the arc: the same argument")
    Z = t.step("g.point", [k, O, A], "take any point Z on the arc CA that does not contain B", result=pt("Z", *_circ_polar(m["O"], r, 240 + turn)),
               free="any point of the arc: the same argument")
    u1 = t.step("def.III.1.arc", [k, O, k, O, a1, A, X, B, B, D, C],
                "apply the circle to itself so that the angle AOB falls on the equal angle BOC: the arms coincide and so do the arcs: the arc AXB equals the arc BDC")
    u2 = t.step("def.III.1.arc", [k, O, k, O, a2, B, D, C, C, Z, A],
                "and the angle BOC equals the angle COA: the arc BDC equals the arc CZA")
    t.step("g.state", [u1, u2], "the three arcs AB, BC, CA are equal: A, B and C trisect the circumference")
    return g, [("equilateral_triangle", t)]


# ---------------------------------------------------------------- greater_arc_greater_chord (def.III.1.arc, ax.trichotomy)

@solver("greater_arc_greater_chord")
def greater_arc_greater_chord(params):
    r, bc, ef, turn = params["OA"], params["BC_deg"], params["EF_deg"], params["turn_deg"]
    O0 = (0, 0)

    def ring(a_bc, a_ef, rr=0.3):
        """The circle's points: the arc BXC from 60° and the arc EYF from 220°."""
        return [("O", O0), ("A", _circ_polar(O0, rr, 0)),
              ("B", _circ_polar(O0, rr, 60)), ("X", _circ_polar(O0, rr, 60 + a_bc / 2)), ("C", _circ_polar(O0, rr, 60 + a_bc)),
              ("E", _circ_polar(O0, rr, 220)), ("Y", _circ_polar(O0, rr, 220 + a_ef / 2)), ("F", _circ_polar(O0, rr, 220 + a_ef))]

    g = place(ring(bc, ef, rr=r), turn)
    for x in "BXCEYF":
        g[x] = dict(g[x], on=[_circ_circle_obj("O", "A")])
    g.update(segs("BC", "EF"))
    arc_b, arc_e = "u:OA" + P.seg_name("B", "X", "C"), "u:OA" + P.seg_name("E", "Y", "F")
    g.update(k=_circ_circle_obj("O", "A"), h1=gt([arc_b], [arc_e]), goal=gt([seg("B", "C")], [seg("E", "F")]))
    t, (O, A, B, X, C, E, Y, F) = setup(g, "O", "A", "B", "X", "C", "E", "Y", "F")
    k = t.g("k")
    for p in (A, B, C, E, F):
        t.step("g.join", [O, p], f"join O{p.value['pt']}")
    rad = {p.value["pt"]: t.step("def.circle", [k, O, A, p], f"{p.value['pt']} is on the circle: O{p.value['pt']} equals OA") for p in (B, C, E, F)}
    e1 = t.step("ax.trans", [rad["B"], rad["E"]], "OB and OE both equal OA: they are equal")
    e2 = t.step("ax.trans", [rad["C"], rad["F"]], "OC and OF both equal OA: they are equal")

    def figure(a_bc, a_ef):
        # the supposed figure: the same lettering, the chords drawn as supposed
        f = {n: pt(n, 0.5 + x, 0.5 + y) for n, (x, y) in ring(a_bc, a_ef)}
        kk = _circ_circle_obj("O", "A")
        for x in "BXCEYF":
            f[x] = dict(f[x], on=[kk])
        f["k"] = kk
        return f

    def equal(sub, s_, args):
        k_, O_, B_, X_, C_, E_, Y_, F_ = (sub.g(x) for x in ("k", "O", "B", "X", "C", "E", "Y", "F"))
        a = sub.step("I.8", [args[0], args[1], s_],
                     "then the triangles BOC, EOF would have the three sides equal: the angle BOC would equal the angle EOF")
        u = sub.step("def.III.1.arc", [k_, O_, k_, O_, a, B_, X_, C_, E_, Y_, F_],
                     "apply the circle to itself so that the angle EOF falls on the angle BOC: the arc EYF would coincide with the arc BXC, and be equal to it")
        sub.step("ax.absurd", [u, args[2]], "but the arc BXC is greater than the arc EYF: impossible")

    def less(sub, s_, args):
        k_, O_, B_, X_, C_, E_, Y_, F_ = (sub.g(x) for x in ("k", "O", "B", "X", "C", "E", "Y", "F"))
        a = sub.step("I.25", [args[0], args[1], s_],
                     "then the triangles EOF, BOC would have OE, OF equal to OB, OC, and the base EF greater than the base BC: the angle EOF would be greater than the angle BOC")
        u = sub.step("def.III.1.arc", [k_, O_, k_, O_, a, E_, Y_, F_, B_, X_, C_],
                     "apply the circle to itself so that the angle BOC falls on the angle EOF: the arc BXC would fall on a part of the arc EYF, and be less than it")
        sub.step("ax.absurd", [u, args[2]], "but the arc BXC is greater than the arc EYF: impossible")

    h1 = t.g("h1")
    n1 = t.suppose(eq([seg("B", "C")], [seg("E", "F")]), figure(80, 80), [e1, e2, h1],
                   "suppose BC were equal to EF", equal)
    n2 = t.suppose(gt([seg("E", "F")], [seg("B", "C")]), figure(50, 110), [e1, e2, h1],
                   "suppose BC were less than EF", less)
    t.step("ax.trichotomy", [n1, n2], "BC is neither equal to EF nor less than it: BC is greater than EF")
    return g, [("not_equal_not_less", t)]


# ---------------------------------------------------------------- circumcentre_on_circle_about_vertex (def.circle reading "on")

def _segs_circumcentre(p, q, r):
    """The centre of the circle through p, q, r."""
    ax_, ay = p
    bx, by = q
    cx, cy = r
    d = 2 * (ax_ * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    s = lambda u: u[0] ** 2 + u[1] ** 2
    return ((s(p) * (by - cy) + s(q) * (cy - ay) + s(r) * (ay - by)) / d,
            (s(p) * (cx - bx) + s(q) * (ax_ - cx) + s(r) * (bx - ax_)) / d)


def _segs_base_angle(t, h, k, P_, O_, X, Y):
    """In the triangle OXY with the circle (centre P) described about it: the
    angle XOY and the angle PXY together equal a right angle. Returns that
    step and the step stating the angles PXY, PYX equal."""
    p, o, x, y = (z.value["pt"] for z in (P_, O_, X, Y))
    for z in (O_, X, Y):
        t.step("g.join", [P_, z], f"join {p}{z.value['pt']}")
    oX = t.step("def.IV.6", [h, X], f"the circle is described about the triangle {o}{x}{y}, so it passes through its angle {x} (IV Def. 6)")
    rX = t.step("def.circle", [k, P_, O_, X, oX], f"{x} is on the circle with centre {p}: {p}{x} equals {p}{o}")
    oY = t.step("def.IV.6", [h, Y], f"and it passes through the angle {y}")
    rY = t.step("def.circle", [k, P_, O_, Y, oY], f"{y} is on the circle: {p}{y} equals {p}{o}")
    eXY = t.step("ax.trans", [rX, rY], f"{p}{x} and {p}{y} both equal {p}{o}: they are equal")
    i1 = t.step("I.5", [rX], f"{p}{x} equals {p}{o}: the angles {p}{x}{o}, {p}{o}{x} at the base of the triangle {p}{x}{o} are equal")
    i2 = t.step("I.5", [rY], f"{p}{y} equals {p}{o}: the angles {p}{y}{o}, {p}{o}{y} are equal")
    i3 = t.step("I.5", [eXY], f"{p}{x} equals {p}{y}: the angles {p}{x}{y}, {p}{y}{x} are equal")
    s1 = t.step("fig.ang_sum", [X, O_, Y, P_], f"{p} is within the angle {x}{o}{y}: it is the angles {x}{o}{p}, {p}{o}{y} together")
    s2 = t.step("fig.ang_sum", [O_, X, Y, P_], f"{p} is within the angle {o}{x}{y}: it is the angles {o}{x}{p}, {p}{x}{y} together")
    s3 = t.step("fig.ang_sum", [O_, Y, X, P_], f"{p} is within the angle {o}{y}{x}: it is the angles {o}{y}{p}, {p}{y}{x} together")
    u = t.step("I.32.sum", [O_, X, Y], f"the three angles of the triangle {o}{x}{y} together equal two right angles")
    u = t.step("ax.subst", [u, s1], f"the angle at {o} is the angles {x}{o}{p}, {p}{o}{y}", out=ang(x, o, y))
    u = t.step("ax.subst", [u, s2], f"the angle at {x} is the angles {o}{x}{p}, {p}{x}{y}", out=ang(o, x, y))
    u = t.step("ax.subst", [u, s3], f"the angle at {y} is the angles {o}{y}{p}, {p}{y}{x}", out=ang(o, y, x))
    u = t.step("ax.subst", [u, i1], f"the angle {o}{x}{p} equals the angle {x}{o}{p}", out=ang(p, x, o))
    u = t.step("ax.subst", [u, i2], f"the angle {o}{y}{p} equals the angle {p}{o}{y}", out=ang(p, y, o))
    u = t.step("ax.subst", [u, i3], f"the angle {p}{y}{x} equals the angle {p}{x}{y}: twice the angles {x}{o}{p}, {p}{o}{y}, {p}{x}{y} together are two right angles",
               out=ang(p, y, x))
    u = t.step("ax.halves", [u], f"halves of equals: the angles {x}{o}{p}, {p}{o}{y}, {p}{x}{y} together are a right angle")
    u = t.step("ax.subst", [u, s1], f"the angles {x}{o}{p}, {p}{o}{y} are the angle {x}{o}{y}: it and the angle {p}{x}{y} together are a right angle",
               result=eq([ang(x, o, y), ang(p, x, y)], ["R"]))
    return u, i3, rX, oX


@solver("circumcentre_on_circle_about_vertex")
def circumcentre_on_circle_about_vertex(params):
    ab, th, a_deg, c_deg, turn = params["AB"], params["angle_deg"], params["A_deg"], params["C_deg"], params["turn_deg"]
    sn = lambda d: math.sin(math.radians(d))
    # the sides about O by the angles (OA opposite the angle at B, OB opposite the angle at A)
    oa, ob = ab * sn(180 - th - a_deg) / sn(th), ab * sn(a_deg) / sn(th)
    oc, od = ab * sn(180 - th - c_deg) / sn(th), ab * sn(c_deg) / sn(th)
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    A0, B0, C0, D0 = (oa, 0.0), (ob * c, ob * s), (oc, 0.0), (od * c, od * s)
    P0, Q0 = _segs_circumcentre((0, 0), A0, B0), _segs_circumcentre((0, 0), C0, D0)
    g = place([("O", (0.0, 0.0)), ("A", A0), ("B", B0), ("C", C0), ("D", D0), ("P", P0), ("Q", Q0)], turn, cx=0.35, cy=0.4)
    g.update(segs("OC", "OB", "AB", "CD"))
    g.update(kP=_circ_circle_obj("P", "O"), kQ=_circ_circle_obj("Q", "O"),
             h1=eq([seg("A", "B")], [seg("C", "D")]), h2=["circle_about", "PO", "OAB"], h3=["circle_about", "QO", "OCD"],
             goal=["on", "Q", "OP"])
    t, (O, A, B, C, D, Pp, Q) = setup(g, "O", "A", "B", "C", "D", "P", "Q")
    a1, e1, rA, oA = _segs_base_angle(t, t.g("h2"), t.g("kP"), Pp, O, A, B)
    a2, e2, rC, oC = _segs_base_angle(t, t.g("h3"), t.g("kQ"), Q, O, C, D)
    w1 = t.step("fig.same_angle", [A, O, B, C], "C is on OA: the angle COB is the angle AOB")
    w2 = t.step("fig.same_angle", [B, O, C, D], "D is on OB: the angle COD is the angle COB")
    w = t.step("ax.trans", [w1, w2], "so the angle COD is the angle AOB")
    a2 = t.step("ax.subst", [a2, w], "so the angle AOB and the angle QCD together are a right angle", out=ang("C", "O", "D"))
    z = t.step("ax.trans", [a1, a2], "the angle AOB with the angle PAB, and with the angle QCD, makes a right angle")
    z = t.step("ax.cancel", [z], "take away the angle AOB: the angle PAB equals the angle QCD")
    y = t.step("ax.trans", [e1, z], "the angle PBA equals the angle PAB, which equals the angle QCD")
    y = t.step("ax.trans", [y, e2], "and the angle QCD equals the angle QDC: the angle PBA equals the angle QDC")
    k = t.step("I.26", [z, y, t.g("h1"), Pp, A, B, Q, C, D],
               "the triangles PAB, QCD have the angles at A, B equal to the angles at C, D and the sides AB, CD between them equal: they are equal in all respects")
    r = t.step("ax.trans", [rA, pick(k, eq([seg("A", "P")], [seg("C", "Q")]))], "PO equals PA, which equals QC")
    r = t.step("ax.trans", [r, rC], "and QC equals QO: so PO equals QO")
    k0 = t.step("g.circle", [O, Pp], "describe the circle with centre O through P")
    t.step("def.circle", [k0, O, Pp, Q, r], "OQ equals OP: Q is on the circle with centre O through P, wherever the line of given length stands")
    return g, [("base_angles", t)]


# ---------------------------------------------------------------- four_centres_circles_equal (def.III.1 for circles)

def _segs_vertex_right(t, V, X, Y, I_, Xe, Ye, h_in, h_ex):
    """At the vertex V of the triangle (neighbours X, Y): VI bisects the angle
    XVY (h_in: the angle XVI equals IVY) and the straight line Xe V Ye makes
    equal angles with VX and VY (h_ex: the angle XVXe equals YVYe). Returns the
    steps stating the angles IVY, YVYe together, and XVI, XVXe together, equal
    a right angle."""
    v, x, y, i, xe, ye = (z.value["pt"] for z in (V, X, Y, I_, Xe, Ye))
    s = t.step("I.13", [I_, V, Xe, Ye], f"{i}{v} stands on the straight line {xe}{ye}: the angles {i}{v}{xe}, {i}{v}{ye} together equal two right angles")
    a1 = t.step("fig.ang_sum", [Xe, V, I_, X], f"{v}{x} is within the angle {xe}{v}{i}: it is the angles {xe}{v}{x}, {x}{v}{i} together")
    a2 = t.step("fig.ang_sum", [I_, V, Ye, Y], f"{v}{y} is within the angle {i}{v}{ye}: it is the angles {i}{v}{y}, {y}{v}{ye} together")
    s = t.step("ax.subst", [s, a1], f"so the angles {xe}{v}{x}, {x}{v}{i}, {i}{v}{ye} together are two right angles", out=ang(i, v, xe))
    s = t.step("ax.subst", [s, a2], f"and the angles {xe}{v}{x}, {x}{v}{i}, {i}{v}{y}, {y}{v}{ye} together are two right angles", out=ang(i, v, ye))
    s = t.step("ax.subst", [s, h_in], f"the angle {x}{v}{i} equals the angle {i}{v}{y}", out=ang(x, v, i))
    s = t.step("ax.subst", [s, h_ex], f"the angle {x}{v}{xe} equals the angle {y}{v}{ye}: twice the angles {i}{v}{y}, {y}{v}{ye} are two right angles",
               out=ang(x, v, xe))
    rY = t.step("ax.halves", [s], f"halves of equals: the angles {i}{v}{y}, {y}{v}{ye} together are a right angle")
    rX = t.step("ax.subst", [rY, h_in], f"the angle {i}{v}{y} equals the angle {x}{v}{i}", out=ang(i, v, y))
    rX = t.step("ax.subst", [rX, h_ex], f"and the angle {y}{v}{ye} equals the angle {x}{v}{xe}: the angles {x}{v}{i}, {x}{v}{xe} together are a right angle",
                out=ang(y, v, ye))
    return rY, rX


def _segs_to_right(t, u, r, reason):
    """Put a right angle for the two angles that r says together make one
    (r: the two angles equal R), in whichever side of u holds them."""
    f, rf = P.one_fact(u.value), P.one_fact(r.value)
    pair = rf[1] if rf[2] == ["R"] else rf[2]
    lhs, rhs = list(f[1]), list(f[2])
    if all(x in lhs for x in pair):
        side_, other = lhs, rhs
    else:
        side_, other = rhs, lhs
    for x in pair:
        side_.remove(x)
    return t.step("ax.subst", [u, r], reason, result=eq(side_ + ["R"], other))


def _segs_opposite(t, I_, Z, V1, V2, Z1, Z2, r1, r2):
    """The in-centre I, the escribed centre Z beyond the side V1V2, r1 and r2
    the right angles at V1 and V2 (the angles I V1 V2, V2 V1 Z together, and
    I V2 V1, V1 V2 Z together); Z1 is on V1 I produced and on Z V2 produced,
    Z2 on V2 I produced and on Z V1 produced. Returns the step stating the
    angles Z1 I Z2 and Z1 Z Z2 together equal two right angles."""
    i, z, v1, v2, z1, z2 = (q.value["pt"] for q in (I_, Z, V1, V2, Z1, Z2))
    u1 = t.step("I.32.sum", [I_, V1, V2], f"the three angles of the triangle {i}{v1}{v2} together equal two right angles")
    u2 = t.step("I.32.sum", [Z, V1, V2], f"the three angles of the triangle {z}{v1}{v2} together equal two right angles")
    u = t.step("ax.add", [u1, u2], f"so the angles of the two triangles {i}{v1}{v2}, {z}{v1}{v2} together equal four right angles",
               side=["R", "R", "R", "R"])
    u = _segs_to_right(t, u, r1, f"the angles {i}{v1}{v2}, {v2}{v1}{z} together are a right angle")
    u = _segs_to_right(t, u, r2, f"and the angles {i}{v2}{v1}, {v1}{v2}{z} together are a right angle")
    u = t.step("ax.cancel", [u], f"take two right angles from both: the angles {v1}{i}{v2}, {v1}{z}{v2} together equal two right angles")
    w = t.step("I.15", [V1, Z1, V2, Z2, I_], f"{v1}{z1} and {v2}{z2} cut at {i}: the vertical angles {v1}{i}{v2}, {z1}{i}{z2} are equal")
    u = t.step("ax.subst", [u, w], f"so the angles {z1}{i}{z2}, {v1}{z}{v2} together equal two right angles", out=ang(v1, i, v2))
    w1 = t.step("fig.same_angle", [V1, Z, V2, Z2], f"{z2} is on {z}{v1} produced: the angle {v1}{z}{v2} is the angle {z2}{z}{v2}")
    w2 = t.step("fig.same_angle", [V2, Z, Z2, Z1], f"{z1} is on {z}{v2} produced: the angle {v2}{z}{z2} is the angle {z1}{z}{z2}")
    u = t.step("ax.subst", [u, w1], f"so the angles {z1}{i}{z2}, {z2}{z}{v2} together equal two right angles", out=ang(v1, z, v2))
    return t.step("ax.subst", [u, w2], f"that is, the angles {z1}{i}{z2}, {z1}{z}{z2} together equal two right angles", out=ang(v2, z, z2))


def _segs_centre_of_three(t, h, k, P_, D, E, F):
    """The circle (centre P, through D) described about DEF, P within it.
    Returns, for each side, the angle opposite it and P's angle at one end of
    it together equal to a right angle, with that end, the equality of P's
    two angles at the ends of the side, and P's radius to that end."""
    p, d, e, f = (z.value["pt"] for z in (P_, D, E, F))
    for z in (D, E, F):
        t.step("g.join", [P_, z], f"join {p}{z.value['pt']}")
    oE = t.step("def.IV.6", [h, E], f"the circle is described about the triangle {d}{e}{f}, so it passes through {e} (IV Def. 6)")
    rE = t.step("def.circle", [k, P_, D, E, oE], f"{e} is on the circle with centre {p}: {p}{e} equals {p}{d}")
    oF = t.step("def.IV.6", [h, F], f"and it passes through {f}")
    rF = t.step("def.circle", [k, P_, D, F, oF], f"{f} is on the circle: {p}{f} equals {p}{d}")
    eEF = t.step("ax.trans", [rE, rF], f"{p}{e} and {p}{f} both equal {p}{d}: they are equal")
    iE = t.step("I.5", [rE], f"{p}{e} equals {p}{d}: the angles {p}{e}{d}, {p}{d}{e} are equal")
    iF = t.step("I.5", [rF], f"{p}{f} equals {p}{d}: the angles {p}{f}{d}, {p}{d}{f} are equal")
    iEF = t.step("I.5", [eEF], f"{p}{e} equals {p}{f}: the angles {p}{e}{f}, {p}{f}{e} are equal")
    aD = t.step("fig.ang_sum", [E, D, F, P_], f"{p} is within the angle {e}{d}{f}: it is the angles {e}{d}{p}, {p}{d}{f} together")
    aE = t.step("fig.ang_sum", [D, E, F, P_], f"{p} is within the angle {d}{e}{f}: it is the angles {d}{e}{p}, {p}{e}{f} together")
    aF = t.step("fig.ang_sum", [D, F, E, P_], f"{p} is within the angle {d}{f}{e}: it is the angles {d}{f}{p}, {p}{f}{e} together")
    u = t.step("I.32.sum", [D, E, F], f"the three angles of the triangle {d}{e}{f} together equal two right angles")
    u = t.step("ax.subst", [u, aD], f"the angle at {d} is the angles {e}{d}{p}, {p}{d}{f}", out=ang(e, d, f))
    u = t.step("ax.subst", [u, aE], f"the angle at {e} is the angles {d}{e}{p}, {p}{e}{f}", out=ang(d, e, f))
    u = t.step("ax.subst", [u, aF], f"the angle at {f} is the angles {d}{f}{p}, {p}{f}{e}", out=ang(d, f, e))
    u = t.step("ax.subst", [u, iE], f"the angle {d}{e}{p} equals the angle {e}{d}{p}", out=ang(p, e, d))
    u = t.step("ax.subst", [u, iF], f"the angle {d}{f}{p} equals the angle {p}{d}{f}", out=ang(p, f, d))
    u = t.step("ax.subst", [u, iEF], f"the angle {p}{f}{e} equals the angle {p}{e}{f}: twice the angles {e}{d}{p}, {p}{d}{f}, {p}{e}{f} are two right angles",
               out=ang(p, f, e))
    h3 = t.step("ax.halves", [u], f"halves of equals: the angles {e}{d}{p}, {p}{d}{f}, {p}{e}{f} together are a right angle")
    out = {}
    s = t.step("ax.subst", [h3, aD], f"the angles {e}{d}{p}, {p}{d}{f} are the angle {e}{d}{f}: it and the angle {p}{e}{f} together are a right angle",
               result=eq([ang(e, d, f), ang(p, e, f)], ["R"]))
    out[e + f] = (s, E, F, iEF, rE)
    s = t.step("ax.subst", [h3, iE], f"the angle {e}{d}{p} equals the angle {d}{e}{p}", out=ang(e, d, p))
    s = t.step("ax.subst", [s, aE], f"the angles {d}{e}{p}, {p}{e}{f} are the angle {d}{e}{f}: it and the angle {p}{d}{f} together are a right angle",
               result=eq([ang(d, e, f), ang(p, d, f)], ["R"]))
    out[f + d] = (s, D, F, iF, None)
    s = t.step("ax.subst", [h3, iF], f"the angle {p}{d}{f} equals the angle {d}{f}{p}", out=ang(p, d, f))
    s = t.step("ax.subst", [s, iEF], f"the angle {p}{e}{f} equals the angle {p}{f}{e}", out=ang(p, e, f))
    s = t.step("ax.subst", [s, aF], f"the angles {d}{f}{p}, {p}{f}{e} are the angle {d}{f}{e}: it and the angle {p}{d}{e} together are a right angle",
               result=eq([ang(d, f, e), ang(p, d, e)], ["R"]))
    out[d + e] = (s, D, E, iE, None)
    return out


def _segs_other_centre(t, hK, kK, K, I_, X, Y, Z, q, base, P_, kP):
    """The circle (centre K, through I) described about I X Y, K beyond XY:
    with q (the angles X I Y, X Z Y together two right angles) and base (from
    _segs_centre_of_three: the angle X Z Y and the angle P X Y together a
    right angle), the circle K equals the circle P."""
    pf, _X, _Y, pi5, rPX = base
    k_, i, x, y, z, p = (w.value["pt"] for w in (K, I_, X, Y, Z, P_))
    for w in (I_, X, Y):
        t.step("g.join", [K, w], f"join {k_}{w.value['pt']}")
    oX = t.step("def.IV.6", [hK, X], f"the circle {k_}{i} is described about the triangle {i}{x}{y}, so it passes through {x}")
    rX = t.step("def.circle", [kK, K, I_, X, oX], f"{x} is on the circle with centre {k_}: {k_}{x} equals {k_}{i}")
    oY = t.step("def.IV.6", [hK, Y], f"and it passes through {y}")
    rY = t.step("def.circle", [kK, K, I_, Y, oY], f"{y} is on the circle: {k_}{y} equals {k_}{i}")
    eXY = t.step("ax.trans", [rX, rY], f"{k_}{x} and {k_}{y} both equal {k_}{i}: they are equal")
    i1 = t.step("I.5", [rX], f"{k_}{x} equals {k_}{i}: the angles {k_}{x}{i}, {k_}{i}{x} are equal")
    i2 = t.step("I.5", [rY], f"{k_}{y} equals {k_}{i}: the angles {k_}{y}{i}, {k_}{i}{y} are equal")
    i3 = t.step("I.5", [eXY], f"{k_}{x} equals {k_}{y}: the angles {k_}{x}{y}, {k_}{y}{x} are equal")
    e1 = t.step("fig.ang_sum", [X, I_, Y, K], f"{k_} is within the angle {x}{i}{y}: it is the angles {x}{i}{k_}, {k_}{i}{y} together")
    e2 = t.step("fig.ang_sum", [I_, X, K, Y], f"{x}{y} is within the angle {i}{x}{k_}: it is the angles {i}{x}{y}, {y}{x}{k_} together")
    e3 = t.step("fig.ang_sum", [I_, Y, K, X], f"{y}{x} is within the angle {i}{y}{k_}: it is the angles {i}{y}{x}, {x}{y}{k_} together")
    s = t.step("ax.subst", [e1, i1], f"the angle {x}{i}{k_} equals the angle {i}{x}{k_}", out=ang(x, i, k_))
    s = t.step("ax.subst", [s, i2], f"the angle {k_}{i}{y} equals the angle {i}{y}{k_}", out=ang(k_, i, y))
    s = t.step("ax.subst", [s, e2], f"the angle {i}{x}{k_} is the angles {i}{x}{y}, {y}{x}{k_}", out=ang(i, x, k_))
    s = t.step("ax.subst", [s, e3], f"the angle {i}{y}{k_} is the angles {i}{y}{x}, {x}{y}{k_}", out=ang(i, y, k_))
    s = t.step("ax.subst", [s, i3], f"the angle {x}{y}{k_} equals the angle {y}{x}{k_}: the angle {x}{i}{y} is the angles {i}{x}{y}, {i}{y}{x} and twice the angle {y}{x}{k_}",
               out=ang(x, y, k_))
    c = t.step("ax.common", [X, I_, Y], f"the angle {x}{i}{y} equals itself")
    s = t.step("ax.add", [s, c], f"add the angle {x}{i}{y} to both: twice it is the three angles of the triangle {i}{x}{y} and twice the angle {y}{x}{k_}")
    u = t.step("I.32.sum", [I_, X, Y], f"the three angles of the triangle {i}{x}{y} together equal two right angles")
    s = t.step("ax.subst", [s, u], f"so twice the angle {x}{i}{y} is two right angles and twice the angle {y}{x}{k_}",
               result=eq([ang(x, i, y), ang(x, i, y)], ["R", "R", ang(y, x, k_), ang(y, x, k_)]))
    s = t.step("ax.halves", [s], f"halves of equals: the angle {x}{i}{y} is a right angle and the angle {y}{x}{k_}")
    s = t.step("ax.subst", [q, s], f"so a right angle, the angle {y}{x}{k_} and the angle {x}{z}{y} together are two right angles", out=ang(x, i, y))
    s = t.step("ax.subst", [s, pf], f"and the angle {x}{z}{y} with the angle {p}{x}{y} is a right angle",
               result=eq([ang(y, x, k_), ang(x, z, y), "R"], ["R", ang(x, z, y), ang(p, x, y)]))
    s = t.step("ax.cancel", [s], f"take away a right angle and the angle {x}{z}{y}: the angle {y}{x}{k_} equals the angle {p}{x}{y}")
    w = t.step("ax.trans", [i3, s], f"the angle {k_}{y}{x} equals the angle {k_}{x}{y}, which equals the angle {p}{x}{y}")
    w = t.step("ax.trans", [w, pi5], f"and the angle {p}{x}{y} equals the angle {p}{y}{x}: the angle {k_}{y}{x} equals the angle {p}{y}{x}")
    cm = t.step("ax.common", [X, Y], f"{x}{y} is common to the triangles {k_}{x}{y}, {p}{x}{y}")
    k26 = t.step("I.26", [s, w, cm, K, X, Y, P_, X, Y],
                 f"the triangles {k_}{x}{y}, {p}{x}{y} have the angles at {x}, {y} equal and the side {x}{y} between them common: they are equal in all respects")
    r = t.step("ax.trans", [rX, pick(k26, eq([seg(k_, x)], [seg(p, x)]))], f"{k_}{i} equals {k_}{x}, which equals {p}{x}")
    if rPX is not None:
        r = t.step("ax.trans", [r, rPX], f"and {p}{x} is a radius of the circle {p}: {k_}{i} equals its radius")
    return t.step("def.III.1", [kK, kP, r], f"the radii are equal: the circle about {i}{x}{y} equals the circle about the three escribed centres (III Def. 1)")


@solver("four_centres_circles_equal")
def four_centres_circles_equal(params):
    bc, bd, cd, turn = params["BC"], params["B_deg"], params["C_deg"], params["turn_deg"]
    B0, C0 = (0.0, 0.0), (bc, 0.0)
    ab = bc * math.sin(math.radians(cd)) / math.sin(math.radians(180 - bd - cd))
    A0 = (ab * math.cos(math.radians(bd)), ab * math.sin(math.radians(bd)))
    a, b, c = math.dist(B0, C0), math.dist(C0, A0), math.dist(A0, B0)
    comb = lambda wa, wb, wc: tuple((wa * A0[j] + wb * B0[j] + wc * C0[j]) / (wa + wb + wc) for j in (0, 1))
    I0, D0, E0, F0 = comb(a, b, c), comb(-a, b, c), comb(a, -b, c), comb(a, b, -c)
    cc = _segs_circumcentre
    pts = [("A", A0), ("B", B0), ("C", C0), ("I", I0), ("D", D0), ("E", E0), ("F", F0),
           ("P", cc(D0, E0, F0)), ("K", cc(I0, E0, F0)), ("L", cc(I0, F0, D0)), ("M", cc(I0, D0, E0))]
    g = place(pts, turn)
    g.update(segs("AB", "BC", "CA", "AD", "BE", "CF", "EF", "FD", "DE"))
    kP, kK, kL, kM = (_circ_circle_obj(o, x) for o, x in (("P", "D"), ("K", "I"), ("L", "I"), ("M", "I")))
    g.update(kP=kP, kK=kK, kL=kL, kM=kM,
             h1=eq([ang("B", "A", "I")], [ang("I", "A", "C")]), h2=eq([ang("A", "B", "I")], [ang("I", "B", "C")]),
             h3=eq([ang("B", "C", "I")], [ang("I", "C", "A")]),
             h4=eq([ang("B", "A", "F")], [ang("C", "A", "E")]), h5=eq([ang("A", "B", "F")], [ang("C", "B", "D")]),
             h6=eq([ang("B", "C", "D")], [ang("A", "C", "E")]),
             hP=P.norm(["circle_about", "PD", "DEF"]), hK=P.norm(["circle_about", "KI", "IEF"]),
             hL=P.norm(["circle_about", "LI", "IFD"]), hM=P.norm(["circle_about", "MI", "IDE"]),
             goal=[eq(["c:KI"], ["c:PD"]), eq(["c:LI"], ["c:PD"]), eq(["c:MI"], ["c:PD"])])
    t, (A, B, C, I_, D, E, F, Pp, K, L, M) = setup(g, *"ABCIDEFPKLM")
    G = t.g
    # the bisectors within and without are at right angles
    bC, bA = _segs_vertex_right(t, B, A, C, I_, F, D, G("h2"), G("h5"))
    cA, cB = _segs_vertex_right(t, C, B, A, I_, D, E, G("h3"), G("h6"))
    aB, aC = _segs_vertex_right(t, A, C, B, I_, E, F, G("h1"), G("h4"))
    # each escribed centre's angle and the in-centre's opposite angle make two right angles
    qD = _segs_opposite(t, I_, D, B, C, E, F, bC, cB)
    qE = _segs_opposite(t, I_, E, C, A, F, D, cA, aC)
    qF = _segs_opposite(t, I_, F, A, B, D, E, aB, bA)
    # the circle about the escribed centres
    base = _segs_centre_of_three(t, G("hP"), G("kP"), Pp, D, E, F)
    c1 = _segs_other_centre(t, G("hK"), G("kK"), K, I_, E, F, D, qD, base["EF"], Pp, G("kP"))
    c2 = _segs_other_centre(t, G("hL"), G("kL"), L, I_, D, F, E, qE, base["FD"], Pp, G("kP"))
    c3 = _segs_other_centre(t, G("hM"), G("kM"), M, I_, D, E, F, qF, base["DE"], Pp, G("kP"))
    t.step("g.state", [c1, c2, c3], "each of the circles through the in-centre and two escribed centres equals the circle through the three escribed centres: the four are equal")
    return g, [("supplementary_angles", t)]


# ---------------------------------------------------------------- isosceles_double_angle_circles_equal (def.IV.7 reading "on")

def _segs_ii6(t, A, C, B, G, R):
    """II.6 by Book I on the straight line ACB, G the middle point of AC: the
    rectangle AB, BC with the square on GC equals the square on GB. R maps the
    names to the points and gains the construction's. Returns that step and
    the step stating GC equals LH (not used further) is not needed."""
    par_on = lambda f, x, y, z, why: t.step("fig.par_on_line", [f, R[x], R[y], R[z]], why)
    sq = t.tool("c.I46", [B, G], "PQ", "on BG describe the square BGPQ, on the side away from D")
    Pp, Q = t.points["P"], t.points["Q"]
    R.update(P=Pp, Q=Q)
    for x, y in (("G", "P"), ("P", "Q"), ("Q", "B")):
        t.step("g.join", [R[x], R[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", "BGPQ")])
    pgS, right, (pBQ, pBG) = square_is_pg(t, sqf, "BGPQ", R, pars=True)
    eBG = t.step("def.square", [sqf], "the sides BG and GP of the square are equal", result=eq([seg("B", "G")], [seg("G", "P")]))
    t.step("g.join", [B, Pp], "join the diameter BP")
    b5 = t.step("I.5", [eBG], "BG equals GP, so the angles GBP and GPB at the base of the triangle BGP are equal")
    m = t.coords
    # through C the parallel to BQ, meeting BP at H and PQ at K
    far = P.add_at(m["C"], P.sub(m["Q"], m["B"]), 1.0)
    hits = [_line_meet(m["C"], far, m[x], m[y])[0] for x, y in (("B", "P"), ("P", "Q"))]
    T_ = free_point(t, "c.I31.line", [C, B, Q], "T", "through C draw CT parallel to BQ", avoid=hits,
                    avoid_lines=[(m["B"], m["P"]), (m["P"], m["Q"])])
    H = line_meet(t, C, T_, B, Pp, "H")
    K = line_meet(t, C, T_, Pp, Q, "K")
    R.update(T=T_, H=H, K=K)
    pCT = pick(T_, P.par("CT", "BQ"))
    pCH = par_on(pCT, "C", "T", "H", "H is on the parallel through C, so CH is parallel to BQ")
    pCK = par_on(pCT, "C", "T", "K", "K is on the parallel through C, so CK is parallel to BQ")
    pHK = par_on(pCK, "K", "C", "H", "H is on CK, so KH is parallel to BQ")
    # through H the parallel to BG, meeting GP at L and BQ at M; through A the parallel to GP, meeting it at N
    m = t.coords
    far = P.add_at(m["H"], P.sub(m["G"], m["B"]), 1.0)
    hits = [_line_meet(m["H"], far, m[x], m[y])[0] for x, y in (("G", "P"), ("B", "Q"))]
    U = free_point(t, "c.I31.line", [H, B, G], "U", "through H draw HU parallel to BG", avoid=hits,
                   avoid_lines=[(m["G"], m["P"]), (m["B"], m["Q"])])
    L = line_meet(t, H, U, G, Pp, "L")
    M = line_meet(t, H, U, B, Q, "M")
    R.update(U=U, L=L, M=M)
    m = t.coords
    far = P.add_at(m["A"], P.sub(m["P"], m["G"]), 1.0)
    hit = _line_meet(m["A"], far, m["H"], m["U"])[0]
    V = free_point(t, "c.I31.line", [A, G, Pp], "V", "through A draw AV parallel to GP", avoid=[hit],
                   avoid_lines=[(m["H"], m["U"])])
    N = line_meet(t, A, V, H, U, "N")
    R.update(V=V, N=N)
    pHU = pick(U, P.par("HU", "BG"))
    pAV = pick(V, P.par("AV", "GP"))
    pHL = par_on(pHU, "H", "U", "L", "L is on the parallel through H, so HL is parallel to BG")
    pHM = par_on(pHU, "H", "U", "M", "M is on the parallel through H, so HM is parallel to BG")
    pHN = par_on(pHU, "H", "U", "N", "N is on the parallel through H, so HN is parallel to BG")
    pAN = par_on(pAV, "A", "V", "N", "N is on the parallel through A, so AN is parallel to GP")
    # CB equals CH, and LP equals LH (the diameter of the square)
    pCHg = t.step("I.30", i30(t, pCH, pBQ), "CH and GP are both parallel to BQ, so they are parallel to one another")
    x1 = t.step("I.29.ext", [pCHg, H, C, Pp, G, H, Pp, B],
                "CH is parallel to GP and BP falls on them: the exterior angle BHC equals the interior opposite angle HPG")
    x2 = t.step("fig.same_angle", [H, Pp, G, B], "H is on PB, so the angle GPH is the angle GPB")
    x3 = t.step("fig.same_angle", [G, B, Pp, C], "C is on BG, so the angle GBP is the angle CBP")
    x4 = t.step("fig.same_angle", [Pp, B, C, H], "H is on BP, so the angle CBP is the angle CBH")
    w = t.step("ax.trans", [x1, x2], "so the angle BHC equals the angle GPB")
    w = t.step("ax.trans", [w, b5], "which equals the angle GBP")
    w = t.step("ax.trans", [w, x3], "which is the angle CBP")
    w = t.step("ax.trans", [w, x4], "which is the angle CBH: the angles CHB and CBH are equal")
    eCH = t.step("I.6", [w], "the angles CHB and CBH of the triangle CBH are equal, so the sides opposite them, CB and CH, are equal")
    y1 = t.step("I.29.ext", [pHL, H, L, B, G, H, B, Pp],
                "HL is parallel to BG and PB falls on them: the exterior angle PHL equals the interior opposite angle HBG")
    y2 = t.step("fig.same_angle", [Pp, B, G, H], "H is on BP, so the angle GBH is the angle GBP")
    y3 = t.step("fig.same_angle", [G, Pp, B, L], "L is on PG, so the angle GPB is the angle LPB")
    y4 = t.step("fig.same_angle", [B, Pp, L, H], "H is on PB, so the angle LPB is the angle LPH")
    w = t.step("ax.trans", [y1, y2], "so the angle PHL equals the angle GBP")
    w = t.step("ax.trans", [w, b5], "which equals the angle GPB")
    w = t.step("ax.trans", [w, y3], "which is the angle LPB")
    w = t.step("ax.trans", [w, y4], "which is the angle LPH: the angles PHL and LPH are equal")
    eLP = t.step("I.6", [w], "the angles PHL and LPH of the triangle LHP are equal, so the sides opposite them, LP and LH, are equal")
    # the parallelograms
    pCB = par_on(pHM, "B", "G", "C", "C is on BG, so BC is parallel to HM")
    pBM = par_on(pCH, "B", "Q", "M", "M is on BQ, so BM is parallel to CH")
    gC = t.step("def.parallelogram_from", [C, B, M, H, pCB, pBM], "CB is parallel to MH and BM to HC: CBMH is a parallelogram")
    pHKg = t.step("I.30", i30(t, pHK, pBQ), "HK and GP are both parallel to BQ, so they are parallel to one another")
    pPL = par_on(pHKg, "P", "G", "L", "L is on PG, so PL is parallel to HK")
    pHLq = t.step("I.30", i30(t, pHL, pBG), "HL and PQ are both parallel to BG, so they are parallel to one another")
    pPK = par_on(pHLq, "P", "Q", "K", "K is on PQ, so PK is parallel to HL")
    gP = t.step("def.parallelogram_from", [Pp, L, H, K, pPL, pPK], "PL is parallel to HK and LH to KP: PLHK is a parallelogram")
    pGC = par_on(pHL, "G", "B", "C", "C is on GB, so GC is parallel to HL")
    pGL = par_on(pCHg, "G", "P", "L", "L is on GP, so GL is parallel to CH")
    gG = t.step("def.parallelogram_from", [G, C, H, L, pGC, pGL], "GC is parallel to HL and CH to LG: GCHL is a parallelogram")
    pNL = par_on(pHN, "N", "H", "L", "L is on HN, so NL is parallel to BG")
    pGA = par_on(pNL, "G", "B", "A", "A is on GB produced, so GA is parallel to NL")
    pGLa = par_on(pAN, "G", "P", "L", "L is on GP, so GL is parallel to AN")
    gA = t.step("def.parallelogram_from", [A, G, L, N, pGA, pGLa], "AG is parallel to LN and GL to NA: AGLN is a parallelogram")
    pNM = par_on(pHN, "N", "H", "M", "M is on NH produced, so NM is parallel to BG")
    pBA = par_on(pNM, "B", "G", "A", "A is on BG produced, so BA is parallel to NM")
    pANq = t.step("I.30", i30(t, pAN, pBQ), "AN and BQ are both parallel to GP, so they are parallel to one another")
    pBMa = par_on(pANq, "B", "Q", "M", "M is on BQ, so BM is parallel to AN")
    gR = t.step("def.parallelogram_from", [A, B, M, N, pBA, pBMa], "AB is parallel to MN and BM to NA: ABMN is a parallelogram")
    oC, oP, oG = (t.step("I.34", [x], f"the opposite sides and angles of the parallelogram {n} are equal")
                  for x, n in ((gC, "CBMH"), (gP, "PLHK"), (gG, "GCHL")))
    # PLHK is the square on LH
    a1 = t.step("fig.same_angle", [G, Pp, Q, L], "L is on PG, so the angle GPQ is the angle LPQ")
    a2 = t.step("fig.same_angle", [Q, Pp, L, K], "K is on PQ, so the angle QPL is the angle KPL")
    rP = t.step("ax.trans", [t.step("ax.trans", [a2, a1], "so the angle KPL is the angle GPQ"), right[ang("G", "P", "Q")]],
                "which is a right angle")
    b1 = t.step("I.29.ext", [pHL, L, H, G, B, L, G, Pp],
                "LH is parallel to GB and PG falls on them: the exterior angle PLH equals the interior opposite angle LGB")
    b2 = t.step("fig.same_angle", [Pp, G, B, L], "L is on GP, so the angle LGB is the angle PGB")
    rL = t.step("ax.trans", [t.step("ax.trans", [b1, b2], "so the angle PLH equals the angle PGB"), right[ang("B", "G", "P")]],
                "which is a right angle")
    rH = t.step("ax.trans", [pick(oP, eq([ang("L", "H", "K")], [ang("K", "P", "L")])), rP], "the angle LHK equals its opposite angle KPL, a right angle")
    rK = t.step("ax.trans", [pick(oP, eq([ang("H", "K", "P")], [ang("P", "L", "H")])), rL], "the angle HKP equals its opposite angle PLH, a right angle")
    sL = t.step("def.square_from", [L, H, K, Pp, eLP, pick(oP, eq([seg("H", "K")], [seg("L", "P")])),
                                    pick(oP, eq([seg("K", "P")], [seg("H", "L")])), rL, rH, rK, rP],
                "PLHK has its four sides equal and its four angles right: it is a square")
    fL = t.step("lem.square_figure", [sL, L, H], "the figure LHKP is the square on LH")
    sLH = t.step("lem.sq_of_equal", [pick(oG, eq([seg("C", "G")], [seg("H", "L")]))], "LH equals GC, so the squares on them are equal")
    # ABMN is the rectangle AB, BC
    c1 = t.step("fig.same_angle", [G, B, Q, A], "A is on BG produced through G, so the angle GBQ is the angle ABQ")
    c2 = t.step("fig.same_angle", [Q, B, A, M], "M is on BQ, so the angle QBA is the angle MBA")
    rB = t.step("ax.trans", [t.step("ax.trans", [c2, c1], "so the angle ABM is the angle GBQ"), right[ang("G", "B", "Q")]],
                "which is a right angle")
    r1 = t.step("def.II.1", [gR, rB], "ABMN is right-angled at B: it is the rectangle contained by AB and BM")
    eBM = t.step("ax.trans", [pick(oC, eq([seg("B", "M")], [seg("C", "H")])), eCH], "BM equals CH, which equals CB")
    r2 = t.step("lem.rect_of_equal", [t.step("ax.common", [A, B], "AB is a side of both rectangles"), eBM],
                "AB is AB and BM equals BC: the rectangle AB, BM is the rectangle AB, BC",
                result=eq([P.rect("A", "B", "B", "M")], [P.rect("A", "B", "B", "C")]))
    # the complements, and the parallelograms on the equal bases AG, GC
    cpl = t.step("I.43", [pgS, gC, gP, B, G, Pp, Q, C, L, K, M, H],
                 "CBMH and PLHK are the parallelograms about the diameter BP of the square: their complements GCHL and HMQK are equal")
    e36 = t.step("I.36", i36(t, [pick(G, eq([seg("A", "G")], [seg("C", "G")])), pBA, gA, gG, A, G, L, N, G, C, H, L]),
                 "the parallelograms AGLN and GCHL are on the equal bases AG, GC and between the same parallels AB, NM: they are equal")
    # the square on GB is made up of the pieces
    w1 = t.step("fig.area_split", [G, Pp, Q, B, L, M], "LM cuts the square BGPQ into GLMB and LPQM")
    w2 = t.step("fig.area_split", [L, M, Q, Pp, H, K], "HK cuts LMQP into LHKP and HMQK")
    w3 = t.step("fig.area_split", [A, B, M, N, G, L], "GL cuts ABMN into AGLN and GBML")
    return dict(w1=w1, w2=w2, w3=w3, cpl=cpl, e36=e36, r1=r1, r2=r2, fL=fL, sLH=sLH, sqf=sqf, right=right)


@solver("isosceles_double_angle_circles_equal")
def isosceles_double_angle_circles_equal(params):
    b, turn = params["AB"], params["turn_deg"]
    c = b * (math.sqrt(5) - 1) / 2
    dx = b - c * c / (2 * b)
    D0 = (dx, math.sqrt(b * b - dx * dx))
    A0, B0, C0 = (0.0, 0.0), (b, 0.0), (c, 0.0)
    pts = [("A", A0), ("B", B0), ("C", C0), ("D", D0),
           ("F", _segs_circumcentre(A0, C0, D0)), ("O", _segs_circumcentre(A0, B0, D0))]
    # the givens sit above AB and the square of II.6 is described below it: centre the whole
    g = place([(k, (x, y - 0.25 * b)) for k, (x, y) in pts], turn, cy=0.6)
    g.update(segs("AB", "AD", "CD", "BD"))
    k, kF, kO = _circ_circle_obj("A", "B"), _circ_circle_obj("F", "A"), _circ_circle_obj("O", "A")
    g.update(k=k, kF=kF, kO=kO,
             h1=eq([P.rect("A", "B", "B", "C")], [P.sq("A", "C")]), h2=eq([seg("B", "D")], [seg("A", "C")]),
             h3=["fit", "BD", "AB"], h4=P.norm(["circle_about", "FA", "ACD"]), h5=P.norm(["circle_about", "OA", "ABD"]),
             goal=eq(["c:FA"], ["c:OA"]))
    t, (A, B, C, D, F, O) = setup(g, "A", "B", "C", "D", "F", "O")
    R = dict(zip("ABCDFO", (A, B, C, D, F, O)))
    G_ = t.g
    # the circle ACD: its radii, and the angle CAD with the angle FCD is a right angle
    for x in (A, C, D):
        t.step("g.join", [F, x], f"join F{x.value['pt']}")
    oC = t.step("def.IV.6", [G_("h4"), C], "the circle FA is described about the triangle ACD, so it passes through C (IV Def. 6)")
    rC = t.step("def.circle", [G_("kF"), F, A, C, oC], "C is on the circle with centre F: FC equals FA")
    oD = t.step("def.IV.6", [G_("h4"), D], "and it passes through D")
    rD = t.step("def.circle", [G_("kF"), F, A, D, oD], "D is on the circle: FD equals FA")
    eCD = t.step("ax.trans", [rC, rD], "FC and FD both equal FA: they are equal")
    iC = t.step("I.5", [rC], "FC equals FA: the angles FCA, FAC are equal")
    iD = t.step("I.5", [rD], "FD equals FA: the angles FDA, FAD are equal")
    iCD = t.step("I.5", [eCD], "FC equals FD: the angles FCD, FDC are equal")
    aC = t.step("fig.ang_sum", [A, C, D, F], "F is within the angle ACD: it is the angles ACF, FCD together")
    aA = t.step("fig.ang_sum", [C, A, F, D], "AD is within the angle CAF: it is the angles CAD, DAF together")
    aD = t.step("fig.ang_sum", [F, D, C, A], "DA is within the angle FDC: it is the angles FDA, ADC together")
    u = t.step("I.32.sum", [A, C, D], "the three angles of the triangle ACD together equal two right angles")
    u = t.step("ax.subst", [u, aC], "the angle ACD is the angles ACF, FCD", out=ang("A", "C", "D"))
    u = t.step("ax.subst", [u, iC], "the angle ACF equals the angle CAF", out=ang("F", "C", "A"))
    u = t.step("ax.subst", [u, aA], "the angle CAF is the angles CAD, DAF", out=ang("C", "A", "F"))
    u = t.step("ax.subst", [u, iD], "the angle DAF equals the angle ADF", out=ang("F", "A", "D"))
    u = t.step("ax.subst", [u, aD], "the angles ADF, ADC are the angle FDC",
               result=eq(["R", "R"], [ang("C", "A", "D"), ang("C", "A", "D"), ang("F", "C", "D"), ang("F", "D", "C")]))
    u = t.step("ax.subst", [u, iCD], "the angle FDC equals the angle FCD: twice the angles CAD, FCD are two right angles", out=ang("F", "D", "C"))
    fc = t.step("ax.halves", [u], "halves of equals: the angles CAD and FCD together are a right angle")
    fd = t.step("ax.subst", [fc, iCD], "so the angles CAD and FDC together are a right angle", out=ang("F", "C", "D"))
    # AC is bisected at G, and FG is at right angles to it
    Gp = t.tool("c.I10", [A, C], "G", "bisect AC at G")
    R["G"] = Gp
    t.step("g.join", [F, Gp], "join FG")
    t.step("g.join", [F, B], "join FB")
    eAG = pick(Gp, eq([seg("A", "G")], [seg("C", "G")]))
    s8 = t.step("I.8", [t.step("ax.common", [F, Gp], "FG is common to the triangles FGA and FGC"), eAG,
                        t.step("ax.trans", [rC, t.step("ax.common", [F, A], "FA equals itself")], "FC equals FA")],
                "FG, GA equal FG, GC and the bases FA, FC are equal: the angles FGA and FGC are equal")
    rt = t.step("def.right", [s8, A, Gp, C, F], "FG stands on AC making the adjacent angles equal: each is a right angle")
    rGC = pick(rt, eq([ang("C", "G", "F")], ["R"]))
    sGB = t.step("fig.same_angle", [C, Gp, F, B], "B is on GC produced, so the angle CGF is the angle BGF")
    rGB = t.step("ax.trans", [sGB, rGC], "so the angle BGF is a right angle")
    q1 = t.step("I.47", [rGB], "FGB is right-angled at G: the square on FB equals the squares on FG and GB")
    q2 = t.step("I.47", [rGC], "FGC is right-angled at G: the square on FC equals the squares on FG and GC")
    # II.6 by Book I
    z = _segs_ii6(t, A, C, B, Gp, R)
    w = t.step("ax.subst", [z["w1"], z["w2"]], "put LHKP and HMQK for LPQM", out=P.quad(*"LPQM"))
    w = t.step("ax.subst", [w, z["cpl"]], "put GCHL for its equal HMQK", out=P.quad(*"HMQK"))
    w = t.step("ax.subst", [w, z["e36"]], "put AGLN for its equal GCHL", out=P.quad(*"GCHL"))
    w = t.step("ax.subst", [w, z["w3"]], "AGLN and GBML together are ABMN",
               result=eq([P.quad(*"GPQB")], [P.quad(*"ABMN"), P.quad(*"LHKP")]))
    w = t.step("ax.subst", [w, z["r1"]], "ABMN is the rectangle AB, BM", out=P.quad(*"ABMN"))
    w = t.step("ax.subst", [w, z["r2"]], "which is the rectangle AB, BC", out=P.rect("A", "B", "B", "M"))
    w = t.step("ax.subst", [w, z["fL"]], "LHKP is the square on LH", out=P.quad(*"LHKP"))
    w = t.step("ax.subst", [w, z["sLH"]], "which equals the square on GC", out=P.sq("H", "L"))
    fB = t.step("lem.square_figure", [z["sqf"], B, Gp], "the figure BGPQ is the square on BG")
    w = t.step("ax.subst", [w, fB], "the square on GB is the rectangle AB, BC with the square on GC", out=P.quad(*"BGPQ"))
    # FB is at right angles to FD... the angle FDB is right
    w = t.step("ax.subst", [w, G_("h1")], "the rectangle AB, BC equals the square on AC", out=P.rect("A", "B", "B", "C"))
    w = t.step("ax.subst", [w, t.step("lem.sq_of_equal", [G_("h2")], "BD equals AC, so the squares on them are equal")],
               "which equals the square on BD", out=P.sq("A", "C"))
    y = t.step("ax.subst", [q1, w], "so the square on FB is the squares on FG, GC and BD", out=P.sq("B", "G"))
    y = t.step("ax.subst", [y, q2], "the squares on FG, GC are the square on FC",
               result=eq([P.sq("B", "F")], [P.sq("C", "F"), P.sq("B", "D")]))
    y = t.step("ax.subst", [y, t.step("lem.sq_of_equal", [eCD], "FC equals FD, so the squares on them are equal")],
               "the square on FC equals the square on FD", out=P.sq("C", "F"))
    rD_ = t.step("I.48", [y], "the square on FB equals the squares on FD and DB: the angle FDB is a right angle")
    # the angle BDC equals the angle CAD
    aB = t.step("fig.ang_sum", [F, D, B, C], "DC is within the angle FDB: it is the angles FDC, CDB together")
    v = t.step("ax.subst", [rD_, aB], "so the angles FDC, CDB together are a right angle", out=ang("F", "D", "B"))
    v = t.step("ax.trans", [fd, v], "the angle FDC with the angle CAD, and with the angle CDB, makes a right angle")
    v = t.step("ax.cancel", [v], "take away the angle FDC: the angle CAD equals the angle CDB")
    # DB equals DC
    e1 = t.step("fig.ang_sum", [B, D, A, C], "DC is within the angle BDA: it is the angles BDC, CDA together")
    e1 = t.step("ax.subst", [e1, v], "the angle BDC equals the angle CAD: the angle BDA is the angles CAD, CDA", out=ang("B", "D", "C"))
    x = t.step("I.32.ext", [D, A, C, B], "AC of the triangle DAC is produced to B: the exterior angle DCB equals the angles CAD, CDA")
    e1 = t.step("ax.trans", [e1, x], "so the angle BDA equals the angle DCB")
    oDk = t.step("def.IV.7", [G_("h3"), D], "BD is fitted into the circle with centre A, so its end D is on the circumference (IV Def. 7)")
    rAD = t.step("def.circle", [G_("k"), A, B, D, oDk], "D is on the circle with centre A through B: AD equals AB")
    i5 = t.step("I.5", [rAD], "AD equals AB: the angles ADB, ABD at the base are equal")
    s1 = t.step("fig.same_angle", [A, B, D, C], "C is on BA, so the angle ABD is the angle CBD")
    e2 = t.step("ax.trans", [t.step("ax.trans", [s1, i5], "the angle CBD equals the angle ADB"), e1],
                "which equals the angle DCB: the angles CBD and BCD are equal")
    eDB = t.step("I.6", [e2], "the angles at B and C of the triangle DBC are equal: DC equals DB")
    # the circle about ABD
    ob, oi3, orB, _ = _segs_base_angle(t, G_("h5"), G_("kO"), O, A, B, D)
    sa = t.step("fig.same_angle", [B, A, D, C], "C is on AB, so the angle BAD is the angle CAD")
    f2 = t.step("ax.subst", [fc, sa], "so the angle BAD and the angle FCD together are a right angle", out=ang("C", "A", "D"))
    f2 = t.step("ax.trans", [ob, f2], "the angle BAD with the angle OBD, and with the angle FCD, makes a right angle")
    f2 = t.step("ax.cancel", [f2], "take away the angle BAD: the angle OBD equals the angle FCD")
    f3 = t.step("ax.trans", [t.step("ax.trans", [iCD, f2], "the angle FDC equals the angle FCD, which equals the angle OBD"), oi3],
                "and the angle OBD equals the angle ODB: the angle FDC equals the angle ODB")
    k26 = t.step("I.26", [f2, f3, eDB, O, B, D, F, C, D],
                 "the triangles OBD, FCD have the angles at B, D equal to the angles at C, D and the sides BD, CD between them equal: they are equal in all respects")
    r = t.step("ax.trans", [orB, pick(k26, eq([seg("B", "O")], [seg("C", "F")]))], "OA equals OB, which equals FC")
    r = t.step("ax.trans", [r, rC], "and FC equals FA: OA equals FA")
    t.step("def.III.1", [G_("kF"), G_("kO"), r], "the radii are equal: the circle ACD equals the circle about the triangle ABD (III Def. 1)")
    return g, [("tangent_at_D", t)]
