KIND = "locus"

# Two fixed straight lines meeting at O; the straight line of the given length in two positions, CD and FG, its
# ends on the fixed lines; the perpendiculars to the fixed lines at C and D meet at E, at F and G at H. The circle
# is the one with centre O through E: OH equals OE. CD is in the first position: the angle COD acute, and the angle
# at each end acute. FG is in a position of each kind the
# figure has: like CD; with the angle at one end obtuse; with G on DO produced beyond O, so that the angle FOG is
# obtuse; or with F and G on CO and DO produced beyond O, so that FOG is the angle vertically opposite COD.

CONFIG = (["inside", "outside", "opposite"],
          "where the straight line from the middle point of OZ to Z falls with respect to the angle that the ends of the "
          "line subtend there: within it (the angles at the ends acute and the angle at O acute), outside it (the angle "
          "at one end obtuse) or within the angle vertically opposite (the angle at O obtuse)")


def _figure(of, og):
    import math
    O0 = (0.12, 0.18)
    t1, t2 = math.radians(6), math.radians(68)
    u, w = (math.cos(t1), math.sin(t1)), (math.cos(t2), math.sin(t2))
    at = lambda d, k: (O0[0] + k * d[0], O0[1] + k * d[1])

    def meet(p, q):
        # the perpendiculars to OU at p and to OV at q: x.u = p.u, x.w = q.w
        a1, a2 = (p[0] - O0[0]) * u[0] + (p[1] - O0[1]) * u[1], (q[0] - O0[0]) * w[0] + (q[1] - O0[1]) * w[1]
        det = u[0] * w[1] - u[1] * w[0]
        return (O0[0] + (a1 * w[1] - a2 * u[1]) / det, O0[1] + (u[0] * a2 - w[0] * a1) / det)
    m = {"O": O0, "C": at(u, 0.36), "D": at(w, 0.3), "F": at(u, of), "G": at(w, og)}
    L = math.dist(m["C"], m["D"])
    assert abs(math.dist(m["F"], m["G"]) - L) < 1e-9
    m["E"], m["H"] = meet(m["C"], m["D"]), meet(m["F"], m["G"])
    g = {k: pt(k, *v) for k, v in m.items()}
    # the fixed straight lines drawn through O, C, F and through O, D, G
    g.update(segs("CF" if of < 0 else "OC", "DG" if og < 0 else "OG", "CD", "CE", "DE", "FG", "FH", "GH"))
    g.update(l1=P.line_fact(*P.order_on_line("OFC", m)), l2=P.line_fact(*P.order_on_line("ODG", m)),
             h1=eq([seg("C", "D")], [seg("F", "G")]),
             h2=eq([ang("O", "C", "E")], ["R"]), h3=eq([ang("O", "D", "E")], ["R"]),
             h4=eq([ang("O", "F", "H")], ["R"]), h5=eq([ang("O", "G", "H")], ["R"]))
    return g


