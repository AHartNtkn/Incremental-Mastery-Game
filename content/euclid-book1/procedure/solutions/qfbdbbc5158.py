KIND = "construction"


def _figure():
    """The circle with centre O through A, the straight line LM, the angle XYZ (acute, 57°), placed so that the
    circle with centre O and radius OA / cos XYZ cuts LM."""
    o, r = (0.5, 0.6), 0.18
    a = (o[0] + r * math.cos(math.radians(100)), o[1] + r * math.sin(math.radians(100)))
    y = (0.06, 0.95)
    x = (y[0] + 0.25 * math.cos(math.radians(-20)), y[1] + 0.25 * math.sin(math.radians(-20)))
    z = (y[0] + 0.2 * math.cos(math.radians(37)), y[1] + 0.2 * math.sin(math.radians(37)))
    g = {"O": pt("O", *o), "A": pt("A", *a), "L": pt("L", 0.1, 0.35), "M": pt("M", 0.95, 0.32),
         "X": pt("X", *x), "Y": pt("Y", *y), "Z": pt("Z", *z)}
    g.update(segs("LM", "YX", "YZ"))
    g["k"] = {"circle": ["O", "A"]}
    return g


def solve():
    g = _figure()
    t = Trace(g)
    O, A, L, M, X, Y, Z = (t.g(n) for n in "OALMXYZ")
    k = t.g("k")
    m = t.coords
    t.plan(["the angle less than a right angle", "the angle a right angle", "the angle greater than a right angle"],
           "the angle less than a right angle", "whether the given angle XYZ is acute, right or obtuse",
           "the angle XYZ is less than a right angle: the chord is to subtend it at the circumference on the greater arc, "
           "and the angle at the centre on the chord is double it")
    # the right-angled triangle OAQ with the angle AOQ equal to XYZ: OQ is how far P must be from the centre
    al = math.radians(57)
    ua = (m["A"][0] - 0.5, m["A"][1] - 0.6)
    turn = lambda v, d: (v[0] * math.cos(d) - v[1] * math.sin(d), v[0] * math.sin(d) + v[1] * math.cos(d))
    q0 = turn(ua, -al)
    q0 = (0.5 + q0[0] / math.cos(al), 0.6 + q0[1] / math.cos(al))
    Kr = free_point(t, "c.I23", [O, A, Z, Y, X], "K", "at O on OA make the angle AOK equal to the angle XYZ", past=[q0])
    t.step("g.join", [O, A], "join OA")
    Nr = free_point(t, "c.I11", [A, O, A], "N", "at A draw AN at right angles to OA", avoid=[q0], past=[q0])
    Q = line_meet(t, A, Nr, O, Kr, "Q")
    rA = t.step("ax.trans", [t.step("fig.same_angle", [Nr, A, O, Q], "Q is on AN, so the angle OAQ is the angle OAN"),
                             pick(Nr, Nr.value["facts"][0])], "so the angle OAQ is a right angle")
    aQ = t.step("ax.trans", [t.step("fig.same_angle", [Kr, O, A, Q], "Q is on OK, so the angle AOQ is the angle AOK"),
                             pick(Kr, Kr.value["facts"][0])], "so the angle AOQ equals the angle XYZ")
    # the circle with centre O through Q meets LM at P
    k2 = t.step("g.circle", [O, Q], "with centre O and distance OQ describe a circle")
    t.plan(["cuts LM", "touches LM", "neither cuts nor touches LM"], "cuts LM",
           "whether the circle with centre O and radius OQ meets the straight line LM",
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
    # at O on OP, on either side, the angle equal to AOQ; its arm meets the first circle at T, at U
    pts = {}
    for side, name in ((1, "T"), (-1, "U")):
        (aux,) = trace_fresh(t, 1, avoid="TUV")
        ins = [O, Pp, Q, O, A] if side == 1 else [O, Pp, A, O, Q]
        cand = free_point(t, "c.I23", ins, aux, f"at O on OP make the angle PO{aux} equal to the angle AOQ, on the "
                          f"{'one' if side == 1 else 'other'} side of OP")
        j = t.step("g.join", [O, cand], f"join O{aux}")
        w = P.sub(m[aux], m["O"])
        r = math.dist(m["O"], m["A"])
        at = (m["O"][0] + r * w[0] / math.hypot(*w), m["O"][1] + r * w[1] / math.hypot(*w))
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
    # the angle TOU at the centre is double the angle XYZ
    w = t.step("fig.ang_sum", [T, O, U, Pp], "OP lies within the angle TOU: it is made up of the angles TOP, POU")
    w = t.step("ax.subst", [w, aT], "the angle TOP equals the angle AOQ", out=ang("P", "O", "T"))
    w = t.step("ax.subst", [w, aU], "and so does the angle POU: the angle TOU is twice the angle AOQ", out=ang("P", "O", "U"))
    w = t.step("ax.subst", [w, aQ], "the angle AOQ equals the angle XYZ", out=ang("A", "O", "Q"))
    w = t.step("ax.subst", [w, aQ], "and again: the angle TOU is twice the angle XYZ", out=ang("A", "O", "Q"))
    # a point V of the circle on the greater arc
    th = math.atan2(m["P"][1] - 0.6, m["P"][0] - 0.5) + math.pi + 0.35
    v0 = (0.5 + 0.18 * math.cos(th), 0.6 + 0.18 * math.sin(th))
    V = t.step("g.point", [k, O, A], "take any point V of the circle on the side of TU away from P", result=pt("V", *v0),
               free="any point of the greater arc TU: the same argument")
    c = angle_at_centre_double_angle_at_circumference(t, k, O, A, V, T, U, reason="the angle TOU at the centre is double the angle TVU at the circumference on the same base")
    s = t.step("ax.trans", [c, w], "both are double: twice the angle TVU is twice the angle XYZ")
    s = t.step("ax.halves", [s], "halves of equals are equal: the chord of contact TU subtends at V an angle equal to XYZ")
    g["goal"] = [tT.value, tU.value, s.value]
    return g, [("angle_at_the_centre_double", t)]
