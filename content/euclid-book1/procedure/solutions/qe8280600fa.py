KIND = "construction"

# On the base BC, with the vertical angle equal to the given angle XYZ and the vertex on the given straight line UV.
# The vertex lies on the circle through B and C in whose segment on the side of BC where the vertex is to be every
# angle equals XYZ: when XYZ is a right angle the circle on the diameter BC; otherwise the circle touched at B by BD,
# where the angle CBD, on the other side of BC, equals XYZ (its centre O on the perpendicular to BD at B and on the
# perpendicular bisecting BC), O on the vertex's side of BC when XYZ is less than a right angle and on the other side
# when it is greater. The vertex A is where that circle meets UV on the vertex's side.
#
# Each configuration whose steps differ is its own trace on its own figure:
# - the given angle less than, equal to (the boundary, stated as a given) or greater than a right angle;
# - the circle cutting UV, or touching it (the boundary, stated as a given: the perpendicular from the centre on UV
#   equal to the radius; A is then the foot of that perpendicular);
# - UV lying wholly on one side of BC, or crossing BC (then a side is taken, and of the circle's meetings with UV the
#   one on that side);
# - when the angle is less than a right angle, the centre within the angle BAC or without it (III.20's two cases,
#   decided where it is proved), or on AC (the boundary, stated as a given: AC a diameter, A at the end of the
#   diameter through C; on AB is the same with B and C exchanged in the lemma).
# Where the angle is right, the circle and its two arcs are the same on either side of BC: the side of UV makes no
# step. Where it is greater, the centre is never on AB or AC (A and O are on opposite sides of BC).

DEG = {"less": 52.0, "right": 90.0, "greater": 122.0}
ANGLE = (["less than a right angle", "a right angle", "greater than a right angle"],
         "whether the given angle XYZ is less than, equal to or greater than a right angle")
MEETS = (["cuts UV", "touches UV", "neither cuts nor touches UV"],
         "whether the circle cuts the given straight line UV, touches it, or neither (then no vertex is on UV on that side)")
SIDE = (["UV lies on one side of BC", "UV crosses BC"],
        "whether the given straight line UV lies wholly on one side of BC or crosses it")
CENTRE = (["neither AB nor AC passes through the centre", "AC passes through the centre", "AB passes through the centre"],
          "whether AB or AC passes through the centre O, a diameter of the circle")

# the place on the circle of the meeting A (degrees about the centre), and of the line's other meeting with the
# circle (None: the line touches the circle at A), for each configuration
PLACES = {
    ("less", "cuts", "within", False): (78, 140),
    ("less", "cuts", "without", False): (170, 118),
    ("less", "cuts", "on", False): ("diameter", 55),
    ("less", "touches", "within", False): (98, None),
    ("less", "cuts", "within", True): (62, -62),
    ("right", "cuts", None, False): (62, 128),
    ("right", "touches", None, False): (112, None),
    ("greater", "cuts", None, False): (68, 118),
    ("greater", "touches", None, False): (100, None),
    ("greater", "cuts", None, True): (64, 250),
}


def _figure(angle, meets, where, cross):
    """The base BC, the angle XYZ and the straight line UV placed for the configuration: the circle on which A lies is
    worked out here only to place UV (the trace constructs it)."""
    b, c = (0.28, 0.3), (0.74, 0.27)
    a = math.radians(DEG[angle])
    y = (0.06, 0.93)
    g = {"B": pt("B", *b), "C": pt("C", *c), "Y": pt("Y", *y), "Z": pt("Z", y[0] + 0.24, y[1] + 0.02),
         "X": pt("X", y[0] + 0.2 * math.cos(a + math.atan2(0.02, 0.24)), y[1] + 0.2 * math.sin(a + math.atan2(0.02, 0.24)))}
    mid = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)
    d = (c[0] - b[0], c[1] - b[1])
    L = math.hypot(*d)
    n = (-d[1] / L, d[0] / L)            # the normal to BC on the side where A is to be
    half = L / 2
    hgt = 0.0 if angle == "right" else half / math.tan(a)
    o = (mid[0] + hgt * n[0], mid[1] + hgt * n[1])
    r = half / math.sin(a)
    on = lambda deg: (o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg)))
    side = lambda p: (p[0] - b[0]) * n[0] + (p[1] - b[1]) * n[1]
    pa, pb = PLACES[(angle, meets, where, cross)]
    a0 = (2 * o[0] - c[0], 2 * o[1] - c[1]) if pa == "diameter" else on(pa)
    if pb is None:
        rad = (a0[0] - o[0], a0[1] - o[1])
        u = (-rad[1] / r, rad[0] / r)
        U, V = (a0[0] - 0.24 * u[0], a0[1] - 0.24 * u[1]), (a0[0] + 0.3 * u[0], a0[1] + 0.3 * u[1])
    else:
        p2 = on(pb)
        u = (p2[0] - a0[0], p2[1] - a0[1])
        lu = math.hypot(*u)
        u = (u[0] / lu, u[1] / lu)
        U, V = (a0[0] - 0.12 * u[0], a0[1] - 0.12 * u[1]), (p2[0] + 0.12 * u[0], p2[1] + 0.12 * u[1])
    assert side(U) > 0 and side(a0) > 0 and (side(V) < 0) == cross, (angle, meets, where, cross)
    g.update(U=pt("U", *U), V=pt("V", *V))
    g.update(segs("BC", "XY", "YZ", "UV"))
    return g


