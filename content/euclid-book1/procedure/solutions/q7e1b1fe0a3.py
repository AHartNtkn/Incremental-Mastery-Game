KIND = "construction"


def _cc(c1, r1, c2, r2, s):
    """Where the circles (c1, r1) and (c2, r2) meet: s = 1 the meeting on the left of the direction c1 to c2, -1 the other."""
    d = math.dist(c1, c2)
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    h = s * math.sqrt(r1 * r1 - x * x)
    e = ((c2[0] - c1[0]) / d, (c2[1] - c1[1]) / d)
    return (c1[0] + x * e[0] - h * e[1], c1[1] + x * e[1] + h * e[0])


def _side_of(m, r1, r2):
    """Which meeting of the circle about E with the second circle is the figure's Y (the second figure is drawn
    through a chosen Y): the one of _cc's two that is nearer the place Y was chosen at."""
    y0 = _subtract_figure_y()
    return min((1, -1), key=lambda s_: math.dist(_cc(m["E"], r1, m["C"], r2, s_), y0))


_P2, _A2 = (0.5, 0.5), (0.26, 0.62)


def _subtract_figure_y():
    """Y's place in the second figure: 160 degrees from PA about P, on the side E is described on."""
    P0, A0 = _P2, _A2
    u = (A0[0] - P0[0], A0[1] - P0[1])
    n = math.hypot(*u)
    return _rot((P0[0] + 0.27 * u[0] / n, P0[1] + 0.27 * u[1] / n), P0, -160)


def _cl(c, r, p, q):
    """Where the circle (c, r) meets the ray from p through q."""
    u = (q[0] - p[0], q[1] - p[1])
    n = math.hypot(*u)
    u = (u[0] / n, u[1] / n)
    w = (p[0] - c[0], p[1] - c[1])
    b = w[0] * u[0] + w[1] * u[1]
    k = -b + math.sqrt(b * b - (w[0] ** 2 + w[1] ** 2 - r * r))
    return (p[0] + k * u[0], p[1] + k * u[1])


def _rot(p, c, deg):
    """The place p turned about c through deg degrees (counterclockwise)."""
    a = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def _subtract_figure():
    """A figure in which the side PX of the triangle falls beyond PE from PA: Y is taken 160 degrees from PA
    about P on E's side, X (Y turned back through the equilateral angle) 100 degrees, and the circles are
    drawn through them: the first with centre A through X, the second through Y."""
    P0, A0 = _P2, _A2
    Y0 = _subtract_figure_y()
    X0 = _rot(Y0, P0, 60)
    r1 = math.dist(A0, X0)
    C0 = (Y0[0] + 0.09, Y0[1] - 0.19)
    r2 = math.dist(C0, Y0)
    return {"P": pt("P", *P0), "A": pt("A", *A0), "B": pt("B", A0[0] + r1 * math.cos(2.4), A0[1] + r1 * math.sin(2.4)),
            "C": pt("C", *C0), "D": pt("D", C0[0] + r2 * math.cos(-0.5), C0[1] + r2 * math.sin(-0.5))}


def solve():
    # the point P, the circle with centre A through B, the circle with centre C through D
    g1 = {"P": pt("P", 0.5, 0.18), "A": pt("A", 0.22, 0.52), "B": pt("B", 0.22 + 0.16 * math.cos(2.0), 0.52 + 0.16 * math.sin(2.0)),
          "C": pt("C", 0.8, 0.62), "D": pt("D", 0.8 + 0.2 * math.cos(0.7), 0.62 + 0.2 * math.sin(0.7))}
    g, t1 = _trace(g1, "within")
    _, t2 = _trace(_subtract_figure(), "beyond")
    return g, [("turn_a_circle", t1), ("turn_a_circle_side_beyond", t2)]


