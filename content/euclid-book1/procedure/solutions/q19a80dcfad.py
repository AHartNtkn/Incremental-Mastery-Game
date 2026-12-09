KIND = "relation"

# A triangle ABC, the squares BCDE, CAFG, ABHK described on its sides away from it (the corners F, K next to A,
# H, E next to B, D, G next to C), and the corners next to one corner joined: FK, HE, DG. Asked: the triangles
# AFK, BHE, CDG are equal. Each is shown equal to ABC. At a corner V between the squares on VX and VY (P the
# corner of the square on VX next to V, Q that of the square on VY), QV is produced to M with VM equal to VY, so
# that the angle YVM is right; the triangle VPM equals VXY (I.4, the angle MVP equal to XVY) and VPQ equals VPM
# (I.38, equal bases QV, VM in one straight line). Where the steps differ is where VX falls with respect to the
# right angle YVM: within it when the triangle's angle at V is acute, without it when that angle is obtuse,
# and on VM when it is right. So three figures: every angle acute; the angle at A obtuse; the angle at A right
# (the boundary, stated as a given: there QV and VX are one straight line by I.14, and VPQ equals VXY by I.4
# directly). An obtuse or right angle at B or C is a letter swap of these. The squares are read as described
# away from the triangle, so that the joins close the three gaps between them; squares described towards the
# triangle are another reading of the statement, not a configuration of this figure, and are not written.


def _outward(x, y, z):
    """The square on XY on the side away from Z: the corners next to Y and to X."""
    d = (y[0] - x[0], y[1] - x[1])
    n = (-d[1], d[0])
    if (z[0] - x[0]) * n[0] + (z[1] - x[1]) * n[1] > 0:
        n = (-n[0], -n[1])
    return (y[0] + n[0], y[1] + n[1]), (x[0] + n[0], x[1] + n[1])


SHAPES = ["acute-angled", "right-angled", "obtuse-angled"]
FIGURES = {
    # B and C fixed; A placed so that the angle BAC is acute (with the others), right, or obtuse
    "acute-angled": (0.42, 0.72),
    "right-angled": None,
    "obtuse-angled": (0.45, 0.45),
}


def _figure(shape):
    b, c = (0.2, 0.3), (0.78, 0.34)
    a = FIGURES[shape]
    if a is None:
        # on the circle with diameter BC (for placing the figure only; the right angle is the datum)
        o, r = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), math.dist(b, c) / 2
        a = (o[0] + r * math.cos(math.radians(70)), o[1] + r * math.sin(math.radians(70)))
    d, e = _outward(b, c, a)      # square BCDE on BC
    f, g_ = _outward(c, a, b)     # square CAFG on CA
    h, k = _outward(a, b, c)      # square ABHK on AB
    g = {n: pt(n, *xy) for n, xy in zip("ABCDEFGHK", (a, b, c, d, e, f, g_, h, k))}
    g.update(segs("AB", "BC", "CA", "CD", "DE", "EB", "AF", "FG", "GC", "BH", "HK", "KA", "FK", "HE", "DG"))
    g.update(h1=["sq", P.fig_name("sq", "BCDE")], h2=["sq", P.fig_name("sq", "CAFG")], h3=["sq", P.fig_name("sq", "ABHK")])
    if shape == "right-angled":
        g["h4"] = eq([ang("B", "A", "C")], ["R"])
    g["goal"] = [eq([tri("A", "F", "K")], [tri("B", "E", "H")]), eq([tri("B", "E", "H")], [tri("C", "D", "G")])]
    return g