def _meeting(c, rr, p, q):
    """Where the circle (centre c, radius rr) meets the straight line pq first, going from p towards q."""
    u = (q[0] - p[0], q[1] - p[1])
    n = math.hypot(*u)
    u = (u[0] / n, u[1] / n)
    w = (p[0] - c[0], p[1] - c[1])
    b = w[0] * u[0] + w[1] * u[1]
    k = -b - math.sqrt(b * b - (w[0] ** 2 + w[1] ** 2 - rr * rr))
    return (p[0] + k * u[0], p[1] + k * u[1])


def _vertex(t, k, Oc, B, U, V, meets, cross, given, centre_name):
    """A, where the circle k (centre Oc, through B) meets UV: marked where it cuts UV (on U's side of BC where UV
    crosses BC), or the foot of the perpendicular from the centre where it touches UV (`given`: the perpendicular
    equals the radius). Returns A and the step or datum saying A is on the circle (None where A was marked on it)."""
    m = t.coords
    o = centre_name
    if meets == "touches":
        A = t.tool("c.I12", [Oc, U, V], "A", f"from {o} draw {o}A perpendicular to the straight line UV")
        t.plan(MEETS[0], MEETS[0][1], MEETS[1],
               f"the perpendicular {o}A from the centre on UV equals the radius {o}B (given): the circle touches UV at A")
        on = t.step("def.circle", [k, Oc, B, A, given], f"{o}A equals {o}B, the radius: A is on the circle with centre {o} through B")
        return A, on
    t.plan(MEETS[0], MEETS[0][0], MEETS[1],
           "the circle cuts UV in two points" + ("" if not cross else
                                                 ", one on either side of BC"))
    at = _meeting(m[o], P.dist(m[o], m["B"]), m["U"], m["V"])
    if cross:
        t.plan(["the meeting on the side of BC where U is", "the meeting on the side of BC where V is"],
               "the meeting on the side of BC where U is",
               "which of the circle's meetings with UV lies on the side of BC where U is, the side the angle was made for",
               "the angle in the segment on U's side of BC is the angle sought; at the meeting on V's side, in the other "
               "segment, the angle is the rest of two right angles: take the meeting on U's side")
        free = None
    else:
        free = ("either meeting of the circle with UV other than B or C (where UV passes through one of them): the same "
                "construction" + ("" if o == "M" else ", the centre falling within or without the angle BAC as the proof finds"))
    A = t.step("g.mark", [k, t.segs["UV"], Oc, B, U, V], "mark A, where the circle cuts the given straight line UV" +
               (" on the side of BC where U is" if cross else ""), result=pt("A", *at), free=free)
    return A, None