def _trace(g, case):
    """case "within": PX falls within the angle APE (the angle XPE is common to APE and XPY and is added);
    "beyond": PE falls within the angle APX (the angle EPX is common to APX and EPY and is taken away)."""
    g.update(k1={"circle": ["A", "B"]}, k2={"circle": ["C", "D"]})
    goal = [eq([seg("A", "X")], [seg("A", "B")]), eq([seg("C", "Y")], [seg("C", "D")]),
                 eq([seg("P", "X")], [seg("P", "Y")]), eq([seg("X", "Y")], [seg("P", "Y")])]
    t, (P_, A, B, C, D) = setup(g, *"PABCD")
    m = t.coords
    # the first circle turned about P through the angle of an equilateral triangle
    t.step("g.join", [P_, A], "join PA")
    t.plan(["on the side of PA towards the second circle", "on the other side of PA"], "on the side of PA towards the second circle",
           "the circle about the new vertex with the first circle's radius is the first circle turned about P through the angle of an equilateral triangle; the side is the one on which it reaches the second circle (on the other side here it falls short of it)",
           "describe the equilateral triangle on PA on the side towards the second circle")
    E = t.tool("c.I1", [A, P_], "E", "on PA describe the equilateral triangle AEP")
    t.step("g.join", [P_, E], "join PE")
    F = t.tool("c.I2", [E, B, A], "F", "at the point E place a straight line EF equal to BA, the radius of the first circle")
    k3 = t.step("g.circle", [E, F], "with centre E and distance EF describe a circle")
    r1, r2 = P.dist(m["A"], m["B"]), P.dist(m["C"], m["D"])
    Y = t.step("g.mark", [k3, t.g("k2"), E, F, C, D], "mark Y, where this circle cuts the second given circle",
               result=pt("Y", *_cc(m["E"], r1, m["C"], r2, -1 if case == "within" else _side_of(m, r1, r2))),
               free="either meeting of the circles: the same construction")
    t.step("g.join", [P_, Y], "join PY")
    # turn Y back about P: the angle YPE copied at P on PA, and PY laid off along it
    # the arm's default place is as far from P as Y: the point named on the arm is taken beyond the circle
    # about P through Y, which the arm then cuts between P and it
    x0 = P.WANT["c.I23"]([P_.value, A.value, Y.value, P_.value, E.value], "G")[0]
    G = free_point(t, "c.I23", [P_, A, Y, P_, E], "G", "at the point P on PA construct the angle GPA equal to the angle YPE, on the same side",
                   avoid=[x0], past=[x0])
    k4 = t.step("g.circle", [P_, Y], "with centre P and distance PY describe a circle")
    seg_pg = t.step("g.join", [P_, G], "join PG")
    xat = _cl(m["P"], P.dist(m["P"], m["Y"]), m["P"], m["G"])
    X = t.step("g.mark", [seg_pg, k4, P_, G, P_, Y], "mark X, where PG cuts the circle", result=pt("X", *xat))
    px = t.step("def.circle", [k4, P_, Y, X], "X is on the circle with centre P through Y, so PX equals PY")
    # X is on the first circle
    s1 = t.step("fig.same_angle", [G, P_, A, X], "X is on PG, so the angle XPA is the angle GPA")
    s2 = t.step("ax.trans", [s1, pick(G, eq([ang("G", "P", "A")], [ang("Y", "P", "E")]))], "so the angle XPA equals the angle YPE")
    t.step("g.join", [A, X], "join AX")
    t.step("g.join", [E, Y], "join EY")
    pe = pick(E, eq([seg("P", "E")], [seg("A", "P")]))
    t1 = t.step("I.4", [pe, px, s2], "AP, PX equal EP, PY and contain equal angles: the triangles APX and EPY are equal in every respect")
    ax_ = pick(t1, eq([seg("A", "X")], [seg("E", "Y")]))
    ey = t.step("def.circle", [k3, E, F, Y], "Y is on the circle with centre E through F, so EY equals EF")
    ey = t.step("ax.trans", [ey, pick(F, eq([seg("E", "F")], [seg("A", "B")]))], "EF equals AB, so EY equals AB")
    t.step("ax.trans", [ax_, ey], "so AX equals AB: X is on the first circle")
    t.step("def.circle", [t.g("k2"), C, D, Y], "Y was marked on the second circle: CY equals CD")
    # the angle XPY equals the angle APE
    if case == "within":
        t.step("rec.between", [P_, A, E, X], "PX falls within the angle APE",
               decision=(["PX", "PA", "PE"], "where PX falls among PA and PE: within the angle APE, or beyond PA or PE (the angle common to APE and XPY is then APX or EPX and is added or taken away accordingly)"))
        a1 = t.step("fig.ang_sum", [A, P_, E, X], "PX is within the angle APE: the angle APE is the angles APX, XPE together")
        a2 = t.step("fig.ang_sum", [X, P_, Y, E], "PE is within the angle XPY: the angle XPY is the angles XPE, EPY together")
        a3 = t.step("ax.subst", [a1, s2], "the angle APX equals the angle EPY: so the angle APE is the angles EPY, XPE together", out=ang("A", "P", "X"))
        xpy = t.step("ax.trans", [a3, a2], "so the angle APE equals the angle XPY")
    else:
        t.step("rec.between", [P_, A, E, X], "PE falls within the angle APX: PX is beyond PE from PA",
               decision=(["PX", "PA", "PE"], "where PX falls among PA and PE: within the angle APE, or beyond PA or PE (the angle common to APE and XPY is then APX or EPX and is added or taken away accordingly)"))
        a1 = t.step("fig.ang_sum", [A, P_, X, E], "PE is within the angle APX: the angle APX is the angles APE, EPX together")
        a2 = t.step("fig.ang_sum", [E, P_, Y, X], "PX is within the angle EPY: the angle EPY is the angles EPX, XPY together")
        a3 = t.step("ax.trans", [a1, s2], "the angle APX equals the angle EPY: so the angles APE, EPX together equal the angle EPY")
        a3 = t.step("ax.trans", [a3, a2], "which is the angles EPX, XPY together")
        xpy = t.step("ax.cancel", [a3], "take away the common angle EPX: the angle APE equals the angle XPY")
    # the triangle APE is equiangular, three of its angles making two right angles
    pa = pick(E, eq([seg("A", "E")], [seg("A", "P")]))
    i1 = t.step("I.5", [pa], "AE equals AP, so the angles AEP, APE are equal")
    i2 = t.step("I.5", [pe], "PE equals PA, so the angles PEA, PAE are equal")
    w = t.step("I.32.sum", [A, P_, E], "the three angles of the triangle APE together are two right angles")
    w = t.step("ax.subst", [w, i2], "the angle PAE equals the angle PEA", out=ang("P", "A", "E"))
    w = t.step("ax.subst", [w, i1], "the angle AEP equals the angle APE", out=ang("A", "E", "P"))
    w = t.step("ax.subst", [w, i1], "the angle AEP equals the angle APE: three times the angle APE is two right angles", out=ang("A", "E", "P"))
    # the triangle XPY
    i3 = t.step("I.5", [px], "PX equals PY, so the angles PXY, PYX are equal")
    t.step("g.join", [X, Y], "join XY")
    v = t.step("I.32.sum", [P_, X, Y], "the three angles of the triangle PXY together are two right angles")
    v = t.step("ax.subst", [v, i3], "the angle PYX equals the angle PXY", out=ang("P", "Y", "X"))
    v = t.step("ax.trans", [v, w], "so the angles XPY, PXY, PXY together equal three times the angle APE")
    v = t.step("ax.subst", [v, xpy], "the angle XPY equals the angle APE", out=ang("X", "P", "Y"))
    v = t.step("ax.cancel", [v], "take away the angle APE from both: twice the angle PXY is twice the angle APE")
    v = t.step("ax.halves", [v], "halves of equals: the angle PXY equals the angle APE")
    v = t.step("ax.trans", [v, xpy], "so the angle PXY equals the angle XPY")
    t.step("I.6", [v], "the angles at X and P of the triangle PXY are equal, so the sides YP, YX opposite them are equal: the triangle PXY is equilateral")
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, t
