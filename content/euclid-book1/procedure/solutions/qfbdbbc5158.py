KIND = "construction"

# The circle with centre O through A, the straight line LM and the angle XYZ. The chord TU of contact of the tangents
# PT, PU from P subtends at a point of the greater arc half the angle TOU at the centre, which is the angle TOP between
# OP and a radius to a point of contact, and at a point of the lesser arc the rest of two right angles; the triangle
# OTP is right-angled at T. So the angle to be made at the centre is XYZ itself when XYZ is less than a right angle
# (the chord subtends it at V on the greater arc), and EYZ, the rest of two right angles (E on XY produced), when XYZ
# is greater (at W on the lesser arc): the triangle OAQ right-angled at A with that angle at O gives OQ, the distance
# of every point sought from the centre. The point is found where the circle with centre O through Q meets LM: in two
# points when it cuts LM, in one (the foot of the perpendicular from O) when it touches it, in none when it neither
# cuts nor touches it. When XYZ is a right angle there is no point: at either arc TOP would be a right angle, and it
# is less than one (I.17).
#
# Each configuration is its own trace on its own figure: XYZ less and greater than a right angle, each with the circle
# through Q cutting LM and touching it (the boundary, stated as a given: the perpendicular OP from O on LM equal to
# OQ); and the limits, proved: XYZ a right angle, and the circle through Q neither cutting nor touching LM, with XYZ
# less and greater than a right angle. In the limits P is any point of LM from which tangents can be drawn, V any
# point of the greater arc TU and W any point of the lesser; each supposition that TU subtends XYZ at V, or at W,
# ends in the impossible.

O0, R0 = (0.5, 0.6), 0.18
DEG = {"less": 57.0, "right": 90.0, "greater": 123.0}
ANGLE = (["less than a right angle", "a right angle", "greater than a right angle"],
         "whether the given angle XYZ is less than, equal to or greater than a right angle")
MEETS = (["cuts LM", "touches LM", "neither cuts nor touches LM"],
         "whether the circle with centre O through Q meets the straight line LM")


def _figure(angle, line):
    """The given circle, straight line and angle. `line`: "cuts", "touches" or "misses", how LM stands to the circle
    with centre O and radius OQ (OA over the cosine of the angle at O, for placing LM only); LM keeps one direction
    and is moved off O."""
    o = O0
    a = (o[0] + R0 * math.cos(math.radians(100)), o[1] + R0 * math.sin(math.radians(100)))
    y = (0.06, 0.95)
    x = (y[0] + 0.25 * math.cos(math.radians(-20)), y[1] + 0.25 * math.sin(math.radians(-20)))
    z = (y[0] + 0.2 * math.cos(math.radians(DEG[angle] - 20)), y[1] + 0.2 * math.sin(math.radians(DEG[angle] - 20)))
    u = (0.85 / math.hypot(0.85, 0.03), -0.03 / math.hypot(0.85, 0.03))
    nrm = (u[1], -u[0])          # from O towards LM
    oq = R0 / math.cos(math.radians(DEG["less"]))
    d = {"cuts": 0.26, "touches": oq, "misses": 0.42}[line]
    foot = (o[0] + d * nrm[0], o[1] + d * nrm[1])
    L = (foot[0] - 0.36 * u[0], foot[1] - 0.36 * u[1])
    M = (foot[0] + 0.46 * u[0], foot[1] + 0.46 * u[1])
    g = {"O": pt("O", *o), "A": pt("A", *a), "L": pt("L", *L), "M": pt("M", *M),
         "X": pt("X", *x), "Y": pt("Y", *y), "Z": pt("Z", *z)}
    g.update(segs("LM", "YX", "YZ"))
    g["k"] = {"circle": ["O", "A"]}
    return g


