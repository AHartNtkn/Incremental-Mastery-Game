KIND = "locus"

# The given circle about O through A; the fixed chord AB; CD one place of the other chord, of the given length, not
# cutting AB, with AC and BD, which join opposite ends, meeting at P within the circle. The angle APB is the angles
# ACB and CBD together (I.32): ACB stands on AB at a point of the segment that C, D are in, and CBD on CD at B. How
# the steps go depends on three things: whether C and D are in the segment on AB greater than a semicircle, a
# semicircle, or less (the angle ACB acute, right or obtuse); likewise B on CD (the angle CBD); and P on AB in the
# circle through A, B, P (the angle APB). ACB and CBD together are the angle APB, less than two right angles, so at
# most one of them is right or obtuse, and where one is, APB is obtuse: seven configurations, each its own figure. A
# boundary (a chord through the centre, or APB right) is stated as a given; where the chord of the given length is a
# diameter, every place of it the figure gives is. On each figure two traces: every other place GH of
# the chord gives a meeting point Q on the circle through A, B, P; and every point Z of that circle on P's side of AB
# and within the given circle is the meeting point for a place XY of the chord. The chord on the other side of AB is
# the configuration with C, D in the other segment on AB.

SEG3 = ["greater than a semicircle", "a semicircle", "less than a semicircle"]
KIND3 = {"acute": SEG3[0], "right": SEG3[1], "obtuse": SEG3[2]}

# the configurations: the kinds of the angles ACB, CBD, APB, and where A, B, C, D (and G, H, another place of the
# chord) are on the circle, in degrees about O: the arcs AB and CD cut off away from each other are twice the angles
# ACB and CBD
CONFIGS = [
    ("acute", "acute", "acute", dict(A=196, B=247, C=318, D=31, G=347, H=60, Z=0.32)),
    ("acute", "acute", "right", dict(A=200, B=270, C=290, D=40, G=318, H=68)),
    ("acute", "acute", "obtuse", dict(A=200, B=280, C=300, D=80, G=326, H=106)),
    ("right", "acute", "obtuse", dict(A=180, B=0, C=30, D=110, G=62, H=142)),
    ("obtuse", "acute", "obtuse", dict(A=150, B=30, C=50, D=100, G=78, H=128)),
    ("acute", "right", "obtuse", dict(A=200, B=260, C=280, D=100, G=306, H=126)),
    ("acute", "obtuse", "obtuse", dict(A=220, B=270, C=290, D=150, G=302, H=162)),
]


def _figure(places, second):
    """The given figure: the circle, the fixed chord AB, the chord CD with AC, BD meeting at P; with `second`, GH
    another place of the chord (GH equal to CD), AG and BH meeting at Q."""
    import math
    O0, r = (0.5, 0.5), 0.36
    at = lambda deg: (O0[0] + r * math.cos(math.radians(deg)), O0[1] + r * math.sin(math.radians(deg)))
    k = {"circle": ["O", "A"]}
    on = lambda n: dict(pt(n, *at(places[n])), on=[k])
    names_ = "BCDGH" if second else "BCD"
    g = {"O": pt("O", *O0), "A": pt("A", *at(places["A"]))}
    g.update({n: on(n) for n in names_})
    m = {n: tuple(v["at"]) for n, v in g.items()}
    g["P"] = pt("P", *_line_meet(m["A"], m["C"], m["B"], m["D"])[0])
    g.update(segs("AB", "CD", "AC", "BD"))
    g.update(k=k, l1=P.line_fact("A", "P", "C"), l2=P.line_fact("B", "P", "D"))
    if second:
        g["Q"] = pt("Q", *_line_meet(m["A"], m["G"], m["B"], m["H"])[0])
        g.update(segs("GH", "AG", "BH"))
        g.update(l3=P.line_fact("A", "Q", "G"), l4=P.line_fact("B", "Q", "H"), h1=eq([seg("C", "D")], [seg("G", "H")]))
    return g


