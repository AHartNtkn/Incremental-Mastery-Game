KIND = "relation"

# Where the figure lies decides the steps. If C is on the circle, the right angle CDE stands on CE, so E itself is the
# end of the diameter through C. Otherwise O is not on CD (DE would not meet the circle again), and where O lies
# against DE decides how the angle DEG between DE and EF is found: on C's side (the angle CDO acute, always so when
# C is within the circle), on the other side (the angle CDO obtuse), or on DE itself (the angle CDO right; then DE
# is the diameter through D and G falls at E). C on the circle and O on DE never happen together: CE and DE would
# both pass through O and E, so C would be on DE, at right angles to CD at D.
WHERE = (["C on the circle", "C and O on one side of DE", "C and O on opposite sides of DE", "O on DE"],
         "where C lies: on the circle, or else where the centre O lies against DE: on C's side of it (the angle CDO "
         "acute: always so when C is within the circle), on the other side (the angle CDO obtuse), or on DE itself "
         "(the angle CDO right)")


def solve():
    g, t = _figure((0.6, 0.42))
    _general(t, "same")
    g2, t2 = _figure((0.04, 0.5))
    _general(t2, "opposite")
    return g, [("diameter_through_D", t), ("diameter_through_D", t2),
               ("diameter_through_D", _on_DE()), ("diameter_through_C", _on_circle())]


def _at(deg):
    """The point of the circle about (0.5, 0.5) with radius 0.3 at `deg` degrees."""
    return (0.5 + 0.3 * math.cos(math.radians(deg)), 0.5 + 0.3 * math.sin(math.radians(deg)))


def _figure(C0, data=None, c_on=False, goal=None):
    """The circle about O through D (D at 210 degrees), C at C0; E where DE, at right angles to CD, meets the circle
    again; EF parallel to CD. `data`: a stated straight line (a boundary); `c_on`: C stated on the circle."""
    O0, D0 = (0.5, 0.5), _at(210)
    w = (-(D0[1] - C0[1]), D0[0] - C0[0])
    n = math.hypot(*w)
    w = (w[0] / n, w[1] / n)
    s = -2 * ((D0[0] - O0[0]) * w[0] + (D0[1] - O0[1]) * w[1])    # DE at right angles to CD meets the circle again
    E0 = (D0[0] + s * w[0], D0[1] + s * w[1])
    F0 = (E0[0] + 0.3 * (C0[0] - D0[0]), E0[1] + 0.3 * (C0[1] - D0[1]))   # EF parallel to CD
    k = {"circle": ["O", "D"]}
    g = {"O": pt("O", *O0), "C": dict(pt("C", *C0), on=[k]) if c_on else pt("C", *C0), "D": pt("D", *D0),
         "E": dict(pt("E", *E0), on=[k]), "F": pt("F", *F0)}
    g.update(segs("CD", "DE", "EF"))
    g.update(k=k, h1=eq([ang("C", "D", "E")], ["R"]), h2=P.par("CD", "EF"))
    if data:
        g["l1"] = data
    g["goal"] = goal or eq([seg("O", "C")], [seg("O", "K")])
    return g, setup(g)[0]