def _open(g, angle):
    t = Trace(g)
    t.plan(ANGLE[0], {"less": ANGLE[0][0], "right": ANGLE[0][1], "greater": ANGLE[0][2]}[angle], ANGLE[1], {
        "less": "the angle XYZ is less than a right angle: the chord of contact is to subtend it on the greater arc, "
                "where the angle is half the angle at the centre",
        "right": "the angle XYZ is a right angle (given): whether a chord of contact can subtend it is to be examined",
        "greater": "the angle XYZ is greater than a right angle: the chord of contact is to subtend it on the lesser arc, "
                   "where the angle is the rest of two right angles from the angle on the greater arc"}[angle])
    return t


def _angle_to_make(t, angle):
    """The angle the triangle OAQ is to have at O: XYZ, or, XYZ being greater than a right angle, EYZ, E on XY
    produced beyond Y. Returns the angle's points (a point of one arm, the vertex, a point of the other) and, for
    EYZ, the step saying the angles XYZ, EYZ together equal two right angles."""
    X, Y, Z = (t.g(n) for n in "XYZ")
    if angle != "greater":
        return (Z, Y, X), None
    m = t.coords
    ray = t.produce(X, Y, "produce XY beyond Y")
    at = (m["Y"][0] + 0.8 * (m["Y"][0] - m["X"][0]), m["Y"][1] + 0.8 * (m["Y"][1] - m["X"][1]))
    E = t.step("g.point", [ray, X, Y], "take a point E on XY produced beyond Y", result=pt("E", *at),
               free="any point of XY produced beyond Y: the same angle EYZ")
    s = t.step("I.13", [Z, Y, X, E], "ZY stands on the straight line XE: the angles ZYX, ZYE together equal two right angles")
    return (Z, Y, E), s


def _triangle_OAQ(t, arms):
    """The triangle OAQ right-angled at A with the angle AOQ equal to the angle DCF (`arms`: D, C, F). Returns Q, the
    step saying the angle OAQ is right and the step saying the angle AOQ equals DCF."""
    O, A = t.g("O"), t.g("A")
    D, C, F = arms
    dn, cn, fn = (x.value["pt"] for x in arms)
    m = t.coords
    k0 = P.WANT["c.I23"]([O.value, A.value, D.value, C.value, F.value], "K")[0]
    w = P.sub(k0, m["O"])
    v1, v2 = P.sub(m[dn], m[cn]), P.sub(m[fn], m[cn])
    al = math.acos(P.dot(v1, v2) / (math.hypot(*v1) * math.hypot(*v2)))
    oq = math.dist(m["O"], m["A"]) / math.cos(al)
    q0 = P.add_at(m["O"], w, oq)
    Kr = free_point(t, "c.I23", [O, A, D, C, F], "K", f"at O on OA make the angle AOK equal to the angle {dn}{cn}{fn}",
                    past=[q0])
    t.step("g.join", [O, A], "join OA")
    # the perpendicular at A, on the side of OA where OK is
    left = P.cross(P.sub(m["A"], m["O"]), P.sub(q0, m["O"])) > 0
    Nr = free_point(t, "c.I11", [A, O, A] if left else [A, A, O], "N", "at A draw AN at right angles to OA",
                    avoid=[q0], past=[q0])
    Q = line_meet(t, A, Nr, O, Kr, "Q")
    rA = t.step("ax.trans", [t.step("fig.same_angle", [Nr, A, O, Q], "Q is on AN, so the angle OAQ is the angle OAN"),
                             pick(Nr, Nr.value["facts"][0])], "so the angle OAQ is a right angle")
    aQ = t.step("ax.trans", [t.step("fig.same_angle", [Kr, O, A, Q], "Q is on OK, so the angle AOQ is the angle AOK"),
                             pick(Kr, Kr.value["facts"][0])], f"so the angle AOQ equals the angle {dn}{cn}{fn}")
    return Q, rA, aQ


def _less_than_right(t, a, b, c, rB, why):
    """The triangle abc right-angled at b (rB): the step concluding that a right angle is greater than the angle
    acb (I.17)."""
    A_, B_, C_ = (t.points[n] for n in (a, b, c))
    s = t.step("I.17", [A_, B_, C_], f"the angles {a}{b}{c} and {a}{c}{b} of the triangle {a}{b}{c} are together less than "
               "two right angles")
    s = t.step("ax.subst", [s, rB], f"the angle {a}{b}{c} is a right angle", result=gt(["R", "R"], ["R", ang(a, c, b)]))
    return t.step("ax.cancel", [s], why)


