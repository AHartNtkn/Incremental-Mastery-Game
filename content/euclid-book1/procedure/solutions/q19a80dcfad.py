KIND = "relation"


def _outward(x, y, z):
    """The square on XY on the side away from Z: the corners next to Y and to X."""
    d = (y[0] - x[0], y[1] - x[1])
    n = (-d[1], d[0])
    if (z[0] - x[0]) * n[0] + (z[1] - x[1]) * n[1] > 0:
        n = (-n[0], -n[1])
    return (y[0] + n[0], y[1] + n[1]), (x[0] + n[0], x[1] + n[1])


def solve():
    a, b, c = (0.42, 0.72), (0.2, 0.3), (0.78, 0.34)
    d, e = _outward(b, c, a)      # square BCDE on BC
    f, g_ = _outward(c, a, b)     # square CAFG on CA
    h, k = _outward(a, b, c)      # square ABHK on AB
    g = {n: pt(n, *xy) for n, xy in zip("ABCDEFGHK", (a, b, c, d, e, f, g_, h, k))}
    g.update(segs("AB", "BC", "CA", "CD", "DE", "EB", "AF", "FG", "GC", "BH", "HK", "KA", "FK", "HE", "DG"))
    g.update(h1=["sq", P.fig_name("sq", "BCDE")], h2=["sq", P.fig_name("sq", "CAFG")], h3=["sq", P.fig_name("sq", "ABHK")])
    g["goal"] = [eq([tri("A", "F", "K")], [tri("B", "E", "H")]), eq([tri("B", "E", "H")], [tri("C", "D", "G")])]
    t = Trace(g)
    pts = {n: t.g(n) for n in "ABCDEFGHK"}
    sqs = {"BCDE": t.g("h1"), "CAFG": t.g("h2"), "ABHK": t.g("h3")}

    def side(sqname, fact, why):
        return t.step("def.square", [sqs[sqname]], why, result=fact)

    def at_vertex(V, X, P_, sqX, Y, Q, sqY):
        """The triangle VPQ at the corner V, between the square on VX (corner P next to V) and the square on VY
        (corner Q next to V), is equal to the triangle VXY."""
        Vr, Xr, Pr, Yr, Qr = (pts[n] for n in (V, X, P_, Y, Q))
        (M,) = fresh_names(t, 1, avoid="OR")
        ray = t.produce(Qr, Vr, f"produce {Q}{V} beyond {V}")
        Mr = t.tool("c.I3", [ray, Qr, Vr, Vr, Yr], M, f"from {Q}{V} produced cut off {V}{M} equal to {V}{Y}")
        eVM = pick(Mr, eq([seg(V, M)], [seg(V, Y)]))
        rQ = side(sqY, eq([ang(Y, V, Q)], ["R"]), f"{Y}{V}{Q} is an angle of a square, so it is a right angle")
        s13 = t.step("I.13", [Yr, Vr, Qr, Mr], f"{Y}{V} stands on the straight line {Q}{M}: the angles {Y}{V}{Q} and {Y}{V}{M} together equal two right angles")
        s1 = t.step("ax.subst", [s13, rQ], f"the angle {Y}{V}{Q} is a right angle, so the angle {Y}{V}{M} and a right angle together equal two right angles",
                    out=ang(Y, V, Q))
        rM = t.step("ax.cancel", [s1], f"take a right angle from both: the angle {Y}{V}{M} is a right angle")
        rP = side(sqX, eq([ang(X, V, P_)], ["R"]), f"{X}{V}{P_} is an angle of a square, so it is a right angle")
        u1 = t.step("fig.ang_sum", [Yr, Vr, Mr, Xr], f"{V}{X} lies within the angle {Y}{V}{M}, so that angle is made up of the angles {Y}{V}{X} and {X}{V}{M}")
        u2 = t.step("fig.ang_sum", [Xr, Vr, Pr, Mr], f"{V}{M} lies within the angle {X}{V}{P_}, so that angle is made up of the angles {X}{V}{M} and {M}{V}{P_}")
        w1 = t.step("ax.trans", [u1, rM], f"so the angles {Y}{V}{X} and {X}{V}{M} together make a right angle")
        w2 = t.step("ax.trans", [u2, rP], f"and the angles {X}{V}{M} and {M}{V}{P_} together make a right angle")
        w3 = t.step("ax.trans", [w1, w2], f"so the angles {Y}{V}{X}, {X}{V}{M} together equal the angles {X}{V}{M}, {M}{V}{P_} together")
        w4 = t.step("ax.cancel", [w3], f"take the common angle {X}{V}{M} from both: the angle {M}{V}{P_} equals the angle {X}{V}{Y}")
        eP = side(sqX, eq([seg(V, P_)], [seg(V, X)]), f"{V}{P_} and {V}{X} are sides of one square, so they are equal")
        cong = t.step("I.4", [eP, eVM, w4],
                      f"{P_}{V}, {V}{M} equal {X}{V}, {V}{Y} and contain equal angles: the triangle {P_}{V}{M} equals the triangle {X}{V}{Y}")
        tri1 = pick(cong, eq([tri(P_, V, M)], [tri(X, V, Y)]))
        eQ = side(sqY, eq([seg(V, Q)], [seg(V, Y)]), f"{V}{Q} and {V}{Y} are sides of one square, so they are equal")
        eQM = t.step("ax.trans", [eQ, eVM], f"{V}{Q} and {V}{M} both equal {V}{Y}, so they are equal")
        (N,) = fresh_names(t, 1, avoid="OR")
        Nr = free_point(t, "c.I31.line", [Pr, Qr, Mr], N, f"through {P_} draw a straight line parallel to {Q}{M}")
        if not t.drawn(P_, N):
            t.step("g.join", [Pr, Nr], f"draw the parallel {P_}{N}")
        s38 = t.step("I.38", [eQM, pick(Nr, P.par(P_ + N, Q + M)), Qr, Vr, Vr, Mr, Pr, Pr],
                     f"{Q}{V} equals {V}{M}, in one straight line, and {P_} is on the parallel to it: the triangles {Q}{V}{P_} and {V}{M}{P_} are equal")
        return t.step("ax.trans", [s38, tri1], f"so the triangle {V}{P_}{Q} equals the triangle {X}{V}{Y}")

    tA = at_vertex("A", "B", "K", "ABHK", "C", "F", "CAFG")
    tB = at_vertex("B", "C", "E", "BCDE", "A", "H", "ABHK")
    tC = at_vertex("C", "A", "G", "CAFG", "B", "D", "BCDE")
    t.step("ax.trans", [tA, tB], "the triangles AFK and BHE both equal the triangle ABC, so they are equal")
    t.step("ax.trans", [tB, tC], "the triangles BHE and CDG both equal the triangle ABC, so they are equal")
    return g, [("equal_to_the_triangle", t)]
