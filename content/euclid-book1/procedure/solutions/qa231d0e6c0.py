KIND = "locus"


def _s0_meet(p, q, a, b):
    return _line_meet(p, q, a, b)[0]


def solve():
    # the circle about O through A; the fixed chord AB; CD one place of the other chord, of the given length,
    # not cutting AB; AC and BD, which join opposite ends, meet at P within the circle; GH another place of
    # it (GH equal to CD), AG and BH meeting at Q
    import math
    O0, r = (0.5, 0.5), 0.36
    at = lambda deg: (O0[0] + r * math.cos(math.radians(deg)), O0[1] + r * math.sin(math.radians(deg)))
    k = {"circle": ["O", "A"]}
    on = lambda n, deg: dict(pt(n, *at(deg)), on=[k])
    g = {"O": pt("O", *O0), "A": pt("A", *at(196)), "B": on("B", 247), "C": on("C", 318), "D": on("D", 31),
         "G": on("G", 347), "H": on("H", 60)}
    m = {n: tuple(v["at"]) for n, v in g.items()}
    g["P"] = pt("P", *_s0_meet(m["A"], m["C"], m["B"], m["D"]))
    g["Q"] = pt("Q", *_s0_meet(m["A"], m["G"], m["B"], m["H"]))
    g.update(segs("AB", "CD", "GH", "AC", "BD", "AG", "BH"))
    g.update(k=k, l1=P.line_fact("A", "P", "C"), l2=P.line_fact("B", "P", "D"),
             l3=P.line_fact("A", "Q", "G"), l4=P.line_fact("B", "Q", "H"),
             h1=eq([seg("C", "D")], [seg("G", "H")]))
    t, (O, A, B, C, D, G, H, Pp, Q) = setup(g, *"OABCDGHPQ")
    kk = t.g("k")
    # the angle APB is the angles in the segments on AB and on CD together
    x = t.step("I.32.ext", [B, C, Pp, A], "CP of the triangle BCP is produced to A: the exterior angle BPA equals the angles PBC, PCB together")
    a1 = t.step("fig.same_angle", [D, B, C, Pp], "P is on BD, so the angle PBC is the angle DBC")
    a2 = t.step("fig.same_angle", [A, C, B, Pp], "P is on CA, so the angle PCB is the angle ACB")
    x = t.step("ax.subst", [x, a1], "so the angle APB equals the angles DBC, PCB together", out=ang("P", "B", "C"))
    eP = t.step("ax.subst", [x, a2], "so the angle APB equals the angles DBC, ACB together", out=ang("P", "C", "B"))
    y = t.step("I.32.ext", [B, G, Q, A], "GQ of the triangle BGQ is produced to A: the exterior angle BQA equals the angles QBG, QGB together")
    b1 = t.step("fig.same_angle", [H, B, G, Q], "Q is on BH, so the angle QBG is the angle HBG")
    b2 = t.step("fig.same_angle", [A, G, B, Q], "Q is on GA, so the angle QGB is the angle AGB")
    y = t.step("ax.subst", [y, b1], "so the angle AQB equals the angles HBG, QGB together", out=ang("Q", "B", "G"))
    eQ = t.step("ax.subst", [y, b2], "so the angle AQB equals the angles HBG, AGB together", out=ang("Q", "G", "B"))
    s1 = angles_in_same_segment_equal(t, kk, O, A, A, B, C, G,
                                   reason="C and G are in the same segment on AB: the angles ACB and AGB are equal")
    s2 = equal_chords_subtend_equal_angles_at_circumference(t, kk, O, A, C, D, B, G, H, B, t.g("h1"),
                                      reason="the chords CD and GH are equal: the angles CBD and GBH at B on them are equal")
    e = t.step("ax.subst", [eP, s1], "so the angle APB equals the angles DBC, AGB together", out=ang("A", "C", "B"))
    e = t.step("ax.subst", [e, s2], "so the angle APB equals the angles HBG, AGB together", out=ang("C", "B", "D"))
    e = t.step("ax.trans", [e, eQ], "and so does the angle AQB: the angles APB and AQB are equal")
    kc, F, about, ons = circle_described_about_triangle(t, A, B, Pp, "describe the circle through A, B and P")
    Fn = F.value["pt"]
    mm = t.coords
    mid = ((mm["A"][0] + mm["B"][0]) / 2, (mm["A"][1] + mm["B"][1]) / 2)
    dP = P.sub(mm["P"], mid)
    oQ = equal_angles_on_same_base_lie_on_one_circle(t, kc, F, A, B, Pp, Q, e, ons["B"], ons["P"],
                                      (mid[0] + 0.55 * dP[0], mid[1] + 0.55 * dP[1]),
                                      (mid[0] + 2.2 * dP[0], mid[1] + 2.2 * dP[1]),
                                      "Q and P see AB under equal angles on the same side of it: Q is on the circle through A, B, P")
    # conversely, every point Z of that circle on the same side of AB as P, within the given circle, is the
    # meeting point for a place XY of the chord, of the given length
    mm = t.coords
    import math as _m
    ang_of = lambda n: _m.atan2(mm[n][1] - mm[Fn][1], mm[n][0] - mm[Fn][0])
    rc = _m.dist(mm[Fn], mm["A"])
    aP, aA = ang_of("P"), ang_of("A")
    d = (aA - aP + _m.pi) % (2 * _m.pi) - _m.pi
    az = aP + 0.32 * d
    Z = t.step("g.point", [kc, F, A], f"take any point Z of the circle through A, B, P on the same side of AB as P",
               result=pt("Z", mm[Fn][0] + rc * _m.cos(az), mm[Fn][1] + rc * _m.sin(az)),
               free="any point of that arc: the same argument")
    rayA = t.produce(A, Z, "produce AZ beyond Z")
    X = t.step("g.mark", [rayA, kk, A, Z, O, A], "mark X, where it meets the given circle",
               result=pt("X", *ray_circle(t.coords, "A", "Z", "O", "A")))
    rayB = t.produce(B, Z, "produce BZ beyond Z")
    Y = t.step("g.mark", [rayB, kk, B, Z, O, A], "mark Y, where it meets the given circle",
               result=pt("Y", *ray_circle(t.coords, "B", "Z", "O", "A")))
    t.step("g.join", [X, Y], "join XY")
    z1 = angles_in_same_segment_equal(t, kc, F, A, A, B, Pp, Z, ons,
                                   reason="P and Z are in the same segment of the circle through A, B, P: the angles APB and AZB are equal")
    w = t.step("I.32.ext", [B, X, Z, A], "XZ of the triangle BXZ is produced to A: the exterior angle BZA equals the angles ZBX, ZXB together")
    c1 = t.step("fig.same_angle", [Y, B, X, Z], "Z is on BY, so the angle ZBX is the angle YBX")
    c2 = t.step("fig.same_angle", [A, X, B, Z], "Z is on XA, so the angle ZXB is the angle AXB")
    w = t.step("ax.subst", [w, c1], "so the angle AZB equals the angles YBX, ZXB together", out=ang("Z", "B", "X"))
    w = t.step("ax.subst", [w, c2], "so the angle AZB equals the angles YBX, AXB together", out=ang("Z", "X", "B"))
    z2 = angles_in_same_segment_equal(t, kk, O, A, A, B, C, X,
                                   reason="C and X are in the same segment of the given circle on AB: the angles ACB and AXB are equal")
    e2 = t.step("ax.trans", [eP, z1], "the angles DBC, ACB together equal the angle APB, which equals the angle AZB")
    e2 = t.step("ax.trans", [e2, w], "so they equal the angles YBX, AXB together")
    e2 = t.step("ax.subtract", [e2, z2], "take away the equal angles ACB and AXB: the angle DBC equals the angle YBX",
                result=eq([ang("C", "B", "D")], [ang("X", "B", "Y")]))
    c = equal_angles_at_circumference_stand_on_equal_chords(t, kk, O, A, C, D, B, X, Y, B, e2,
                                     reason="the angles CBD and XBY at the circumference are equal: the chords CD and XY are equal")
    t.step("g.state", [oQ, c], "every meeting point is on the circle through A, B, P, and every point of its arc within the given circle is a meeting point: the locus is that arc")
    g["goal"] = [oQ.value, c.value]
    return g, [("angles_in_segments", t)]