def _point_on_line(t, line):
    """P where the circle with centre O through Q meets LM: of the two points where it cuts LM, the nearer to L; or,
    where it touches LM, the foot of the perpendicular from O. Returns P and the step or datum saying OP equals OQ."""
    O, Q, L, M = (t.points[n] for n in "OQLM")
    m = t.coords
    if line == "cuts":
        k2 = t.step("g.circle", [O, Q], "with centre O and distance OQ describe a circle")
        t.plan(MEETS[0], MEETS[0][0], MEETS[1],
               "the circle with centre O through Q cuts LM in two points: either is a point sought; take P, the nearer to L")
        oq = math.dist(m["O"], m["Q"])
        d = P.sub(m["M"], m["L"])
        n = math.hypot(*d)
        u_ = (d[0] / n, d[1] / n)
        f = P.dot(P.sub(m["O"], m["L"]), u_)
        foot = (m["L"][0] + f * u_[0], m["L"][1] + f * u_[1])
        h = math.sqrt(oq ** 2 - math.dist(foot, m["O"]) ** 2)
        p0 = (foot[0] - h * u_[0], foot[1] - h * u_[1])
        Pp = t.step("g.mark", [k2, t.g("sLM"), O, Q, L, M], "mark P where the circle meets LM", result=pt("P", *p0))
        eP = t.step("def.circle", [k2, O, Q, Pp], "P is on the circle with centre O through Q: OP equals OQ")
        t.step("g.join", [O, Pp], "join OP")
        return Pp, eP
    Pp = t.tool("c.I12", [O, L, M], "P", "from O draw OP perpendicular to the straight line LM")
    t.step("g.join", [O, Pp], "join OP")
    t.plan(MEETS[0], MEETS[0][1], MEETS[1],
           "the perpendicular OP from O on LM equals OQ (given): the circle with centre O through Q touches LM at P, the "
           "point sought")
    return Pp, t.g("h1")


def _tangents_at(t, Pp, eP, rA):
    """T, U on the circle with the angles POT, POU each equal to AOQ, on either side of OP: the triangles TOP, UOP
    are equal to AOQ (I.4), so PT, PU are at right angles to the radii OT, OU and touch the circle. Returns T, U, the
    steps saying PT, PU touch, and the steps saying the angles POT, POU equal AOQ."""
    O, A, Q = (t.points[n] for n in "OAQ")
    k = t.g("k")
    m = t.coords
    pts = {}
    for side, name in ((1, "T"), (-1, "U")):
        (aux,) = trace_fresh(t, 1, avoid="TUVW")
        ins = [O, Pp, Q, O, A] if side == 1 else [O, Pp, A, O, Q]
        cand = free_point(t, "c.I23", ins, aux, f"at O on OP make the angle PO{aux} equal to the angle AOQ, on the "
                          f"{'one' if side == 1 else 'other'} side of OP")
        j = t.step("g.join", [O, cand], f"join O{aux}")
        at = P.add_at(m["O"], P.sub(m[aux], m["O"]), math.dist(m["O"], m["A"]))
        T = t.step("g.mark", [k, j, O, A, O, cand], f"mark {name} where O{aux} meets the circle", result=pt(name, *at))
        eT = t.step("def.circle", [k, O, A, T], f"{name} is on the circle: O{name} equals OA")
        aT = t.step("ax.trans", [t.step("fig.same_angle", [cand, O, Pp, T], f"{name} is on O{aux}, so the angle PO{name} is the angle PO{aux}"),
                                 pick(cand, cand.value["facts"][0])], f"so the angle PO{name} equals the angle AOQ")
        cong = t.step("I.4", [eT, eP, aT], f"O{name}, OP equal OA, OQ and contain equal angles: the triangles {name}OP and AOQ are equal "
                      "in every respect")
        rT = t.step("ax.trans", [pick(cong, eq([ang("O", name, "P")], [ang("O", "A", "Q")])), rA],
                    f"so the angle O{name}P equals the angle OAQ, a right angle")
        jT = t.step("g.join", [Pp, T], f"join P{name}")
        touch = line_at_right_angles_to_radius_at_its_end_touches(t, k, O, A, T, Pp, jT, rT, "P", 0.5, to_radius=eT, on_T=None,
                                            reason=f"P{name} is at right angles to the radius O{name} at its end: it touches the circle at {name}")
        pts[name] = (T, aT, touch)
    (T, aT, tT), (U, aU, tU) = pts["T"], pts["U"]
    return T, U, tT, tU, aT, aU