def _boundary(g, a, b, c):
    """The boundary each configuration states as a given. Where the chord of the given length is a diameter, every
    place of it given in the figure is stated to pass through the centre."""
    if a == "right":
        g["d1"] = P.line_fact("A", "O", "B")
    if b == "right":
        g["d2"] = P.line_fact("C", "O", "D")
        if "G" in g:
            g["d4"] = P.line_fact("G", "O", "H")
    if c == "right":
        g["d3"] = eq([ang("A", "P", "B")], ["R"])


def _recognise(t, a, b, c):
    """The trace opens by recognising its configuration: where C, D are against AB, where B is against CD, and the
    angle APB."""
    why_a = {"acute": "C and D are in the segment on AB greater than a semicircle: the angle ACB is acute",
             "right": "AB passes through the centre (given): C and D are in a semicircle, and the angle ACB is right",
             "obtuse": "C and D are in the segment on AB less than a semicircle: the angle ACB is obtuse"}[a]
    why_b = {"acute": "B is in the segment on CD greater than a semicircle: the angle CBD is acute",
             "right": "CD passes through the centre (given): B is in a semicircle, and the angle CBD is right",
             "obtuse": "B is in the segment on CD less than a semicircle: the angle CBD is obtuse"}[b]
    why_c = {"acute": "the angle APB is acute: P will be in the segment greater than a semicircle on AB of the circle through A, B, P",
             "right": "the angle APB is right (given): P will be in a semicircle on AB of the circle through A, B, P",
             "obtuse": "the angle APB is obtuse: P will be in the segment less than a semicircle on AB of the circle through A, B, P"}[c]
    t.plan(SEG3, KIND3[a], "the segment on AB that C and D are in: whether the angle ACB is acute, right or obtuse", why_a)
    t.plan(SEG3, KIND3[b], "the segment on CD that B is in: whether the angle CBD is acute, right or obtuse", why_b)
    t.plan(SEG3, KIND3[c], "the segment on AB of the circle through A, B, P that P is in: whether the angle APB is acute, right or obtuse", why_c)


def _angle_at_meeting(t, A, B, C, D, M, m):
    """The angle AMB, M the meeting of AC and BD, is the angles DBC, ACB together."""
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    if not t.drawn(b, c):
        t.step("g.join", [B, C], f"join {b}{c}")
    x = t.step("I.32.ext", [B, C, M, A],
               f"{c}{m} of the triangle {b}{c}{m} is produced to {a}: the exterior angle {b}{m}{a} equals the angles {m}{b}{c}, {m}{c}{b} together")
    a1 = t.step("fig.same_angle", [D, B, C, M], f"{m} is on {b}{d}, so the angle {m}{b}{c} is the angle {d}{b}{c}")
    a2 = t.step("fig.same_angle", [A, C, B, M], f"{m} is on {c}{a}, so the angle {m}{c}{b} is the angle {a}{c}{b}")
    x = t.step("ax.subst", [x, a1], f"so the angle {a}{m}{b} equals the angles {d}{b}{c}, {m}{c}{b} together", out=ang(m, b, c))
    return t.step("ax.subst", [x, a2], f"so the angle {a}{m}{b} equals the angles {d}{b}{c}, {a}{c}{b} together", out=ang(m, c, b))


def _same_segment_given(t, a, kk, O, A, B, C, V, why):
    """The angles ACB and AVB, C and V in the same segment of the given circle on AB, are equal."""
    if a == "acute":
        return angles_in_same_segment_greater_than_semicircle_equal(t, kk, O, A, A, B, C, V, reason=why)
    if a == "obtuse":
        return angles_in_same_segment_less_than_semicircle_equal(t, kk, O, A, A, B, C, V, reason=why)
    c, v = C.value["pt"], V.value["pt"]
    r1 = angle_in_semicircle_right(t, kk, O, A, B, C, f"AB passes through the centre: the angle A{c}B in the semicircle is a right angle")
    r2 = angle_in_semicircle_right(t, kk, O, A, B, V, f"and so is the angle A{v}B")
    return t.step("ax.trans", [r1, r2], f"both are right angles: the angles A{c}B and A{v}B are equal")


