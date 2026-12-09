KIND = "relation"


SIDES = (["same", "opposite"], "whether the fixed point C and the centre O lie on the same side of DE (the angle "
         "CDO acute: always so when C is within the circle) or on opposite sides (the angle CDO obtuse)")


def solve():
    g, t = _figure((0.6, 0.42))
    _trace(t, "same")
    g2, t2 = _figure((0.04, 0.5))
    _trace(t2, "opposite")
    return g, [("diameter_through_D", t), ("diameter_through_D", t2)]


def _figure(C0):
    import math
    O0, r = (0.5, 0.5), 0.3
    th = math.radians(210)
    D0 = (O0[0] + r * math.cos(th), O0[1] + r * math.sin(th))
    w = (-(D0[1] - C0[1]), D0[0] - C0[0])
    n = math.hypot(*w)
    w = (w[0] / n, w[1] / n)
    s = -2 * ((D0[0] - O0[0]) * w[0] + (D0[1] - O0[1]) * w[1])    # DE at right angles to CD meets the circle again
    E0 = (D0[0] + s * w[0], D0[1] + s * w[1])
    F0 = (E0[0] + 0.3 * (C0[0] - D0[0]), E0[1] + 0.3 * (C0[1] - D0[1]))   # EF parallel to CD
    k = {"circle": ["O", "D"]}
    g = {"O": pt("O", *O0), "C": pt("C", *C0), "D": pt("D", *D0), "E": dict(pt("E", *E0), on=[k]),
         "F": pt("F", *F0)}
    g.update(segs("CD", "DE", "EF"))
    g.update(k=k, h1=eq([ang("C", "D", "E")], ["R"]), h2=P.par("CD", "EF"),
             goal=eq([seg("O", "C")], [seg("O", "K")]))
    t = setup(g)[0]
    return g, t


def _trace(t, side):
    O, C, D, E, F = (t.g(x) for x in "OCDEF")
    t.step("rec.side", [D, E, C, O], f"C and the centre O lie on {'the same side' if side == 'same' else 'opposite sides'} "
           "of DE", decision=SIDES)
    K = line_meet(t, C, O, E, F, "K")
    gn = fresh_names(t, 1)[0]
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
