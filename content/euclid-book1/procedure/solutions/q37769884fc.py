KIND = "relation"


def _foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    s = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + s * d[0], a[1] + s * d[1])


def solve():
    a, b, c = (0.36, 0.6), (0.2, 0.3), (0.62, 0.32)
    L = lambda p, q: ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5
    la, lb, lc = L(b, c), L(c, a), L(a, b)

    def ex(wa, wb, wc):
        s = wa * la + wb * lb + wc * lc
        return tuple((wa * la * a[i] + wb * lb * b[i] + wc * lc * c[i]) / s for i in (0, 1))
    i1, i2, i3 = ex(-1, 1, 1), ex(1, -1, 1), ex(1, 1, -1)
    xy = {"A": a, "B": b, "C": c, "I": i1, "J": i2, "K": i3,
          # the points of contact: I's with BC, AB produced, AC produced; J's with CA, BC produced, BA produced;
          # K's with AB, CA produced, CB produced
          "D": _foot(i1, b, c), "E": _foot(i1, a, b), "F": _foot(i1, a, c),
          "G": _foot(i2, c, a), "H": _foot(i2, b, c), "L": _foot(i2, b, a),
          "M": _foot(i3, a, b), "N": _foot(i3, c, a), "O": _foot(i3, c, b)}
    g = {n: pt(n, *v) for n, v in xy.items()}
    kI, kJ, kK = {"circle": ["I", "D"]}, {"circle": ["J", "G"]}, {"circle": ["K", "M"]}
    for n, k in (("E", kI), ("F", kI), ("H", kJ), ("L", kJ), ("N", kK), ("O", kK)):
        g[n] = dict(g[n], on=[k])
    g.update(segs("AB", "BC", "CA", "BE", "CF", "CH", "AL", "AN", "BO"))
    g.update(kI=kI, kJ=kJ, kK=kK,
             l1=P.line_fact("B", "D", "C"), l2=P.line_fact("A", "B", "E"), l3=P.line_fact("A", "C", "F"),
             l4=P.line_fact("C", "G", "A"), l5=P.line_fact("B", "C", "H"), l6=P.line_fact("B", "A", "L"),
             l7=P.line_fact("A", "M", "B"), l8=P.line_fact("C", "A", "N"), l9=P.line_fact("C", "B", "O"),
             tD=["touch", "ID", "DB"], tE=["touch", "ID", "EB"], tF=["touch", "ID", "FC"],
             tG=["touch", "JG", "GC"], tH=["touch", "JG", "HC"], tL=["touch", "JG", "LA"],
             tM=["touch", "KM", "MA"], tN=["touch", "KM", "NA"], tO=["touch", "KM", "OB"])
    g["goal"] = [eq([ang("I", "B", "C")], [ang("C", "J", "A")]), eq([ang("B", "C", "I")], [ang("J", "C", "A")]),
                 eq([ang("B", "I", "C")], [ang("C", "A", "J")]), eq([ang("I", "B", "C")], [ang("A", "B", "K")]),
                 eq([ang("B", "C", "I")], [ang("A", "K", "B")]), eq([ang("B", "I", "C")], [ang("K", "A", "B")])]
    t = Trace(g)
    R_ = {n: t.g(n) for n in xy}
    circle = {"I": (t.g("kI"), "D"), "J": (t.g("kJ"), "G"), "K": (t.g("kK"), "M")}
    radii = {}

    def radius(X, T):
        k, p = circle[X]
        if T == p:
            return None
        if (X, T) not in radii:
            radii[(X, T)] = t.step("def.circle", [k, R_[X], R_[p], R_[T]], f"{T} is on the circle with centre {X} through {p}, so {X}{T} equals {X}{p}")
        return radii[(X, T)]

    rights = {}

    def right(X, T, W, e):
        """XT is at right angles to the touching straight line at T: the angle XTW is right."""
        if (X, T) in rights:
            W0, r0 = rights[(X, T)]
            if W0 == W:
                return r0
            s = t.step("I.13", [R_[X], R_[T], R_[W0], R_[W]],
                       f"{X}{T} stands on the straight line {W0}{W}: the angles {X}{T}{W0} and {X}{T}{W} together equal two right angles")
            s = t.step("ax.subst", [s, r0], f"the angle {X}{T}{W0} is a right angle", out=ang(X, T, W0))
            return t.step("ax.cancel", [s], f"take a right angle from both: the angle {X}{T}{W} is a right angle")
        k, p = circle[X]
        touch = g["t" + T]
        r = s5_tangent_right(t, k, R_[X], R_[p], R_[T], R_[touch[2][1]], R_[W], t.g("t" + T),
                             f"{touch[2]} touches the circle with centre {X} at {T}, so {X}{T} is at right angles to it", radius=e)
        rights[(X, T)] = (W, r)
        return r

    def half_exterior(X, V, V1, T1, V2, T2):
        """X, the centre of a circle touching the straight line VV1 at T1 (T1 on the side VV1) and V2V produced
        at T2: twice the angle XVV1, with the angle V1VV2 of the triangle, make two right angles."""
        e1, e2 = radius(X, T1), radius(X, T2)
        r1, r2 = right(X, T1, V, e1), right(X, T2, V, e2)
        if not t.drawn(X, V):
            t.step("g.join", [R_[X], R_[V]], f"join {X}{V}")
        e12 = e2 if e1 is None else (e1 if e2 is None else
                                     t.step("ax.trans", [e1, e2], f"{X}{T1} and {X}{T2} are radii of one circle, so they are equal"))
        q1 = t.step("I.47", [r1], f"the triangle {X}{T1}{V} is right-angled at {T1}: the square on {X}{V} equals the squares on {X}{T1} and {T1}{V}")
        q2 = t.step("I.47", [r2], f"the triangle {X}{T2}{V} is right-angled at {T2}: the square on {X}{V} equals the squares on {X}{T2} and {T2}{V}")
        q3 = t.step("ax.trans", [q1, q2], f"so the squares on {X}{T1}, {T1}{V} together equal the squares on {X}{T2}, {T2}{V} together")
        q4 = t.step("lem.sq_of_equal", [e12], f"{X}{T1} equals {X}{T2}, so the squares on them are equal")
        q5 = t.step("ax.subst", [q3, q4], f"put the square on {X}{T2} for the equal square on {X}{T1}", out=P.sq(X, T1))
        q6 = t.step("ax.cancel", [q5], f"take the square on {X}{T2} from both: the squares on {T1}{V} and {T2}{V} are equal")
        q7 = t.step("lem.equal_squares", [q6], f"equal squares stand on equal straight lines: {V}{T1} equals {V}{T2}")
        cm = t.step("ax.common", [R_[X], R_[V]], f"{X}{V} is common to the triangles {X}{V}{T1} and {X}{V}{T2}")
        a8 = t.step("I.8", [cm, q7, e12],
                    f"the triangles {X}{T1}{V} and {X}{T2}{V} have their three sides equal, each to each: the angles {X}{V}{T1} and {X}{V}{T2} are equal")
        w = t.step("fig.ang_sum", [R_[T1], R_[V], R_[T2], R_[X]],
                   f"{V}{X} lies within the angle {T1}{V}{T2}: that angle is made up of the angles {T1}{V}{X} and {X}{V}{T2}")
        w = t.step("ax.subst", [w, a8], f"the angle {X}{V}{T2} equals the angle {X}{V}{T1}: so the angle {T1}{V}{T2} is twice the angle {X}{V}{T1}",
                   out=ang(X, V, T2))
        s13 = t.step("I.13", [R_[V1], R_[V], R_[V2], R_[T2]],
                     f"{V1}{V} stands on the straight line {V2}{T2}: the angles {V1}{V}{V2} and {V1}{V}{T2} together equal two right angles")
        m1 = t.step("fig.same_angle", [R_[V1], R_[V], R_[T2], R_[T1]], f"{T1} is on {V}{V1}, so the angle {T1}{V}{T2} is the angle {V1}{V}{T2}")
        m2 = t.step("fig.same_angle", [R_[V1], R_[V], R_[X], R_[T1]], f"{T1} is on {V}{V1}, so the angle {X}{V}{T1} is the angle {X}{V}{V1}")
        s = t.step("ax.subst", [s13, m1], f"so the angles {V1}{V}{V2} and {T1}{V}{T2} together equal two right angles", out=ang(V1, V, T2))
        s = t.step("ax.subst", [s, w], f"so the angle {V1}{V}{V2} and twice the angle {X}{V}{T1} together equal two right angles", out=ang(T1, V, T2))
        s = t.step("ax.subst", [s, m2], f"put the angle {X}{V}{V1} for the angle {X}{V}{T1}, which is the same angle", out=ang(X, V, T1))
        return t.step("ax.subst", [s, m2], f"and again: the angle {V1}{V}{V2} and twice the angle {X}{V}{V1} together equal two right angles",
                      out=ang(X, V, T1))

    xB1 = half_exterior("I", "B", "C", "D", "A", "E")
    yC1 = half_exterior("I", "C", "B", "D", "A", "F")
    yC2 = half_exterior("J", "C", "A", "G", "B", "H")
    zA2 = half_exterior("J", "A", "C", "G", "B", "L")
    zA3 = half_exterior("K", "A", "B", "M", "C", "N")
    xB3 = half_exterior("K", "B", "A", "M", "C", "O")

    def same(e1, e2, X1, X2, V, why):
        s = t.step("ax.trans", [e1, e2], why)
        s = t.step("ax.cancel", [s], f"take the angle at {V} of the triangle from both: twice the one angle equals twice the other")
        return t.step("ax.halves", [s], "halves of equals are equal")

    yy = same(yC1, yC2, "I", "J", "C", "the angle ACB with twice the angle ICB, and with twice the angle JCA, makes two right angles: so these are equal")
    zz = same(zA2, zA3, "J", "K", "A", "the angle BAC with twice the angle JAC, and with twice the angle KAB, makes two right angles: so these are equal")
    xx = same(xB1, xB3, "I", "K", "B", "the angle ABC with twice the angle IBC, and with twice the angle KBA, makes two right angles: so these are equal")
    s = t.step("ax.add", [xB1, yC1], "add: the angles ABC, ACB with twice the angles IBC, ICB make four right angles",
               result=eq([ang("A", "B", "C"), ang("A", "C", "B"), ang("I", "B", "C"), ang("I", "B", "C"), ang("I", "C", "B"), ang("I", "C", "B")],
                         ["R", "R", "R", "R"]))
    s = t.step("ax.add", [s, zA2], "add again: the three angles of the triangle ABC with twice the angles IBC, ICB, JAC make six right angles",
               result=eq([ang("A", "B", "C"), ang("A", "C", "B"), ang("B", "A", "C"), ang("I", "B", "C"), ang("I", "B", "C"),
                          ang("I", "C", "B"), ang("I", "C", "B"), ang("J", "A", "C"), ang("J", "A", "C")], ["R"] * 6))
    s32 = t.step("I.32.sum", [R_["A"], R_["B"], R_["C"]], "the three angles of the triangle ABC together equal two right angles")
    s = t.step("ax.subst", [s, s32], "put two right angles for the three angles of the triangle ABC", out=ang("A", "B", "C"))
    s = t.step("ax.cancel", [s], "take two right angles from both: twice the angles IBC, ICB, JAC make four right angles")
    tot = t.step("ax.halves", [s], "halves of equals are equal: the angles IBC, ICB, JAC together make two right angles")

    def third(V1, V, V2, x, y, xsub, ysub, why):
        """The third angle of a triangle whose other two are x and y equals the angle of the sum tot that is not x or y."""
        s = t.step("I.32.sum", [R_[V1], R_[V], R_[V2]], f"the three angles of the triangle {V1}{V}{V2} together equal two right angles")
        for e, o in ((xsub, x), (ysub, y)):
            if e is not None:
                other = [x for x in P.facts_of(e.value)[0][1] + P.facts_of(e.value)[0][2] if x != o][0]
                s = t.step("ax.subst", [s, e], f"the angle {o[2:]} equals the angle {other[2:]}: put it in its place", out=o)
        s = t.step("ax.trans", [s, tot], "both make two right angles")
        return t.step("ax.cancel", [s], why)

    aI = third("B", "I", "C", None, None, None, None, "take the angles IBC, ICB from both: the angle BIC equals the angle JAC")
    aJ = third("C", "J", "A", ang("J", "C", "A"), None, yy, None, "take the angles ICB, JAC from both: the angle CJA equals the angle IBC")
    aK1 = third("A", "K", "B", ang("K", "A", "B"), ang("A", "B", "K"), zz, xx,
                "take the angles JAC, IBC from both: the angle AKB equals the angle ICB")
    t.step("ax.trans", [aI, zz], "the angle BIC equals the angle JAC, which equals the angle KAB: so the angle BIC equals the angle KAB")
    return g, [("half_the_exterior_angles", t)]