def _describe(t, c, A, B, Pp):
    right = t.g("d3") if c == "right" else None
    return circle_described_about_triangle(t, A, B, Pp, "describe the circle through A, B and P", right=right)


def _forward(places, a, b, c):
    g = _figure(places, True)
    _boundary(g, a, b, c)
    t, (O, A, B, C, D, G, H, Pp, Q) = setup(g, *"OABCDGHPQ")
    kk = t.g("k")
    _recognise(t, a, b, c)
    eP = _angle_at_meeting(t, A, B, C, D, Pp, "P")
    eQ = _angle_at_meeting(t, A, B, G, H, Q, "Q")
    s1 = _same_segment_given(t, a, kk, O, A, B, C, G, "C and G are in the same segment on AB: the angles ACB and AGB are equal")
    why2 = "the chords CD and GH are equal: the angles CBD and GBH at B on them are equal"
    if b == "acute":
        s2 = equal_chords_subtend_equal_angles_in_segments_greater_than_semicircles(t, kk, O, A, C, D, B, G, H, B, t.g("h1"), reason=why2)
    elif b == "obtuse":
        s2 = equal_chords_subtend_equal_angles_in_segments_less_than_semicircles(t, kk, O, A, C, D, B, G, H, B, t.g("h1"), reason=why2)
    else:
        r1 = angle_in_semicircle_right(t, kk, O, C, D, B, "CD passes through the centre: the angle CBD in the semicircle is a right angle",
                                       through=A)
        r2 = angle_in_semicircle_right(t, kk, O, G, H, B, "GH passes through the centre: the angle GBH in the semicircle is a right angle",
                                       through=A)
        s2 = t.step("ax.trans", [r1, r2], "both are right angles: the angles CBD and GBH are equal")
    e = t.step("ax.subst", [eP, s1], "so the angle APB equals the angles DBC, AGB together", out=ang("A", "C", "B"))
    e = t.step("ax.subst", [e, s2], "so the angle APB equals the angles HBG, AGB together", out=ang("C", "B", "D"))
    e = t.step("ax.trans", [e, eQ], "and so does the angle AQB: the angles APB and AQB are equal")
    kc, F, about, ons = _describe(t, c, A, B, Pp)
    mm = t.coords
    mid = ((mm["A"][0] + mm["B"][0]) / 2, (mm["A"][1] + mm["B"][1]) / 2)
    dP = P.sub(mm["P"], mid)
    seg_ = {"acute": "greater", "right": "semicircle", "obtuse": "less"}[c]
    oQ = equal_angles_on_same_base_lie_on_one_circle(t, kc, F, A, B, Pp, Q, e, ons["B"], ons["P"],
                                                     (mid[0] + 0.55 * dP[0], mid[1] + 0.55 * dP[1]),
                                                     (mid[0] + 2.2 * dP[0], mid[1] + 2.2 * dP[1]),
                                                     "Q and P see AB under equal angles on the same side of it: Q is on the circle through A, B, P",
                                                     segment=seg_, right=t.g("d3") if c == "right" else None)
    return g, t, oQ


