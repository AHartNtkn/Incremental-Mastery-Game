"""Group "applied": full traces for witnesses of choice-at-a-step keys of
constructions cited as tools and of the touching definitions (note 134 C3,
note 54 C1-C3). solve.py runs this file with the helpers of solve.py
(solver, P, Trace, pt, setup, segs, place, pick and the term helpers)."""


# ---------------------------------------------------------------- touching_circles_common_tangent (def.III.2)

def _app_perpendicular(t, k, c, p, T, U, Y, touch, radius_T, name_c):
    """The straight line TU touches the circle k (centre c, through p) at T:
    the angle cTU is a right angle. Y is any point of TU other than T, so Y is
    not within the circle (III Def. 2): c Y is not less than the radius. If the
    angle cTU were less, or greater, than a right angle, the perpendicular from
    c on TU would fall at a point other than T and be less than cT, the radius
    (I.19), which is impossible."""
    nc, np_, nT, nU, nY = (x.value["pt"] for x in (c, p, T, U, Y))
    d = t.step("def.III.2", [touch, T, U, Y],
               f"TU touches the circle with centre {nc} at {nT}, and {nY} is a point of it other than {nT}: {nY} is not within the circle")
    n = t.step("def.circle", [k, c, p, Y, d], f"so {nc}{nY} is not less than {nc}{np_}, the radius")

    def acute(sub, s_, args):
        c_, T_, U_ = (sub.g(x) for x in (nc, nT, nU))
        Y_ = sub.tool("c.I12", [c_, T_, U_], nY, f"from {nc} draw {nc}{nY} perpendicular to TU")
        r = pick(Y_, Y_.value["facts"][0])
        a = sub.step("fig.same_angle", [U_, T_, c_, Y_], f"{nY} is on TU on the side of U: the angle {nc}{nT}U is the angle {nc}{nT}{nY}")
        s1 = sub.step("ax.subst", [s_, a], f"so a right angle is greater than the angle {nc}{nT}{nY}", out=ang(nc, nT, nU))
        s2 = sub.step("ax.subst", [s1, r], f"and the angle {nc}{nY}{nT} is a right angle: it is greater than the angle {nc}{nT}{nY}", out="R")
        s3 = sub.step("I.19", [s2], f"the greater angle has the greater side opposite it: {nc}{nT} is greater than {nc}{nY}")
        s4 = sub.step("ax.subst", [s3, args[1]], f"{nc}{nT} is the radius: so {nc}{nY} is less than the radius", out=seg(nc, nT))
        sub.step("ax.absurd", [s4, args[0]], f"but {nc}{nY} is not less than the radius: impossible")

    def obtuse(sub, s_, args):
        c_, T_, U_ = (sub.g(x) for x in (nc, nT, nU))
        Y_ = sub.tool("c.I12", [c_, T_, U_], nY, f"from {nc} draw {nc}{nY} perpendicular to UT produced")
        r = pick(Y_, Y_.value["facts"][0])
        s1 = sub.step("I.13", [c_, T_, U_, Y_], f"{nc}{nT} stands on the straight line U{nY}: the angles {nc}{nT}U, {nc}{nT}{nY} together equal two right angles")
        s2 = sub.step("ax.add_unequal", [s_, sub.step("ax.common", [c_, T_, Y_], f"the angle {nc}{nT}{nY} equals itself")],
                      f"add the angle {nc}{nT}{nY} to both: the angles {nc}{nT}U, {nc}{nT}{nY} together are greater than a right angle and the angle {nc}{nT}{nY}")
        s3 = sub.step("ax.subst", [s2, s1], f"those two angles are two right angles: two right angles are greater than a right angle and the angle {nc}{nT}{nY}",
                      out=ang(nc, nT, nU))
        s4 = sub.step("ax.cancel", [s3], f"take a right angle from both: a right angle is greater than the angle {nc}{nT}{nY}")
        s5 = sub.step("ax.subst", [s4, r], f"and the angle {nc}{nY}{nT} is a right angle: it is greater than the angle {nc}{nT}{nY}", out="R")
        s6 = sub.step("I.19", [s5], f"the greater angle has the greater side opposite it: {nc}{nT} is greater than {nc}{nY}")
        s7 = sub.step("ax.subst", [s6, args[1]], f"{nc}{nT} is the radius: so {nc}{nY} is less than the radius", out=seg(nc, nT))
        sub.step("ax.absurd", [s7, args[0]], f"but {nc}{nY} is not less than the radius: impossible")

    fig_a = {nc: pt(nc, 0.2, 0.2), nT: pt(nT, 0.6, 0.2), nU: pt(nU, 0.45, 0.75), np_: pt(np_, 0.05, 0.45)}
    fig_o = {nc: pt(nc, 0.2, 0.2), nT: pt(nT, 0.45, 0.25), nU: pt(nU, 0.75, 0.75), np_: pt(np_, 0.05, 0.45)}
    na = t.suppose(gt(["R"], [ang(nc, nT, nU)]), fig_a, [n, radius_T],
                   f"suppose the angle {nc}{nT}U were less than a right angle", acute)
    no = t.suppose(gt([ang(nc, nT, nU)], ["R"]), fig_o, [n, radius_T],
                   f"suppose the angle {nc}{nT}U were greater than a right angle", obtuse)
    return t.step("ax.not_unequal", [no, na], f"the angle {nc}{nT}U is neither greater nor less than a right angle: it is a right angle")