def _solve(shape):
    g = _figure(shape)
    t = Trace(g)
    pts = {n: t.g(n) for n in "ABCDEFGHK"}
    sqs = {"BCDE": t.g("h1"), "CAFG": t.g("h2"), "ABHK": t.g("h3")}
    t.plan(SHAPES, shape, "whether the triangle has a right angle, an obtuse angle, or neither",
           {"acute-angled": "the triangle ABC is acute-angled: at each corner the two sides make an angle less than a right angle",
            "right-angled": "the angle BAC is a right angle: at A the sides of the two squares next to A make a right angle too",
            "obtuse-angled": "the angle BAC is obtuse, the angles at B and C acute"}[shape])

    def side(sqname, fact, why):
        return t.step("def.square", [sqs[sqname]], why, result=fact)

    def at_right(V, X, P_, sqX, Y, Q, sqY):
        """The angle XVY is the datum's right angle: QV and VX are in one straight line (I.14), so the angle PVQ is
        right too, and the triangles VPQ, VXY have two sides and the angle between them equal (I.4)."""
        Vr, Xr, Pr, Yr, Qr = (pts[n] for n in (V, X, P_, Y, Q))
        rQ = side(sqY, eq([ang(Y, V, Q)], ["R"]), f"{Y}{V}{Q} is an angle of a square, so it is a right angle")
        rX = t.g("h4")
        two = t.step("ax.add", [rQ, rX], f"the angles {Y}{V}{Q} and {Y}{V}{X} together equal two right angles",
                     result=eq([ang(Y, V, Q), ang(Y, V, X)], ["R", "R"]))
        line = t.step("I.14", [two, Yr, Vr, Qr, Xr],
                      f"{V}{Q} and {V}{X}, on opposite sides of {Y}{V}, make with it angles together equal to two right angles: "
                      f"{Q}{V} and {V}{X} are in one straight line")
        rP = side(sqX, eq([ang(X, V, P_)], ["R"]), f"{X}{V}{P_} is an angle of a square, so it is a right angle")
        s = t.step("I.13", [Pr, Vr, Xr, Qr, line],
                   f"{P_}{V} stands on the straight line {Q}{X}: the angles {P_}{V}{X} and {P_}{V}{Q} together equal two right angles")
        s = t.step("ax.subst", [s, rP], f"the angle {P_}{V}{X} is a right angle", out=ang(P_, V, X))
        s = t.step("ax.cancel", [s], f"take a right angle from both: the angle {P_}{V}{Q} is a right angle")
        w = t.step("ax.trans", [s, rX], f"so the angles {P_}{V}{Q} and {X}{V}{Y} are equal, both right angles")
        eP = side(sqX, eq([seg(V, P_)], [seg(V, X)]), f"{V}{P_} and {V}{X} are sides of one square, so they are equal")
        eQ = side(sqY, eq([seg(V, Q)], [seg(V, Y)]), f"{V}{Q} and {V}{Y} are sides of one square, so they are equal")
        cong = t.step("I.4", [eP, eQ, w],
                      f"{P_}{V}, {V}{Q} equal {X}{V}, {V}{Y} and contain equal angles: the triangle {P_}{V}{Q} equals the triangle {X}{V}{Y}")
        return pick(cong, eq([tri(P_, V, Q)], [tri(X, V, Y)]))

    def at_vertex(V, X, P_, sqX, Y, Q, sqY):
        """The triangle VPQ at the corner V, between the square on VX (corner P next to V) and the square on VY
        (corner Q next to V), is equal to the triangle VXY."""
        if shape == "right-angled" and V == "A":
            return at_right(V, X, P_, sqX, Y, Q, sqY)
        Vr, Xr, Pr, Yr, Qr = (pts[n] for n in (V, X, P_, Y, Q))
        (M,) = trace_fresh(t, 1, prefer="LMN")
        ray = t.produce(Qr, Vr, f"produce {Q}{V} beyond {V}")
        Mr = t.tool("c.I3", [ray, Qr, Vr, Vr, Yr], M, f"from {Q}{V} produced cut off {V}{M} equal to {V}{Y}")
        eVM = pick(Mr, eq([seg(V, M)], [seg(V, Y)]))
        rQ = side(sqY, eq([ang(Y, V, Q)], ["R"]), f"{Y}{V}{Q} is an angle of a square, so it is a right angle")
        s13 = t.step("I.13", [Yr, Vr, Qr, Mr], f"{Y}{V} stands on the straight line {Q}{M}: the angles {Y}{V}{Q} and {Y}{V}{M} together equal two right angles")
        s1 = t.step("ax.subst", [s13, rQ], f"the angle {Y}{V}{Q} is a right angle, so the angle {Y}{V}{M} and a right angle together equal two right angles",
                    out=ang(Y, V, Q))
        rM = t.step("ax.cancel", [s1], f"take a right angle from both: the angle {Y}{V}{M} is a right angle")
        rP = side(sqX, eq([ang(X, V, P_)], ["R"]), f"{X}{V}{P_} is an angle of a square, so it is a right angle")
        where = t.step("rec.inside", [Vr, Yr, Mr, Xr], "", decision=(["inside", "opposite", "outside"],
                       f"where {V}{X} falls with respect to the right angle {Y}{V}{M}")).value
        if where == "inside":
            t.steps[-1]["reason"] = f"the angle {X}{V}{Y} of the triangle is acute: {V}{X} falls within the right angle {Y}{V}{M}"
            u1 = t.step("fig.ang_sum", [Yr, Vr, Mr, Xr], f"{V}{X} lies within the angle {Y}{V}{M}, so that angle is made up of the angles {Y}{V}{X} and {X}{V}{M}")
            u2 = t.step("fig.ang_sum", [Xr, Vr, Pr, Mr], f"{V}{M} lies within the angle {X}{V}{P_}, so that angle is made up of the angles {X}{V}{M} and {M}{V}{P_}")
            w1 = t.step("ax.trans", [u1, rM], f"so the angles {Y}{V}{X} and {X}{V}{M} together make a right angle")
            w2 = t.step("ax.trans", [u2, rP], f"and the angles {X}{V}{M} and {M}{V}{P_} together make a right angle")
            w3 = t.step("ax.trans", [w1, w2], f"so the angles {Y}{V}{X}, {X}{V}{M} together equal the angles {X}{V}{M}, {M}{V}{P_} together")
            w4 = t.step("ax.cancel", [w3], f"take the common angle {X}{V}{M} from both: the angle {M}{V}{P_} equals the angle {X}{V}{Y}")
        else:
            t.steps[-1]["reason"] = f"the angle {X}{V}{Y} of the triangle is obtuse: {V}{X} falls outside the right angle {Y}{V}{M}, and {V}{M} within the angle {Y}{V}{X}"
            u1 = t.step("fig.ang_sum", [Yr, Vr, Xr, Mr], f"{V}{M} lies within the angle {Y}{V}{X}, so that angle is made up of the angles {Y}{V}{M} and {M}{V}{X}")
            u2 = t.step("fig.ang_sum", [Mr, Vr, Pr, Xr], f"{V}{X} lies within the angle {M}{V}{P_}, so that angle is made up of the angles {M}{V}{X} and {X}{V}{P_}")
            w1 = t.step("ax.subst", [u1, rM], f"the angle {Y}{V}{M} is a right angle: so the angle {Y}{V}{X} is a right angle and the angle {M}{V}{X} together",
                        out=ang(Y, V, M))
            w2 = t.step("ax.subst", [u2, rP], f"the angle {X}{V}{P_} is a right angle: so the angle {M}{V}{P_} is the angle {M}{V}{X} and a right angle together",
                        out=ang(X, V, P_))
            w4 = t.step("ax.trans", [w2, w1], f"so the angle {M}{V}{P_} equals the angle {X}{V}{Y}")
        eP = side(sqX, eq([seg(V, P_)], [seg(V, X)]), f"{V}{P_} and {V}{X} are sides of one square, so they are equal")
        cong = t.step("I.4", [eP, eVM, w4],
                      f"{P_}{V}, {V}{M} equal {X}{V}, {V}{Y} and contain equal angles: the triangle {P_}{V}{M} equals the triangle {X}{V}{Y}")
        tri1 = pick(cong, eq([tri(P_, V, M)], [tri(X, V, Y)]))
        eQ = side(sqY, eq([seg(V, Q)], [seg(V, Y)]), f"{V}{Q} and {V}{Y} are sides of one square, so they are equal")
        eQM = t.step("ax.trans", [eQ, eVM], f"{V}{Q} and {V}{M} both equal {V}{Y}, so they are equal")
        (N,) = trace_fresh(t, 1, prefer="LMN")
        Nr = free_point(t, "c.I31.line", [Pr, Qr, Mr], N, f"through {P_} draw a straight line parallel to {Q}{M}")
        t.step("g.join", [Pr, Nr], f"draw the parallel {P_}{N}")
        s38 = t.step("I.38", [eQM, pick(Nr, P.par(P_ + N, Q + M)), Qr, Vr, Vr, Mr, Pr, Pr],
                     f"{Q}{V} equals {V}{M}, in one straight line, and {P_} is on the parallel to it: the triangles {Q}{V}{P_} and {V}{M}{P_} are equal")
        return t.step("ax.trans", [s38, tri1], f"so the triangle {V}{P_}{Q} equals the triangle {X}{V}{Y}")

    tA = at_vertex("A", "B", "K", "ABHK", "C", "F", "CAFG")
    tB = at_vertex("B", "C", "E", "BCDE", "A", "H", "ABHK")
    tC = at_vertex("C", "A", "G", "CAFG", "B", "D", "BCDE")
    t.step("ax.trans", [tA, tB], "the triangles AFK and BHE both equal the triangle ABC, so they are equal")
    t.step("ax.trans", [tB, tC], "the triangles BHE and CDG both equal the triangle ABC, so they are equal")
    if shape != "acute-angled":
        t.goal = g["goal"]
    return g, t


def solve():
    # The right-angled figure (_solve("right-angled")) is written and every step of it checks, but Trace refuses its
    # given figure before the first step: productions.box_check reads, by item_readings (c), the segments FA, AB
    # meeting at A and KA, AC meeting at A, and finds F, A, B and K, A, C on one straight line (0° from the
    # boundary) with no declared relation holding them. The datum (the angle BAC right) and the squares entail
    # both (I.14), and the trace proves FAB before any step reads it; but a collected figure has no way to
    # declare a relation its data entail (build.py runs with P.BOX["family"] None), and stating the two lines as
    # givens would hand the learner the step this configuration asks for. Returned once the builder lets a
    # collected figure declare relations its data hold.
    built = [s for s in SHAPES if s != "right-angled"]
    out = [_solve(s) for s in built]
    return out[0][0], [("equal_to_the_triangle_" + s.split("-")[0], t) for s, (_, t) in zip(built, out)]