def _position(t, X, Y, Z, rX, rY, nm):
    """The straight line XY with its ends on the fixed lines, the perpendiculars meeting at Z: the middle point N
    of OZ is as far from X and Y as from O, and the angle NXY with the angle the fixed lines make at O (XOY, or
    its supplement where XOY is obtuse) is a right angle. Returns N, NX = NO, NO = NZ, and that right angle's step."""
    O = t.points["O"]
    x, y, z = (r.value["pt"] for r in (X, Y, Z))
    t.step("g.join", [O, Z], f"join O{z}")
    N = t.tool("c.I10", [O, Z], nm, f"bisect O{z} at {nm}")
    eON = pick(N, P.facts_of(N.value)[0])
    for V, v in ((X, x), (Y, y)):
        t.step("g.join", [V, N], f"join {v}{nm}")
    where = t.step("rec.inside", [N, X, Y, Z], "", decision=CONFIG).value
    t.steps[-1]["reason"] = {"inside": f"{nm}{z} falls within the angle {x}{nm}{y}",
                             "outside": f"{nm}{z} falls outside the angle {x}{nm}{y}: the angle at an end of {x}{y} is obtuse",
                             "opposite": f"{nm}{z} falls within the angle vertically opposite {x}{nm}{y}: the angle {x}O{y} is obtuse"}[where]
    eX = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(t, O, X, Z, N, eON, rX,
                              f"O{x}{z} is right-angled at {x} and {nm} is the middle point of O{z}: {nm}{x} equals {nm}O")
    eY = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(t, O, Y, Z, N, eON, rY,
                              f"O{y}{z} is right-angled at {y} and {nm} is the middle point of O{z}: {nm}{y} equals {nm}O")
    i1 = t.step("I.5", [eX], f"{nm}{x} equals {nm}O: the base angles {nm}{x}O, {nm}O{x} of the triangle {nm}O{x} are equal")
    i2 = t.step("I.5", [eY], f"{nm}{y} equals {nm}O: the base angles {nm}{y}O, {nm}O{y} of the triangle {nm}O{y} are equal")
    eXY = t.step("ax.trans", [eX, eY], f"{nm}{x} and {nm}{y} both equal {nm}O: they are equal")
    i3 = t.step("I.5", [eXY], f"{nm}{x} equals {nm}{y}: the base angles {nm}{x}{y}, {nm}{y}{x} are equal")
    s = t.step("I.32.sum", [N, X, Y], f"the three angles of the triangle {nm}{x}{y} together equal two right angles")
    s = t.step("ax.subst", [s, i3], f"put the angle {nm}{x}{y} for its equal {nm}{y}{x}", out=ang(nm, y, x))
    if where in ("inside", "outside"):
        # the angle XNY is twice the angle XOY
        y1 = t.step("fig.same_angle", [Z, O, X, N], f"{nm} is on O{z}, so the angle {x}O{nm} is the angle {x}O{z}")
        y2 = t.step("fig.same_angle", [Z, O, Y, N], f"{nm} is on O{z}, so the angle {y}O{nm} is the angle {y}O{z}")
        x1 = t.step("I.32.ext", [X, O, N, Z], f"O{nm} of the triangle {x}O{nm} is produced to {z}: the exterior angle {x}{nm}{z} equals the angles {nm}O{x}, O{x}{nm} together")
        x2 = t.step("I.32.ext", [Y, O, N, Z], f"O{nm} of the triangle {y}O{nm} is produced to {z}: the exterior angle {y}{nm}{z} equals the angles {nm}O{y}, O{y}{nm} together")
        x1 = t.step("ax.subst", [x1, i1], f"O{x}{nm} equals {nm}O{x}: the angle {x}{nm}{z} is twice the angle {nm}O{x}", out=ang("O", x, nm))
        x2 = t.step("ax.subst", [x2, i2], f"O{y}{nm} equals {nm}O{y}: the angle {y}{nm}{z} is twice the angle {nm}O{y}", out=ang("O", y, nm))
        x1 = t.step("ax.subst", [x1, y1], f"the angle {x}O{nm} is the angle {x}O{z}", out=ang(x, "O", nm))
        x1 = t.step("ax.subst", [x1, y1], "in both places", out=ang(x, "O", nm))
        x2 = t.step("ax.subst", [x2, y2], f"the angle {y}O{nm} is the angle {y}O{z}", out=ang(y, "O", nm))
        x2 = t.step("ax.subst", [x2, y2], "in both places", out=ang(y, "O", nm))
        if where == "inside":
            w1 = t.step("fig.ang_sum", [X, N, Y, Z], f"{nm}{z} falls within the angle {x}{nm}{y}: it is the angles {x}{nm}{z}, {z}{nm}{y} together")
            w1 = t.step("ax.subst", [w1, x1], f"put twice the angle {x}O{z} for the angle {x}{nm}{z}", out=ang(x, nm, z))
            w1 = t.step("ax.subst", [w1, x2], f"and twice the angle {z}O{y} for the angle {z}{nm}{y}: the angle {x}{nm}{y} "
                        f"is twice the angles {x}O{z}, {z}O{y} together", out=ang(y, nm, z))
            w2 = t.step("fig.ang_sum", [X, O, Y, Z], f"O{z} falls within the angle {x}O{y}: it is the angles {x}O{z}, {z}O{y} together")
            w2 = t.step("ax.doubles", [w2], f"so twice the angle {x}O{y} is twice the angles {x}O{z}, {z}O{y} together")
            dbl = t.step("ax.trans", [w1, w2], f"so the angle {x}{nm}{y} is twice the angle {x}O{y}")
        else:
            # the end at which the angle is obtuse: the one whose straight line from N falls within the angle the
            # other makes with NZ
            m = t.coords
            near, far, xn, xf = (X, Y, x1, x2) if P.inside_angle(m[x], m[y], m[nm], m[z]) else (Y, X, x2, x1)
            a, b = near.value["pt"], far.value["pt"]
            w1 = t.step("fig.ang_sum", [far, N, Z, near], f"{nm}{a} falls within the angle {b}{nm}{z}: it is the angles {b}{nm}{a}, {a}{nm}{z} together")
            w1 = t.step("ax.subst", [w1, xf], f"put twice the angle {b}O{z} for the angle {b}{nm}{z}", out=ang(b, nm, z))
            w1 = t.step("ax.subst", [w1, xn], f"and twice the angle {a}O{z} for the angle {a}{nm}{z}", out=ang(a, nm, z))
            w2 = t.step("fig.ang_sum", [far, O, Z, near], f"O{a} falls within the angle {b}O{z}: it is the angles {b}O{a}, {a}O{z} together")
            w2 = t.step("ax.doubles", [w2], f"so twice the angle {b}O{z} is twice the angles {b}O{a}, {a}O{z} together")
            w1 = t.step("ax.trans", [w1, w2], f"so the angle {b}{nm}{a} and twice the angle {a}O{z} together equal twice the angles {b}O{a}, {a}O{z} together")
            dbl = t.step("ax.cancel", [w1], f"take twice the angle {a}O{z} from both: the angle {x}{nm}{y} is twice the angle {x}O{y}")
        s = t.step("ax.subst", [s, dbl], f"put twice the angle {x}O{y} for the angle {x}{nm}{y}", out=ang(x, nm, y))
        s = t.step("ax.halves", [s], f"halves of equals: the angles {x}O{y}, {nm}{x}{y} together equal a right angle")
        return N, eX, eON, i3, s, None
    # the angle XOY obtuse: NO falls within the angle XNY
    a1 = t.step("I.32.sum", [N, O, X], f"the three angles of the triangle {nm}O{x} together equal two right angles")
    a1 = t.step("ax.subst", [a1, i1], f"put the angle {nm}O{x} for its equal O{x}{nm}", out=ang("O", x, nm))
    a2 = t.step("I.32.sum", [N, O, Y], f"the three angles of the triangle {nm}O{y} together equal two right angles")
    a2 = t.step("ax.subst", [a2, i2], f"put the angle {nm}O{y} for its equal O{y}{nm}", out=ang("O", y, nm))
    a = t.step("ax.add", [a1, a2], f"add: the angles O{nm}{x}, O{nm}{y} and twice the angles {nm}O{x}, {nm}O{y} together equal four right angles",
               result=eq([ang("O", nm, x), ang(nm, "O", x), ang(nm, "O", x), ang("O", nm, y), ang(nm, "O", y), ang(nm, "O", y)], ["R"] * 4))
    w1 = t.step("fig.ang_sum", [X, N, Y, O], f"{nm}O falls within the angle {x}{nm}{y}: it is the angles {x}{nm}O, O{nm}{y} together")
    w2 = t.step("fig.ang_sum", [X, O, Y, N], f"O{nm} falls within the angle {x}O{y}: it is the angles {x}O{nm}, {nm}O{y} together")
    a = t.step("ax.subst", [a, w1], f"the angles O{nm}{x}, O{nm}{y} are the angle {x}{nm}{y}", out=ang("O", nm, x))
    w2 = t.step("ax.doubles", [w2], f"twice the angle {x}O{y} is twice the angles {x}O{nm}, {nm}O{y} together")
    a = t.step("ax.subst", [a, w2], f"and twice the angles {nm}O{x}, {nm}O{y} are twice the angle {x}O{y}: the angle {x}{nm}{y} "
               f"and twice the angle {x}O{y} together equal four right angles", out=ang(nm, "O", x))
    # with the triangle XNY: twice the angle XOY is two right angles and twice the angle NXY
    b = t.step("ax.subst", [a, s], f"two of the four right angles are the three angles of the triangle {nm}{x}{y}: put "
               f"them for two right angles", out="R")
    b = t.step("ax.cancel", [b], f"take the angle {x}{nm}{y} from both: twice the angle {x}O{y} equals two right angles "
               f"and twice the angle {nm}{x}{y}")
    b = t.step("ax.halves", [b], f"halves of equals: the angle {x}O{y} equals a right angle and the angle {nm}{x}{y}")
    return N, eX, eON, i3, None, b