def _on_arc(t, name, greater, why):
    """A point of the given circle on the greater arc TU (on the side of TU away from P) or on the lesser."""
    m = t.coords
    k, O, A = t.g("k"), t.points["O"], t.points["A"]
    th = math.atan2(m["P"][1] - m["O"][1], m["P"][0] - m["O"][0]) + (math.pi + 0.35 if greater else 0.3)
    r = math.dist(m["O"], m["A"])
    at = (m["O"][0] + r * math.cos(th), m["O"][1] + r * math.sin(th))
    return t.step("g.point", [k, O, A], why, result=pt(name, *at),
                  free=f"any point of the {'greater' if greater else 'lesser'} arc TU: the same argument")


def _construct(angle, line):
    g = _figure(angle, line)
    if line == "touches":
        g["h1"] = eq([seg("O", "P")], [seg("O", "Q")])
    t = _open(g, angle)
    arms, s13 = _angle_to_make(t, angle)
    Q, rA, aQ = _triangle_OAQ(t, arms)
    Pp, eP = _point_on_line(t, line)
    T, U, tT, tU, aT, aU = _tangents_at(t, Pp, eP, rA)
    O, k, A = t.points["O"], t.g("k"), t.points["A"]
    # the angle TOU at the centre is double the angle AOQ
    w = t.step("fig.ang_sum", [T, O, U, Pp], "OP lies within the angle TOU: it is made up of the angles TOP, POU")
    w = t.step("ax.subst", [w, aT], "the angle TOP equals the angle AOQ", out=ang("P", "O", "T"))
    w = t.step("ax.subst", [w, aU], "and so does the angle POU: the angle TOU is twice the angle AOQ", out=ang("P", "O", "U"))
    if angle == "less":
        w = t.step("ax.subst", [w, aQ], "the angle AOQ equals the angle XYZ", out=ang("A", "O", "Q"))
        w = t.step("ax.subst", [w, aQ], "and again: the angle TOU is twice the angle XYZ", out=ang("A", "O", "Q"))
        V = _on_arc(t, "V", True, "take any point V of the circle on the side of TU away from P, on the greater arc")
        c = angle_at_centre_double_angle_at_circumference(t, k, O, A, V, T, U, reason="the angle TOU at the centre is double the angle TVU at the circumference on the same base")
        s = t.step("ax.trans", [c, w], "both are double: twice the angle TVU is twice the angle XYZ")
        s = t.step("ax.halves", [s], "halves of equals are equal: the chord of contact TU subtends at V an angle equal to XYZ")
        g["goal"] = [tT.value, tU.value, s.value]
        return g, t
    W = _on_arc(t, "W", False, "take any point W of the circle on the same side of TU as P, on the lesser arc")
    c = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(
        t, k, O, A, W, T, U, reason="the angle TOU at the centre together with twice the angle TWU on the lesser arc equals four right angles")
    s = t.step("ax.subst", [c, w], "the angle TOU is twice the angle AOQ: twice the angle AOQ and twice the angle TWU together equal "
               "four right angles", out=ang("T", "O", "U"))
    s = t.step("ax.halves", [s], "halves of equals are equal: the angles AOQ, TWU together equal two right angles")
    s = t.step("ax.subst", [s, aQ], "the angle AOQ equals the angle EYZ: the angles EYZ, TWU together equal two right angles",
               out=ang("A", "O", "Q"))
    s = t.step("ax.trans", [s, s13], "and the angles XYZ, EYZ together equal two right angles: so the angles EYZ, TWU together "
               "equal the angles XYZ, EYZ together")
    s = t.step("ax.cancel", [s], "take the angle EYZ from both: the chord of contact TU subtends at W an angle equal to XYZ")
    g["goal"] = [tT.value, tU.value, s.value]
    return g, t