def _general(t, side):
    """C off the circle and O off DE: DO produced meets EF at G, the other end of the diameter through D."""
    O, C, D, E, F = (t.g(x) for x in "OCDEF")
    if side == "same":
        t.plan(WHERE[0], WHERE[0][1], WHERE[1], "C is not on the circle, and C and the centre O lie on the same side of DE")
    else:
        t.plan(WHERE[0], WHERE[0][2], WHERE[1], "C is not on the circle, and C and the centre O lie on opposite sides of DE")
    K = line_meet(t, C, O, E, F, "K")
    gn = trace_fresh(t, 1, prefer="G")[0]
    G = line_meet(t, D, O, E, F, gn)
    t.step("g.join", [O, E], "join OE")
    if side == "same":
        s1 = t.step("I.29.int", [t.g("h2"), D, C, F, G, D, E],
                    f"DE falls on the parallels CD and E{gn}: the interior angles CDE, DE{gn} on one side together equal two right angles")
        s2 = t.step("ax.subst", [s1, t.g("h1")], f"the angle CDE is a right angle: so a right angle and the angle DE{gn} together equal two right angles",
                    out=ang("C", "D", "E"))
        s3 = t.step("ax.cancel", [s2], f"take one right angle from both: the angle DE{gn} is a right angle")
    else:
        s1 = t.step("I.29.alt", [t.g("h2"), C, D, F, G, D, E],
                    f"DE falls on the parallels CD and E{gn}: the alternate angles CDE, DE{gn} are equal")
        s3 = t.step("ax.trans", [t.g("h1"), s1], f"the angle CDE is a right angle: so the angle DE{gn} is a right angle")
    r1 = t.step("def.circle", [t.g("k"), O, D, E], "E is on the circle with centre O: OE equals OD")
    i1 = t.step("I.5", [r1], "OD equals OE: the base angles ODE and OED of the triangle ODE are equal")
    w1 = t.step("fig.ang_sum", [D, E, G, O], f"O is on D{gn}, within the angle DE{gn}: the angle DE{gn} is the angles DEO, OE{gn} together")
    w2 = t.step("ax.trans", [w1, s3], f"so the angles DEO, OE{gn} together equal a right angle")
    a1 = t.step("I.32.sum", [D, E, G], f"the three angles of the triangle DE{gn} together equal two right angles")
    x1 = t.step("fig.same_angle", [G, D, E, O], f"O is on D{gn}, so the angle {gn}DE is the angle ODE")
    x2 = t.step("fig.same_angle", [D, G, E, O], f"O is on {gn}D, so the angle D{gn}E is the angle O{gn}E")
    a2 = t.step("ax.subst", [a1, s3], f"the angle DE{gn} is a right angle: so the angles ED{gn}, D{gn}E and a right angle together equal two right angles",
                out=ang("D", "E", gn))
    a3 = t.step("ax.cancel", [a2], f"take one right angle from both: the angles ED{gn}, D{gn}E together equal a right angle")
    a4 = t.step("ax.subst", [a3, x1], f"the angle ED{gn} is the angle EDO", out=ang("E", "D", gn))
    a5 = t.step("ax.subst", [a4, x2], f"and the angle D{gn}E is the angle O{gn}E: the angles EDO, O{gn}E together equal a right angle",
                out=ang("D", gn, "E"))
    a6 = t.step("ax.trans", [a5, w2], f"so the angles EDO, O{gn}E together equal the angles DEO, OE{gn} together")
    a7 = t.step("ax.subtract", [a6, i1], f"take away the equal angles EDO and DEO: the angle O{gn}E equals the angle OE{gn}",
                result=eq([ang("O", gn, "E")], [ang("O", "E", gn)]))
    e1 = t.step("I.6", [a7], f"the angles O{gn}E and OE{gn} of the triangle OE{gn} are equal, so the sides OE and O{gn} opposite them are equal")
    e2 = t.step("ax.trans", [r1, e1], f"OD and O{gn} both equal OE, so OD equals O{gn}")
    v = t.step("I.15", [D, G, C, K, O], f"D{gn} and CK cut one another at O: the vertical angles DOC and {gn}OK are equal")
    p1 = t.step("I.29.alt", [t.g("h2"), C, D, E, K, D, G],
                f"D{gn} falls on the parallels CD and {gn}K: the alternate angles CD{gn} and D{gn}K are equal")
    y1 = t.step("fig.same_angle", [G, D, C, O], f"O is on D{gn}, so the angle CD{gn} is the angle CDO")
    y2 = t.step("fig.same_angle", [D, G, K, O], f"O is on {gn}D, so the angle D{gn}K is the angle O{gn}K")
    p2 = t.step("ax.subst", [p1, y1], f"so the angle CDO equals the angle D{gn}K", out=ang("C", "D", gn))
    p3 = t.step("ax.subst", [p2, y2], f"and so equals the angle O{gn}K", out=ang("D", gn, "K"))
    t.step("I.26.asa", [p3, v, e2, D, O, C, G, O, K],
           f"the triangles DOC and {gn}OK have the angles at D and {gn} equal, the angles at O equal, and the sides DO and {gn}O "
           "between them equal: so OC equals OK. EF passes through the point K on CO produced at which OK equals OC, "
           "which is the same wherever D is taken")