def _converse(places, a, b, c):
    import math
    g = _figure(places, False)
    _boundary(g, a, b, c)
    t, (O, A, B, C, D, Pp) = setup(g, *"OABCDP")
    kk = t.g("k")
    _recognise(t, a, b, c)
    eP = _angle_at_meeting(t, A, B, C, D, Pp, "P")
    kc, F, about, ons = _describe(t, c, A, B, Pp)
    Fn = F.value["pt"]
    mm = t.coords
    ang_of = lambda n: math.atan2(mm[n][1] - mm[Fn][1], mm[n][0] - mm[Fn][0])
    rc = math.dist(mm[Fn], mm["A"])
    aP, aA = ang_of("P"), ang_of("A")
    d = (aA - aP + math.pi) % (2 * math.pi) - math.pi
    az = aP + places.get("Z", 0.35) * d
    Z = t.step("g.point", [kc, F, A], "take any point Z of the circle through A, B, P on the same side of AB as P and within the given circle",
               result=pt("Z", mm[Fn][0] + rc * math.cos(az), mm[Fn][1] + rc * math.sin(az)),
               free="any point of that arc: the same argument")
    rayA = t.produce(A, Z, "produce AZ beyond Z")
    X = t.step("g.mark", [rayA, kk, A, Z, O, A], "mark X, where it meets the given circle",
               result=pt("X", *ray_circle(t.coords, "A", "Z", "O", "A")))
    rayB = t.produce(B, Z, "produce BZ beyond Z")
    Y = t.step("g.mark", [rayB, kk, B, Z, O, A], "mark Y, where it meets the given circle",
               result=pt("Y", *ray_circle(t.coords, "B", "Z", "O", "A")))
    t.step("g.join", [X, Y], "join XY: AX and BY, which join its ends to the opposite ends of AB, meet at Z")
    why1 = "P and Z are in the same segment of the circle through A, B, P: the angles APB and AZB are equal"
    if c == "acute":
        z1 = angles_in_same_segment_greater_than_semicircle_equal(t, kc, F, A, A, B, Pp, Z, ons, reason=why1)
    elif c == "obtuse":
        z1 = angles_in_same_segment_less_than_semicircle_equal(t, kc, F, A, A, B, Pp, Z, ons, reason=why1)
    else:
        r = angle_in_semicircle_right(t, kc, F, A, B, Z, f"{Fn} is on AB: the angle AZB in the semicircle is a right angle",
                                      ons={"B": ons["B"]})
        z1 = t.step("ax.trans", [t.g("d3"), r], "the angles APB and AZB are both right angles: they are equal")
    eZ = _angle_at_meeting(t, A, B, X, Y, Z, "Z")
    z2 = _same_segment_given(t, a, kk, O, A, B, C, X, "C and X are in the same segment of the given circle on AB: the angles ACB and AXB are equal")
    e2 = t.step("ax.trans", [eP, z1], "the angles DBC, ACB together equal the angle APB, which equals the angle AZB")
    e2 = t.step("ax.trans", [e2, eZ], "so they equal the angles YBX, AXB together")
    e2 = t.step("ax.subtract", [e2, z2], "take away the equal angles ACB and AXB: the angle DBC equals the angle YBX",
                result=eq([ang("C", "B", "D")], [ang("X", "B", "Y")]))
    why2 = "the angles CBD and XBY at the circumference are equal: the chords CD and XY are equal"
    if b == "acute":
        ch = equal_angles_in_segments_greater_than_semicircles_stand_on_equal_chords(t, kk, O, A, C, D, B, X, Y, B, e2, reason=why2)
    elif b == "obtuse":
        ch = equal_angles_in_segments_less_than_semicircles_stand_on_equal_chords(t, kk, O, A, C, D, B, X, Y, B, e2, reason=why2)
    else:
        r1 = angle_in_semicircle_right(t, kk, O, C, D, B, "CD passes through the centre: the angle CBD in the semicircle is a right angle",
                                       through=A)
        r = t.step("ax.trans", [e2, r1], "so the angle XBY is a right angle")
        lXY = right_angle_at_circumference_stands_on_diameter(t, kk, O, A, B, X, Y, r,
                                                              reason="the angle XBY at the circumference is right: XY passes through the centre")
        ch = diameters_equal(t, kk, O, A, X, Y, C, D, {"XY": lXY}, reason="XY and CD pass through the centre: they are equal")
    return g, t, ch


def solve():
    traces, g0 = [], None
    for a, b, c, places in CONFIGS:
        name = f"ACB {a}, CBD {b}, APB {c}"
        g, t, oQ = _forward(places, a, b, c)
        if g0 is None:
            g0 = g
            g0["goal"] = [oQ.value]
        else:
            t.goal = [oQ.value]
        traces.append((f"{name}: every meeting point is on the circle", t))
        g, t, ch = _converse(places, a, b, c)
        t.goal = [ch.value]
        traces.append((f"{name}: every point of the arc is a meeting point", t))
    return g0, traces