def _impossible(angle, line):
    """No point of LM is a point sought: P any point of LM without the circle, its tangents PT, PU (III.17), V any
    point of the greater arc TU and W any point of the lesser; TU subtends XYZ neither at V nor at W."""
    g = _figure(angle, line)
    if angle == "right":
        g["h1"] = eq([ang("X", "Y", "Z")], ["R"])
    t = _open(g, angle)
    m = t.coords
    O, A, L, M = (t.g(n) for n in "OALM")
    k = t.g("k")
    if angle != "right":
        arms, s13 = _angle_to_make(t, angle)
        Q, rA, aQ = _triangle_OAQ(t, arms)
        kQ = t.step("g.circle", [O, Q], "with centre O and distance OQ describe a circle")
        t.plan(MEETS[0], MEETS[0][2], MEETS[1],
               "the circle with centre O through Q neither cuts nor touches LM: whether any point of LM is a point sought "
               "is to be examined")
    at = (m["L"][0] + 0.55 * (m["M"][0] - m["L"][0]), m["L"][1] + 0.55 * (m["M"][1] - m["L"][1]))
    Pp = t.step("g.point", [t.g("sLM"), L, M], "take any point P of the straight line LM" +
                (" without the circle" if angle == "right" else ""), result=pt("P", *at),
                free="any point of the straight line LM, produced either way: the same argument" if angle != "right" else
                "any point of the straight line LM without the circle (from a point within it or on it no two straight lines "
                "touch the circle): the same argument")
    jOP = t.step("g.join", [O, Pp], "join OP")
    if angle != "right":
        G0 = P.add_at(m["O"], P.sub(m["P"], m["O"]), math.dist(m["O"], m["Q"]))
        G = t.step("g.mark", [kQ, jOP, O, Q, O, Pp], "mark G where OP meets the circle with centre O through Q",
                   result=pt("G", *G0))
        eG = t.step("def.circle", [kQ, O, Q, G], "G is on the circle with centre O through Q: OG equals OQ")
        s = t.step("ax.whole_part_seg", [O, G, Pp], "G is between O and P: OP is greater than OG")
        gP = t.step("ax.subst", [s, eG], "OG equals OQ: so OP is greater than OQ", out=seg("O", "G"))
    (T, rT, tT, eT), (U, rU, tU, eU) = tangents_drawn_from_point_without_circle(
        t, k, O, A, Pp, names="TU", reason="from P, without the circle, draw the two straight lines PT, PU touching it")
    for a, b in (("O", "T"), ("O", "U")):
        t.step("g.join", [t.points[a], t.points[b]], f"join {a}{b}")
    eTU = t.step("ax.trans", [eT, eU], "OT and OU both equal the radius OA: they are equal")
    ePT = right_triangles_hypotenuse_and_side(t, rT, rU, None, eTU,
                                              "the triangles OTP, OUP are right-angled at T and U, with the hypotenuse OP "
                                              "common and OT equal to OU: PT equals PU")
    cm = t.step("ax.common", [O, Pp], "OP is common to the triangles OTP, OUP")
    aTU = t.step("I.8", [eTU, cm, ePT], "OT, OP equal OU, OP, and the base PT equals the base PU: the angle TOP equals the angle UOP")
    w = t.step("fig.ang_sum", [T, O, U, Pp], "OP lies within the angle TOU: it is made up of the angles TOP, POU")
    w = t.step("ax.subst", [w, aTU], "the angle POU equals the angle TOP: the angle TOU is twice the angle TOP", out=ang("P", "O", "U"))
    lt = _less_than_right(t, "P", "T", "O", rT, "take a right angle from both: the angle TOP is less than a right angle")
    # V on the greater arc: the angle TVU equals the angle TOP
    V = _on_arc(t, "V", True, "take any point V of the circle on the side of TU away from P, on the greater arc")
    c = angle_at_centre_double_angle_at_circumference(t, k, O, A, V, T, U, reason="the angle TOU at the centre is double the angle TVU at the circumference on the same base")
    s = t.step("ax.trans", [c, w], "both equal the angle TOU: twice the angle TVU is twice the angle TOP")
    aV = t.step("ax.halves", [s], "halves of equals are equal: the angle TVU equals the angle TOP")
    # W on the lesser arc: the angles TOP, TWU together equal two right angles
    W = _on_arc(t, "W", False, "take any point W of the circle on the same side of TU as P, on the lesser arc")
    c = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(
        t, k, O, A, W, T, U, reason="the angle TOU at the centre together with twice the angle TWU on the lesser arc equals four right angles")
    s = t.step("ax.subst", [c, w], "the angle TOU is twice the angle TOP: twice the angle TOP and twice the angle TWU together equal "
               "four right angles", out=ang("T", "O", "U"))
    aW = t.step("ax.halves", [s], "halves of equals are equal: the angles TOP, TWU together equal two right angles")
    names = "OAPTUVWXYZ" + ("" if angle == "right" else "Q") + ("E" if angle == "greater" else "")
    fig = {n: pt(n, *m[n]) for n in names}
    fig.update(segs("OP", "OT", "OU", "PT", "PU", "YX", "YZ", "VT", "VU", "WT", "WU"))
    if angle != "right":
        fig.update(segs("OA", "AQ", "OQ"))
    fig["k"] = {"circle": ["O", "A"]}
    supV, supW = eq([ang("T", "V", "U")], [ang("X", "Y", "Z")]), eq([ang("T", "W", "U")], [ang("X", "Y", "Z")])
    sV, sW = ("suppose the chord of contact TU subtended at V an angle equal to XYZ",
              "suppose the chord of contact TU subtended at W an angle equal to XYZ")
    if angle == "right":
        def at_V(sub, sup, args):
            s = sub.step("ax.trans", [args[0], sup], "the angle TOP would equal the angle TVU, which would equal XYZ")
            s = sub.step("ax.trans", [s, args[1]], "and XYZ is a right angle: the angle TOP would be a right angle")
            sub.step("ax.absurd", [s, args[2]], "but the angle TOP is less than a right angle: impossible")

        def at_W(sub, sup, args):
            s = sub.step("ax.subst", [args[0], sup], "the angles TOP, XYZ would together equal two right angles", out=ang("T", "W", "U"))
            s = sub.step("ax.subst", [s, args[1]], "XYZ is a right angle: the angle TOP and a right angle would together equal "
                         "two right angles", out=ang("X", "Y", "Z"))
            s = sub.step("ax.cancel", [s], "take a right angle from both: the angle TOP would be a right angle")
            sub.step("ax.absurd", [s, args[2]], "but the angle TOP is less than a right angle: impossible")
        h = t.g("h1")
        nV = t.suppose(supV, fig, [aV, h, lt], sV, at_V)
        nW = t.suppose(supW, fig, [aW, h, lt], sW, at_W)
    else:
        ltQ = _less_than_right(t, "Q", "A", "O", rA, "take a right angle from both: the angle AOQ is less than a right angle")
        both = t.step("ax.add_unequal", [lt, ltQ], "add the unequals: the angles TOP, AOQ together are less than two right angles")
        rr = t.step("ax.trans", [rT, rA], "the angles OTP, OAQ are right angles: they are equal")

        def equal_triangles(sub, e, args):
            """The angle TOP equal to AOQ (e): the triangles OTP, OAQ are equal (I.26), so OP would equal OQ."""
            Ox, Tx, Px, Ax, Qx = (sub.g(n) for n in "OTPAQ")
            k26 = sub.step("I.26", [e, args[0], args[1], Ox, Tx, Px, Ox, Ax, Qx],
                           "the triangles OTP, OAQ have the angles at O equal, the angles at T and A right, and OT, OA between "
                           "them equal: they would be equal in every respect, and OP would equal OQ")
            sub.step("ax.absurd", [pick(k26, eq([seg("O", "P")], [seg("O", "Q")])), args[2]],
                     "but OP is greater than OQ: impossible")

        def two_rights(sub, s, both_):
            sub.step("ax.absurd", [s, both_], "but the angles TOP, AOQ together are less than two right angles: impossible")

        common = [rr, eT, gP]
        if angle == "less":
            def at_V(sub, sup, args):
                s = sub.step("ax.trans", [args[3], sup], "the angle TOP would equal the angle TVU, which would equal XYZ")
                s = sub.step("ax.trans", [s, args[4]], "and XYZ equals the angle AOQ: the angle TOP would equal the angle AOQ")
                equal_triangles(sub, s, args)

            def at_W(sub, sup, args):
                s = sub.step("ax.subst", [args[3], sup], "the angles TOP, XYZ would together equal two right angles", out=ang("T", "W", "U"))
                s = sub.step("ax.subst", [s, args[4]], "XYZ equals the angle AOQ: the angles TOP, AOQ would together equal two "
                             "right angles", out=ang("X", "Y", "Z"))
                two_rights(sub, s, args[5])
            nV = t.suppose(supV, fig, common + [aV, aQ], sV, at_V)
            nW = t.suppose(supW, fig, common + [aW, aQ, both], sW, at_W)
        else:
            def at_V(sub, sup, args):
                s = sub.step("ax.trans", [args[3], sup], "the angle TOP would equal the angle TVU, which would equal XYZ")
                s = sub.step("ax.subst", [args[4], s], "the angles XYZ, EYZ together equal two right angles: so would the angles "
                             "TOP, EYZ", out=ang("X", "Y", "Z"))
                s = sub.step("ax.subst", [s, args[5]], "EYZ equals the angle AOQ: the angles TOP, AOQ would together equal two "
                             "right angles", out=ang("E", "Y", "Z"))
                two_rights(sub, s, args[6])

            def at_W(sub, sup, args):
                s = sub.step("ax.subst", [args[3], sup], "the angles TOP, XYZ would together equal two right angles", out=ang("T", "W", "U"))
                s = sub.step("ax.trans", [s, args[4]], "and so do the angles XYZ, EYZ: the angles TOP, XYZ would equal the angles "
                             "XYZ, EYZ together")
                s = sub.step("ax.cancel", [s], "take the angle XYZ from both: the angle TOP would equal the angle EYZ")
                s = sub.step("ax.trans", [s, args[5]], "which equals the angle AOQ: the angle TOP would equal the angle AOQ")
                equal_triangles(sub, s, args)
            nV = t.suppose(supV, fig, common + [aV, s13, aQ, both], sV, at_V)
            nW = t.suppose(supW, fig, common + [aW, s13, aQ], sW, at_W)
    t.goal = [nV.value, nW.value]
    return t


def solve():
    g, t1 = _construct("less", "cuts")
    out = [("chord_of_contact_on_the_greater_arc", t1)]
    for angle, line, name in (("less", "touches", "chord_of_contact_on_the_greater_arc_circle_touching"),
                              ("greater", "cuts", "chord_of_contact_on_the_lesser_arc"),
                              ("greater", "touches", "chord_of_contact_on_the_lesser_arc_circle_touching")):
        g2, t2 = _construct(angle, line)
        t2.goal = g2["goal"]
        out.append((name, t2))
    out += [("no_point_when_the_angle_is_right", _impossible("right", "cuts")),
            ("no_point_when_the_circle_misses_the_line", _impossible("less", "misses")),
            ("no_point_when_the_circle_misses_the_line_angle_greater", _impossible("greater", "misses"))]
    return g, out