def _on_DE():
    """The boundary between the two: the centre O on DE (stated), so the angle CDO is right. DE is itself the diameter
    through D, and the triangles DOC and EOK are compared directly."""
    D0 = _at(210)
    u = ((D0[1] - 0.5) / 0.3, -(D0[0] - 0.5) / 0.3)       # at right angles to OD at D
    g, t = _figure((D0[0] + 0.25 * u[0], D0[1] + 0.25 * u[1]), data=P.line_fact("D", "O", "E"))
    O, C, D, E, F = (t.g(x) for x in "OCDEF")
    t.plan(WHERE[0], WHERE[0][3], WHERE[1], "the centre O is on DE (given)")
    K = line_meet(t, C, O, E, F, "K")
    r1 = t.step("def.circle", [t.g("k"), O, D, E], "E is on the circle with centre O: OE equals OD")
    v = t.step("I.15", [D, E, C, K, O], "DE and CK cut one another at O: the vertical angles DOC and EOK are equal")
    p1 = t.step("I.29.alt", [t.g("h2"), C, D, F, K, D, E],
                "DE falls on the parallels CD and EK: the alternate angles CDE and DEK are equal")
    y1 = t.step("fig.same_angle", [E, D, C, O], "O is on DE, so the angle CDE is the angle CDO")
    y2 = t.step("fig.same_angle", [D, E, K, O], "O is on ED, so the angle DEK is the angle OEK")
    p2 = t.step("ax.subst", [p1, y1], "so the angle CDO equals the angle DEK", out=ang("C", "D", "E"))
    p3 = t.step("ax.subst", [p2, y2], "and so equals the angle OEK", out=ang("D", "E", "K"))
    t.step("I.26.asa", [p3, v, r1, D, O, C, E, O, K],
           "the triangles DOC and EOK have the angles at D and E equal, the angles at O equal, and the sides DO and EO "
           "between them equal: so OC equals OK. EF passes through the point K on CO produced at which OK equals OC, "
           "which is the same wherever D is taken")
    t.goal = g["goal"]
    return t


def _on_circle():
    """The boundary C on the circle (stated): the right angle CDE at the circumference stands on CE, so CE is the
    diameter through C and E is its other end."""
    goal = [P.line_fact("C", "O", "E"), eq([seg("O", "C")], [seg("O", "E")])]
    g, t = _figure(_at(300), c_on=True, goal=goal)
    O, C, D, E = (t.g(x) for x in "OCDE")
    t.plan(WHERE[0], WHERE[0][0], WHERE[1], "C is on the circle (given)")
    right_angle_at_circumference_stands_on_diameter(
        t, t.g("k"), O, D, D, C, E, t.g("h1"),
        reason="the angle CDE at the circumference is a right angle: CE passes through the centre O, so E is on CO produced")
    rC = t.step("def.circle", [t.g("k"), O, D, C], "C is on the circle with centre O: OC equals OD")
    rE = t.step("def.circle", [t.g("k"), O, D, E], "E is on the circle with centre O: OE equals OD")
    t.step("ax.trans", [rC, rE], "OC and OE both equal OD, so OC equals OE. EF passes through E, the point on CO "
           "produced at which OE equals OC, which is the same wherever D is taken")
    t.goal = goal
    return t
