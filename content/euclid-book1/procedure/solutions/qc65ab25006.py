KIND = "relation"


PLACES = ["P between the feet of the perpendiculars", "P beyond the foot of one of them"]


def solve():
    g, t1 = _solve(False)
    g2, t2 = _solve(True)
    t2.goal = g2["goal"]
    return g, [("perpendiculars_and_halves", t1), ("perpendiculars_and_halves_beyond_the_foot", t2)]


def _solve(beyond):
    """beyond: P lies in the diameter beyond the foot F of the perpendicular from D (between F and B); else
    between O and F."""
    o, r, tilt = (0.5, 0.5), 0.36, math.radians(8)
    at = lambda deg, rr=r: (o[0] + rr * math.cos(tilt + math.radians(deg)), o[1] + rr * math.sin(tilt + math.radians(deg)))
    # the circle with centre O, its diameter AB, the point P in AB, and the chord CD parallel to AB
    g = {"O": pt("O", *o), "A": pt("A", *at(180)), "B": pt("B", *at(0)), "P": pt("P", *at(0, 0.25 if beyond else 0.11)),
         "C": pt("C", *at(115 if beyond else 132)), "D": pt("D", *at(65 if beyond else 48))}
    k = {"circle": ["O", "A"]}
    for n in "BCD":
        g[n] = dict(g[n], on=[k])
    g.update(segs("AB", "CD"))
    g.update(k=k, l1=P.line_fact("A", "O", "B"), l2=P.line_fact("O", "P", "B"), h1=P.par("CD", "AB"),
             goal=eq([P.sq("P", "C"), P.sq("P", "D")], [P.sq("P", "A"), P.sq("P", "B")]))
    t, (O, A, B, Pp, C, D) = setup(g, *"OABPCD")
    S = P.sq
    E = t.tool("c.I12", [C, A, B], "E", "from C draw CE perpendicular to the diameter AB")
    t.step("g.join", [C, E], "join CE")
    F = t.tool("c.I12", [D, A, B], "F", "from D draw DF perpendicular to the diameter AB")
    t.step("g.join", [D, F], "join DF")
    t.plan(PLACES, PLACES[1 if beyond else 0], "where P lies in the diameter with respect to the feet E and F",
           "P lies between F and B, beyond the foot F: EF produced is cut at P" if beyond else
           "P lies between E and F: EF is cut at P")
    for x, y in ((O, C), (O, D), (Pp, C), (Pp, D)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    rE, rF = pick(E, E.value["facts"][0]), pick(F, F.value["facts"][0])    # the angles CEA, DFA are right
    # the right angles at E and F, read towards the points the triangles use
    s = t.step("I.13", [C, E, A, B], "CE stands on AB: the angles CEA, CEB together equal two right angles")
    s = t.step("ax.subst", [s, rE], "the angle CEA is a right angle", out=ang("C", "E", "A"))
    rEB = t.step("ax.cancel", [s], "take a right angle from both: the angle CEB is a right angle")
    rEF = t.step("ax.trans", [t.step("fig.same_angle", [B, E, C, F], "F is on EB, so the angle CEF is the angle CEB"), rEB],
                 "so the angle CEF is a right angle")
    rFE = t.step("ax.trans", [t.step("fig.same_angle", [A, F, D, E], "E is on FA, so the angle DFE is the angle DFA"), rF],
                 "so the angle DFE is a right angle")
    rEO = t.step("ax.trans", [t.step("fig.same_angle", [B, E, C, O], "O is on EB, so the angle CEO is the angle CEB"), rEB],
                 "so the angle CEO is a right angle")
    rFO = t.step("ax.trans", [t.step("fig.same_angle", [A, F, D, O], "O is on FA, so the angle DFO is the angle DFA"), rF],
                 "so the angle DFO is a right angle")
    rEP = t.step("ax.trans", [t.step("fig.same_angle", [B, E, C, Pp], "P is on EB, so the angle CEP is the angle CEB"), rEB],
                 "so the angle CEP is a right angle")
    if beyond:
        s = t.step("I.13", [D, F, A, B], "DF stands on AB: the angles DFA, DFB together equal two right angles")
        s = t.step("ax.subst", [s, rF], "the angle DFA is a right angle", out=ang("D", "F", "A"))
        rFB = t.step("ax.cancel", [s], "take a right angle from both: the angle DFB is a right angle")
        rFP = t.step("ax.trans", [t.step("fig.same_angle", [B, F, D, Pp], "P is on FB, so the angle DFP is the angle DFB"), rFB],
                     "so the angle DFP is a right angle")
    else:
        rFP = t.step("ax.trans", [t.step("fig.same_angle", [A, F, D, Pp], "P is on FA, so the angle DFP is the angle DFA"), rF],
                     "so the angle DFP is a right angle")
    # CE equals DF: CEFD is a parallelogram
    two = t.step("ax.add", [rEF, rFE], "the angles CEF, EFD together equal two right angles",
                 result=eq([ang("C", "E", "F"), ang("E", "F", "D")], ["R", "R"]))
    pCE = t.step("I.28.int", [two, E, C, F, D, E, F],
                 "EF falls on EC and FD making the interior angles on one side equal to two right angles: EC is parallel to FD")
    pg = t.step("def.parallelogram_from", [C, E, F, D, pCE, t.g("h1")],
                "CE is parallel to DF, and EF, on the diameter, to CD: CEFD is a parallelogram")
    k34 = t.step("I.34", [pg], "the opposite sides of the parallelogram CEFD are equal: CE equals DF")
    eCD = pick(k34, eq([seg("C", "E")], [seg("D", "F")]))
    sCD = t.step("lem.sq_of_equal", [eCD], "CE equals DF, so their squares are equal")
    # OE equals OF
    rO1 = t.step("def.circle", [t.g("k"), O, A, C], "C is on the circle: OC equals OA")
    rO2 = t.step("def.circle", [t.g("k"), O, A, D], "D is on the circle: OD equals OA")
    rO3 = t.step("def.circle", [t.g("k"), O, A, B], "B is on the circle: OB equals OA")
    eOCD = t.step("ax.trans", [rO1, rO2], "so OC equals OD")
    q1 = t.step("I.47", [rEO], "the triangle OEC is right-angled at E: the square on OC equals the squares on OE, EC")
    q2 = t.step("I.47", [rFO], "the triangle OFD is right-angled at F: the square on OD equals the squares on OF, FD")
    s = t.step("ax.subst", [q2, t.step("lem.sq_of_equal", [eOCD], "OC equals OD, so their squares are equal")],
               "so the square on OC equals the squares on OF, FD", out=S("O", "D"))
    s = t.step("ax.trans", [q1, s], "so the squares on OE, EC together equal the squares on OF, FD together")
    s = t.step("ax.subst", [s, sCD], "put the square on CE for the equal square on DF", out=S("D", "F"))
    s = t.step("ax.cancel", [s], "take the square on CE from both: the squares on OE and OF are equal")
    eOEF = t.step("lem.equal_squares", [s], "equal squares stand on equal straight lines: OE equals OF")
    # the squares on PC, PD
    c1 = t.step("I.47", [rEP], "the triangle PEC is right-angled at E: the square on PC equals the squares on PE, EC")
    c2 = t.step("I.47", [rFP], "the triangle PFD is right-angled at F: the square on PD equals the squares on PF, FD")
    s = t.step("ax.add", [c1, c2], "so the squares on PC, PD together equal the squares on PE, EC, PF, FD together",
               result=eq([S("P", "C"), S("P", "D")], [S("P", "E"), S("C", "E"), S("P", "F"), S("D", "F")]))
    s = t.step("ax.subst", [s, sCD], "put the square on CE for the equal square on DF", out=S("D", "F"))
    if beyond:
        hEF = bisected_line_produced_squares_double_half_and_whole(
            t, E, F, O, Pp, eOEF,
            "EF is bisected at O and produced to P: the squares on PE, PF are double the squares on OE and on OP", side=-1)
    else:
        hEF = unequal_parts_squares_double_half_and_between(t, E, F, O, Pp, eOEF,
                                       "EF is cut equally at O and unequally at P: the squares on PE, PF are double the squares on OE and on OP",
                                       side=-1)
    s = t.step("ax.subst", [s, hEF], "the squares on PE, PF are double the squares on OE and on OP", out=S("P", "E"))
    d1 = t.step("ax.doubles", [q1], "doubles of equals: twice the square on OC is twice the squares on OE and EC")
    s = t.step("ax.subst", [s, d1], "twice the squares on OE and EC are twice the square on OC", out=S("O", "E"))
    sOA = t.step("lem.sq_of_equal", [rO1], "OC equals OA, so their squares are equal")
    s = t.step("ax.subst", [s, sOA], "put the square on OA for the square on OC", out=S("O", "C"))
    s = t.step("ax.subst", [s, sOA], "and again: the squares on PC, PD together are double the squares on OA and on OP", out=S("O", "C"))
    hAB = unequal_parts_squares_double_half_and_between(t, A, B, O, Pp, rO3,
                                   "AB is cut equally at O and unequally at P: the squares on PA, PB are double the squares on OA and on OP",
                                   circle=t.g("k"))
    t.step("ax.trans", [s, hAB], "both are double the squares on OA and on OP: the squares on PC, PD together equal the squares on PA, PB")
    return g, t