@solver("touching_circles_common_tangent")
def touching_circles_common_tangent(params):
    r1, r2, pa, qa, hu, hv, yf, turn = (params[k] for k in ("AT", "BT", "P_angle_deg", "Q_angle_deg", "TU", "TV", "Y_frac", "turn_deg"))
    A0, T0, B0 = (0.0, 0.0), (r1, 0.0), (r1 + r2, 0.0)
    P0 = (r1 * math.cos(math.radians(pa)), r1 * math.sin(math.radians(pa)))
    Q0 = (B0[0] + r2 * math.cos(math.radians(qa)), r2 * math.sin(math.radians(qa)))
    U0, V0 = (r1, hu), (r1, -hv)
    Y0 = (r1, hu * yf)
    sh = lambda p: (p[0] + 0.5 - (r1 + r2) / 2, p[1] + 0.5)
    pts = [(k, sh(v)) for k, v in (("A", A0), ("B", B0), ("T", T0), ("P", P0), ("Q", Q0), ("U", U0), ("V", V0))]
    g = place(pts, turn)
    kA, kB = {"circle": ["A", "P"]}, {"circle": ["B", "Q"]}
    g["T"] = dict(g["T"], on=[kA, kB, {"seg": "UV"}])
    g.update(segs("UV"))
    g.update(kA=kA, kB=kB,
             h1=["touch_out", "AP", "BQ", "T"], h2=["touch", "AP", "TU"], h3=["touch", "BQ", "TU"])
    t, (A, B, T, Pp, Q, U, V) = setup(g, *"ABTPQUV")
    t.step("g.join", [A, T], "join AT")
    t.step("g.join", [B, T], "join BT")
    t.step("g.join", [A, Pp], "join AP")
    t.step("g.join", [B, Q], "join BQ")
    m = t.coords
    at = tuple(m["T"][j] + yf * (m["U"][j] - m["T"][j]) for j in (0, 1))
    Y = t.step("g.point", [t.g("sUV"), U, V], "take any point Y of the common tangent other than T", result=pt("Y", *at),
               free="any point of the tangent other than T, on either side of T: the same argument")
    t.step("g.join", [A, Y], "join AY")
    t.step("g.join", [B, Y], "join BY")
    rA = t.step("def.circle", [t.g("kA"), A, Pp, T], "T is on the circle with centre A: AT equals AP")
    rB = t.step("def.circle", [t.g("kB"), B, Q, T], "T is on the circle with centre B: BT equals BQ")
    eA = _app_perpendicular(t, t.g("kA"), A, Pp, T, U, Y, t.g("h2"), rA, "A")
    eB = _app_perpendicular(t, t.g("kB"), B, Q, T, U, Y, t.g("h3"), rB, "B")
    s = t.step("ax.add", [eA, eB], "the angles ATU and BTU are each a right angle: together they are two right angles",
               result=eq(["R", "R"], [ang("A", "T", "U"), ang("B", "T", "U")]))
    t.step("I.14", [s, U, T, A, B],
                "with the straight line UT, at its point T, the straight lines TA, TB on opposite sides of it make the adjacent angles together equal to two right angles: AT and TB are in one straight line: the line of centres AB passes through the point of contact T, and it is perpendicular to the common tangent there")
    return g, [("perpendiculars_to_the_tangent", t)]