def _right(meets):
    """The given angle a right angle (given): the circle on the diameter BC; the angle in a semicircle is right."""
    g = _figure("right", meets, None, False)
    g["h1"] = eq([ang("X", "Y", "Z")], ["R"])
    if meets == "touches":
        g["h2"] = eq([seg("M", "A")], [seg("M", "B")])
    t, (B, C, U, V) = setup(g, *"BCUV")
    t.plan(ANGLE[0], ANGLE[0][1], ANGLE[1],
           "the angle XYZ is a right angle (given): the angle in a semicircle is a right angle, so A is sought on the "
           "circle on the diameter BC")
    Mid = t.tool("c.I10", [B, C], "M", "bisect BC at M")
    k = t.step("g.circle", [Mid, B], "with centre M and distance MB describe a circle")
    A, a_on = _vertex(t, k, Mid, B, U, V, meets, False, t.g("h2") if meets == "touches" else None, "M")
    for x, y in ((A, B), (A, C)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    c_on = t.step("def.circle", [k, Mid, B, C, pick(Mid, P.facts_of(Mid.value)[0])],
                  "MC equals MB, the radius: C is on the circle with centre M through B")
    ons = {"C": c_on}
    if a_on is not None:
        ons["A"] = a_on
    r = angle_in_semicircle_right(t, k, Mid, B, C, A, "BC passes through the centre M: the angle BAC in the semicircle is a right angle",
                                  ons=ons)
    t.step("ax.trans", [r, t.g("h1")], "and the angle XYZ is a right angle: so the triangle ABC on the base BC has its vertical "
           "angle BAC equal to the given angle, and its vertex A on the given straight line")
    return g, t


def _segment(angle, meets, where, cross):
    """The given angle less or greater than a right angle: the circle touched at B by BD, the angle CBD equal to XYZ
    on the side of BC away from A's."""
    g = _figure(angle, meets, where, cross)
    if meets == "touches":
        g["h1"] = eq([seg("O", "A")], [seg("O", "B")])
    if where == "on":
        g["h1"] = P.line_fact("A", "O", "C")
    t, (B, C, X, Y, Z, U, V) = setup(g, *"BCXYZUV")
    m = t.coords
    toward = angle == "less"
    t.plan(ANGLE[0], ANGLE[0][0 if toward else 2], ANGLE[1],
           "the given angle XYZ is less than a right angle: the segment holding it is the greater, and the centre of its "
           "circle lies on the side of BC where the vertex is sought" if toward else
           "the given angle XYZ is greater than a right angle: the segment holding it is the less, and the centre of its "
           "circle lies on the side of BC away from where the vertex is sought")
    if cross:
        t.plan(SIDE[0], SIDE[0][1], SIDE[1],
               "UV crosses BC: the vertex may be sought on either side; take the side where U is")
        here, there = "the side of BC where U is", "the side of BC away from U"
    else:
        t.plan(SIDE[0], SIDE[0][0], SIDE[1], "UV lies wholly on one side of BC: the vertex is sought on that side")
        here, there = "the side of BC towards UV", "the side of BC away from UV"
    # at B the angle CBD equal to the given angle, on the side of BC away from the vertex's
    order = next(o for o in ((X, Y, Z), (Z, Y, X))
                 if not P.same_side(P.WANT["c.I23"]([B.value, C.value] + [v.value for v in o], "D")[0], m["U"], m["B"], m["C"]))
    D = free_point(t, "c.I23", [B, C] + list(order), "D", f"at the point B on BC construct the angle DBC equal to the angle XYZ, on {there}",
                   free=None if not cross else "on the side away from U, for the vertex on U's side: on the side away from V is the same with U and V exchanged")
    t.step("g.join", [B, D], "join BD")
    # where the centre lies: on the perpendicular to BD at B, and on the perpendicular bisecting BC
    Mid = t.tool("c.I10", [B, C], "M", "bisect BC at M")
    # the centre's place, for keeping the points that name the perpendiculars beyond it
    mb = (m["B"][0] + m["C"][0]) / 2, (m["B"][1] + m["C"][1]) / 2
    d_bc = P.sub(m["C"], m["B"])
    nrm = (-d_bc[1], d_bc[0]) if P.same_side((mb[0] - d_bc[1], mb[1] + d_bc[0]), m["U"], m["B"], m["C"]) else (d_bc[1], -d_bc[0])
    half = P.dist(m["B"], m["C"]) / 2
    gv = math.atan2(abs(P.cross(P.sub(m["X"], m["Y"]), P.sub(m["Z"], m["Y"]))), P.dot(P.sub(m["X"], m["Y"]), P.sub(m["Z"], m["Y"])))
    hgt = half / math.tan(gv)
    nl = math.hypot(*nrm)
    o_at = (mb[0] + nrm[0] / nl * hgt, mb[1] + nrm[1] / nl * hgt)
    side_txt = here if toward else there
    perp_b = next(o for o in ((B, B, D), (B, D, B))
                  if P.same_side(P.WANT["c.I11"]([v.value for v in o], "E")[0], m["U"], m["B"], m["C"]) == toward)
    E = free_point(t, "c.I11", list(perp_b), "E", f"at the point B draw BE at right angles to BD, on {side_txt}",
                   avoid=[o_at], past=[o_at])
    perp_m = next(o for o in ((Mid, B, C), (Mid, C, B))
                  if P.same_side(P.WANT["c.I11"]([v.value for v in o], "F")[0], m["U"], m["B"], m["C"]) == toward)
    F = free_point(t, "c.I11", list(perp_m), "F", f"at the point M draw MF at right angles to BC, on {side_txt}",
                   avoid=[o_at], past=[o_at])
    O = line_meet(t, B, E, Mid, F, "O")
    k = t.step("g.circle", [O, B], "with centre O and distance OB describe a circle")
    A, a_on = _vertex(t, k, O, B, U, V, meets, cross, t.g("h1") if meets == "touches" else None, "O")
    for x, y in ((A, B), (A, C)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    # OC equals OB: the triangles OMB and OMC
    # MF was drawn at right angles to BC on the side of the centre; the angle it was made right with is at B or C
    X0 = perp_m[1]
    x0, x1 = X0.value["pt"], ("C" if X0.value["pt"] == "B" else "B")
    s1 = t.step("fig.same_angle", [F, Mid, X0, O], f"O is on MF, so the angle {x0}MO is the angle {x0}MF, a right angle")
    r0 = t.step("ax.trans", [s1, pick(F, P.facts_of(F.value)[0])], f"so the angle {x0}MO is a right angle")
    s2 = t.step("I.13", [O, Mid, B, C], "OM stands on the straight line BC: the angles OMB, OMC together are two right angles")
    r1 = t.step("ax.subtract", [s2, r0], f"take away the right angle OM{x0}: the angle OM{x1} is a right angle", result=eq([ang("O", "M", x1)], ["R"]))
    bmo, cmo = (r0, r1) if x0 == "B" else (r1, r0)
    s3 = t.step("ax.trans", [bmo, cmo], "so the angles OMB, OMC are equal")
    s4 = t.step("ax.common", [O, Mid], "OM is common to the triangles OMB and OMC")
    t1 = t.step("I.4", [pick(Mid, P.facts_of(Mid.value)[0]), s4, s3],
                "BM, MO equal CM, MO and contain equal angles: the triangles OMB and OMC are equal in every respect")
    ob_oc = pick(t1, eq([seg("O", "B")], [seg("O", "C")]))
    # the angle DBO is a right angle
    s5 = t.step("fig.same_angle", [E, B, D, O], "O is on BE, so the angle DBO is the angle DBE, a right angle")
    dbo = t.step("ax.trans", [s5, pick(E, P.facts_of(E.value)[0])], "so the angle DBO is a right angle")
    done = "the angle CBD was made equal to the angle XYZ: so the triangle ABC on the base BC has its vertical angle BAC equal to the given angle, and its vertex A on the given straight line"
    if toward:
        # the angle BOC is double the angle CBD, and double the angle BAC
        boc = angle_at_centre_double_angle_of_chord_with_perpendicular_to_radius(t, O, B, C, D, ob_oc, dbo,
                                                       "BD is at right angles to the radius OB, and OC equals OB: the angle BOC is double the angle CBD")
        c_on = t.step("def.circle", [k, O, B, C, ob_oc], "OC equals OB, the radius: C is on the circle with centre O through B")
        ons = {"C": c_on}
        if a_on is not None:
            ons["A"] = a_on
        if where == "on":
            t.plan(CENTRE[0], CENTRE[0][1], CENTRE[1],
                   "A, O, C lie on one straight line (given): AC is a diameter, and the centre is on the arm AC of the angle BAC")
            w = angle_at_centre_double_angle_at_circumference_on_diameter(t, k, O, B, A, C, B, ons=ons,
                    reason="AC is a diameter: the angle COB at the centre is double the angle CAB at the circumference")
        else:
            t.plan(CENTRE[0], CENTRE[0][0], CENTRE[1],
                   "neither AB nor AC passes through the centre O: the centre lies within the angle BAC or without it")
            w = angle_at_centre_double_angle_at_circumference(t, k, O, B, A, B, C, ons=ons,
                    reason="A and C are on the circle with centre O through B: the angle BOC at the centre is double the angle BAC at the circumference")
        w = t.step("ax.trans", [w, boc], "the angle BOC is double the angle CBD: so twice the angle BAC is twice the angle CBD")
        w = t.step("ax.halves", [w], "halves of equals: the angle BAC equals the angle CBD")
        t.step("ax.trans", [w, pick(D, P.facts_of(D.value)[0])], done)
        return g, t
    # the centre O and the vertex A are on opposite sides of BC: AO falls within the angle BAC, and BC within the
    # angles ABO, ACO; the isosceles triangles OAB, OAC, OBC give the angle BAC as a right angle and OBC
    oa = t.g("h1") if a_on is not None else t.step("def.circle", [k, O, B, A], "A is on the circle with centre O through B, so OA equals OB")
    oc = t.step("ax.trans", [oa, ob_oc], "OA equals OB, which equals OC: OA equals OC")
    i1 = t.step("I.5", [oa], "OA equals OB, so the angles OAB, OBA at the base of the triangle OAB are equal")
    i2 = t.step("I.5", [oc], "OA equals OC, so the angles OAC, OCA at the base of the triangle OAC are equal")
    i3 = t.step("I.5", [ob_oc], "OB equals OC, so the angles OBC, OCB at the base of the triangle OBC are equal")
    if not t.drawn("A", "O"):
        t.step("g.join", [A, O], "join AO")
    w = t.step("fig.ang_sum", [B, A, C, O], "AO is within the angle BAC: the angle BAC is the angles BAO, OAC together")
    w = t.step("ax.subst", [w, i1], "put the angle OBA for its equal OAB", out=ang("B", "A", "O"))
    w = t.step("ax.subst", [w, i2], "and the angle OCA for its equal OAC: the angle BAC is the angles ABO, ACO together", out=ang("C", "A", "O"))
    x = t.step("fig.ang_sum", [A, B, O, C], "BC is within the angle ABO: the angle ABO is the angles ABC, CBO together")
    w = t.step("ax.subst", [w, x], "so the angle BAC is the angles ABC, CBO, ACO together", out=ang("A", "B", "O"))
    x = t.step("fig.ang_sum", [A, C, O, B], "CB is within the angle ACO: the angle ACO is the angles ACB, BCO together")
    w = t.step("ax.subst", [w, x], "and the angles ABC, CBO, ACB, BCO together", out=ang("A", "C", "O"))
    w = t.step("ax.subst", [w, i3], "put the angle OBC for its equal OCB: the angle BAC is the angles ABC, ACB and twice the angle OBC", out=ang("B", "C", "O"))
    s_ = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together are two right angles")
    v = t.step("ax.add", [w, s_], "add the two: the angles ABC, ACB and twice the angle BAC equal the angles ABC, ACB, twice the angle OBC and two right angles",
               result=eq([ang("A", "B", "C"), ang("A", "C", "B"), ang("B", "A", "C"), ang("B", "A", "C")],
                         ["R", "R", ang("A", "B", "C"), ang("A", "C", "B"), ang("C", "B", "O"), ang("C", "B", "O")]))
    v = t.step("ax.cancel", [v], "take away the angles ABC, ACB from both: twice the angle BAC is twice the angle OBC and two right angles")
    bac = t.step("ax.halves", [v], "halves of equals: the angle BAC is the angle OBC and a right angle")
    x = t.step("fig.ang_sum", [C, B, D, O], "BO is within the angle CBD: the angle CBD is the angles CBO, OBD together")
    x = t.step("ax.subst", [x, dbo], "the angle OBD is a right angle: the angle CBD is the angle OBC and a right angle", out=ang("D", "B", "O"))
    w = t.step("ax.trans", [bac, x], "so the angle BAC equals the angle CBD")
    t.step("ax.trans", [w, pick(D, P.facts_of(D.value)[0])], done)
    return g, t


GOAL = lambda: eq([ang("B", "A", "C")], [ang("X", "Y", "Z")])


def solve():
    out = []
    first = None
    for name, make in (
            ("angle_in_the_greater_segment", lambda: _segment("less", "cuts", "within", False)),
            ("angle_in_the_greater_segment_centre_without", lambda: _segment("less", "cuts", "without", False)),
            ("angle_in_the_greater_segment_centre_on_a_side", lambda: _segment("less", "cuts", "on", False)),
            ("angle_in_the_greater_segment_circle_touching", lambda: _segment("less", "touches", "within", False)),
            ("angle_in_the_greater_segment_line_crossing_the_base", lambda: _segment("less", "cuts", "within", True)),
            ("angle_in_a_semicircle", lambda: _right("cuts")),
            ("angle_in_a_semicircle_circle_touching", lambda: _right("touches")),
            ("angle_in_the_less_segment", lambda: _segment("greater", "cuts", None, False)),
            ("angle_in_the_less_segment_circle_touching", lambda: _segment("greater", "touches", None, False)),
            ("angle_in_the_less_segment_line_crossing_the_base", lambda: _segment("greater", "cuts", None, True))):
        g, t = make()
        t.goal = GOAL()
        if first is None:
            first = g
        out.append((name, t))
    first["goal"] = GOAL()   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return first, out