def _trace(g):
    t, (O, C, D, E, F, G, H) = setup(g, *"OCDEFGH")
    N, eNC, eON, iN, sN, _ = _position(t, C, D, E, t.g("h2"), t.g("h3"), "N")
    kn = fresh_names(t, 1)[0]
    K, eKF, eOK, iK, sK, bK = _position(t, F, G, H, t.g("h4"), t.g("h5"), kn)
    m = t.coords
    if P.between(m["F"], m["O"], m["C"]):
        # both ends on the fixed lines produced beyond O: FOG is the angle vertically opposite COD
        a = t.step("I.15", [C, F, D, G, O], "CF and DG cut one another at O: the vertical angles COD, FOG are equal")
        s = t.step("ax.trans", [sK, sN], f"the angles FOG, {kn}FG together equal the angles COD, NCD together, each a right angle")
        s = t.step("ax.subst", [s, a], "the angle FOG is the angle COD", out=ang("F", "O", "G"))
    elif bK is None:
        a1 = t.step("fig.same_angle", [C, O, D, F], "F is on OC, so the angle FOD is the angle COD")
        a2 = t.step("fig.same_angle", [D, O, F, G], "G is on OD, so the angle FOG is the angle FOD")
        a = t.step("ax.trans", [a2, a1], "so the angle FOG is the angle COD")
        s = t.step("ax.trans", [sK, sN], f"the angles FOG, {kn}FG together equal the angles COD, NCD together, each a right angle")
        s = t.step("ax.subst", [s, a], "the angle FOG is the angle COD", out=ang("F", "O", "G"))
    else:
        # the angle FOG obtuse: with the angle FOD it makes two right angles
        a1 = t.step("fig.same_angle", [C, O, D, F], "F is on OC, so the angle FOD is the angle COD")
        c = t.step("I.13", [F, O, D, G], "FO stands on the straight line DG: the angles FOD, FOG together equal two right angles")
        c = t.step("ax.subst", [c, bK], f"put the angle {kn}FG and a right angle for the angle FOG", out=ang("F", "O", "G"))
        c = t.step("ax.cancel", [c], f"take one right angle from both: the angles FOD, {kn}FG together equal a right angle")
        c = t.step("ax.subst", [c, a1], "the angle FOD is the angle COD", out=ang("D", "O", "F"))
        s = t.step("ax.trans", [c, sN], f"the angles COD, {kn}FG together equal the angles COD, NCD together, each a right angle")
    e1 = t.step("ax.cancel", [s], f"take the angle COD from both: the angles {kn}FG and NCD are equal")
    e2 = t.step("ax.trans", [e1, iN], f"and so the angle {kn}FG equals the angle NDC")
    e3 = t.step("ax.trans", [iK, e2], f"and the angle {kn}GF equals the angle NDC")
    k = t.step("I.26.asa", [e1, e3, t.g("h1"), N, C, D, K, F, G],
               f"the triangles NCD, {kn}FG have the angles at C and F equal, the angles at D and G equal, and the sides CD, FG "
               f"between them equal, the given length: so NC equals {kn}F")
    eNK = pick(k, eq([seg("C", "N")], [seg("F", kn)]))
    o1 = t.step("fig.seg_sum", [O, N, E], "N is on OE: OE is ON, NE together")
    o1 = t.step("ax.subst", [o1, eON], "NE equals ON: OE is twice ON", out=seg("E", "N"))
    o2 = t.step("fig.seg_sum", [O, K, H], f"{kn} is on OH: OH is O{kn}, {kn}H together")
    o2 = t.step("ax.subst", [o2, eOK], f"{kn}H equals O{kn}: OH is twice O{kn}", out=seg("H", kn))
    m1 = t.step("ax.trans", [eNC, eNK], f"NO equals NC, which equals {kn}F")
    m1 = t.step("ax.trans", [m1, eKF], f"which equals {kn}O: ON equals O{kn}")
    m1 = t.step("ax.doubles", [m1], f"doubles of equals are equal: twice ON equals twice O{kn}")
    m1 = t.step("ax.trans", [o1, m1], f"so OE equals twice O{kn}")
    t.step("ax.trans", [m1, o2], "which is OH: OE equals OH, so the perpendiculars meet on the circle with centre O and "
                                 "radius OE, which is the same in every position of the line")
    return t


def solve():
    g = _figure(0.2, 0.38886936975495656)
    g["goal"] = eq([seg("O", "E")], [seg("O", "H")])
    t = _trace(g)
    t2 = _trace(_figure(0.08, 0.37401682379587403))
    t3 = _trace(_figure(0.2, -0.20108074464060033))
    t4 = _trace(_figure(-0.2, -0.38886936975495656))
    return g, [("middle_of_OE", t), ("middle_of_OE", t2), ("middle_of_OE", t3), ("middle_of_OE", t4)]
