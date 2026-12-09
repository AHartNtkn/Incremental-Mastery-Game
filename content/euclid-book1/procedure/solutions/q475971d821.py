KIND = "relation"

# Two triangles ABC, DEF with AB, AC equal to DE, DF and the angles ABC, DEF (opposite AC, DF) equal. The
# statement gives three alternative further conditions, the second of them in three cases; each is its own
# hypothesis, with its own figure and trace:
#   (a) the angles ABC, DEF right or obtuse (not less than a right angle);
#   (b) the angles ACB, DFE (opposite the other pair) both acute; (b2) both obtuse; (b3) one of them right;
#   (c) AC, the side opposite the given angle, not less than AB, the other given side.
# Each proof: were BC greater than EF (or EF than BC), cut off from it a part equal to the other base; the
# triangle so cut off is equal to the other triangle (I.4), and the remaining triangle is isosceles (I.5),
# which the condition makes impossible. So BC equals EF, and the triangles are equal in every respect (I.4).


def _tri(B0, turn, mirror, ab, bc, b_deg):
    s = -1 if mirror else 1
    u = (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
    w = (math.cos(math.radians(turn + s * b_deg)), math.sin(math.radians(turn + s * b_deg)))
    return (B0[0] + ab * w[0], B0[1] + ab * w[1]), B0, (B0[0] + bc * u[0], B0[1] + bc * u[1])


# the triangle's sides AB, BC and angle B for each hypothesis (the second triangle is the first turned over)
SHAPES = {"a": (0.22, 0.3, 118), "b1": (0.3, 0.34, 52), "b2": (0.36, 0.17, 31),
          "b3": (0.32, 0.32 * math.cos(math.radians(43)), 43), "c": (0.2, 0.3, 71)}


def _givens(kind):
    ab, bc, bdeg = SHAPES[kind]
    a, b, c = _tri((0.12, 0.3), 5, False, ab, bc, bdeg)
    d, e, f = _tri((0.88, 0.62), 196, True, ab, bc, bdeg)
    pts = dict(zip("ABCDEF", (a, b, c, d, e, f)))
    g = {k: pt(k, *v) for k, v in pts.items()}
    g.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
    g.update(h1=eq([seg("A", "B")], [seg("D", "E")]), h2=eq([seg("A", "C")], [seg("D", "F")]),
             h3=eq([ang("A", "B", "C")], [ang("D", "E", "F")]))
    g.update({"a": dict(h4=["not", gt(["R"], [ang("A", "B", "C")])]),
              "b1": dict(h4=gt(["R"], [ang("A", "C", "B")]), h5=gt(["R"], [ang("D", "F", "E")])),
              "b2": dict(h4=gt([ang("A", "C", "B")], ["R"]), h5=gt([ang("D", "F", "E")], ["R"])),
              "b3": dict(h4=eq([ang("A", "C", "B")], ["R"])),
              "c": dict(h4=["not", gt([seg("A", "B")], [seg("A", "C")])])}[kind])
    g.update(goal=[eq([seg("B", "C")], [seg("E", "F")]), eq([ang("B", "A", "C")], [ang("E", "D", "F")]),
                   eq([ang("A", "C", "B")], [ang("D", "F", "E")]), eq([tri("A", "B", "C")], [tri("D", "E", "F")])])
    return g, pts


def _figure(pts, longer):
    # the supposed figure: the triangle whose base is supposed the greater drawn with that base longer
    f_ = {k: pt(k, *v) for k, v in pts.items()}
    V, X = longer
    k = 1.45
    f_[X] = pt(X, pts[V][0] + k * (pts[X][0] - pts[V][0]), pts[V][1] + k * (pts[X][1] - pts[V][1]))
    f_.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
    return f_


def _argue(kind, V, X, W, Y, apex, apex2, cut):
    """Suppose VX (the base of the triangle with vertex `apex`) greater than WY: from VX cut off V`cut` equal
    to WY, and reach what the hypothesis `kind` forbids."""
    def argue(sub, sup, args):
        hAB, hAC, hB = args[:3]
        hyp = args[3:]
        R = {n: sub.g(n) for n in "ABCDEF"}
        K = sub.tool("c.I3.on", [R[X], R[V], R[W], R[Y], sup], cut,
                     f"{V}{X} is the greater: from {V}{X} cut off {V}{cut} equal to {W}{Y}")
        sub.step("g.join", [R[apex], K], f"join {apex}{cut}")
        eK = pick(K, eq([seg(V, cut)], [seg(W, Y)]))
        s1 = sub.step("fig.same_angle", [R[X], R[V], R[apex], K], f"{cut} is on {V}{X}, so the angle {apex}{V}{cut} is the angle {apex}{V}{X}")
        s2 = sub.step("ax.trans", [s1, hB], f"so the angle {apex}{V}{cut} equals the angle {apex2}{W}{Y}")
        s3 = sub.step("I.4", [hAB, eK, s2],
                      f"{apex}{V}, {V}{cut} equal {apex2}{W}, {W}{Y} and contain equal angles: the triangles {apex}{V}{cut} and {apex2}{W}{Y} are equal in every respect")
        s4 = sub.step("ax.trans", [pick(s3, eq([seg(apex, cut)], [seg(apex2, Y)])), hAC],
                      f"so {apex}{cut} equals {apex2}{Y}, which equals {apex}{X}: {apex}{cut} equals {apex}{X}")
        s5 = sub.step("I.5", [s4], f"{apex}{cut} equals {apex}{X}, so the angles {apex}{cut}{X} and {apex}{X}{cut} at the base are equal")
        def same_X():
            return sub.step("fig.same_angle", [R[V], R[X], R[apex], K], f"{cut} is on {X}{V}, so the angle {apex}{X}{cut} is the angle {apex}{X}{V}")
        if kind == "a":
            s6 = sub.step("I.16", [R[apex], R[V], K, R[X]],
                          f"{V}{cut} of the triangle {apex}{V}{cut} is produced to {X}: the exterior angle {apex}{cut}{X} is greater than the interior opposite angle {apex}{V}{cut}")
            s7 = sub.step("I.17", [R[apex], K, R[X]], f"the angles {apex}{cut}{X} and {apex}{X}{cut} of the triangle {apex}{cut}{X} are together less than two right angles")
            s8 = sub.step("ax.subst", [s7, s5], f"they are equal: twice the angle {apex}{cut}{X} is less than two right angles", out=ang(apex, X, cut))
            s9 = sub.step("ax.halves_unequal", [s8], f"so the angle {apex}{cut}{X} is less than a right angle")
            s10 = sub.step("ax.trans_unequal", [s9, pick(s6, gt([ang(apex, cut, X)], [ang(apex, V, cut)]))],
                           f"and the angle {apex}{V}{cut} is less than the angle {apex}{cut}{X}: so it is less than a right angle")
            s11 = sub.step("ax.subst", [s10, s1], f"the angle {apex}{V}{cut} is the angle {apex}{V}{X}: it is less than a right angle", out=ang(apex, V, cut))
            if V != "B":
                s11 = sub.step("ax.subst", [s11, hB], "and it equals the angle ABC: so the angle ABC is less than a right angle", out=ang(apex, V, X))
            sub.step("ax.absurd", [s11, hyp[0]], "but the angle ABC is not less than a right angle: impossible")
        elif kind in ("b1", "b2"):
            # the angles at the ends of the base cut off: AKV with AKX is two right angles
            s6 = sub.step("I.13", [R[apex], K, R[V], R[X]],
                          f"{apex}{cut} stands on {V}{X}: the angles {apex}{cut}{V}, {apex}{cut}{X} together equal two right angles")
            s7 = sub.step("ax.subst", [s6, pick(s3, eq([ang(apex, cut, V)], [ang(apex2, Y, W)]))],
                          f"the angle {apex}{cut}{V} equals the angle {apex2}{Y}{W}", out=ang(apex, cut, V))
            s8 = sub.step("ax.subst", [s7, s5], f"the angle {apex}{cut}{X} equals the angle {apex}{X}{cut}", out=ang(apex, cut, X))
            s9 = sub.step("ax.subst", [s8, same_X()], f"which is the angle {apex}{X}{V}: the angles ACB, DFE together equal two right angles",
                          out=ang(apex, X, cut))
            both = "less" if kind == "b1" else "greater"
            s10 = sub.step("ax.add_unequal", hyp, f"each of the angles ACB, DFE is {both} than a right angle: together they are {both} than two right angles")
            sub.step("ax.absurd", [s9, s10], f"but they equal two right angles: impossible")
        elif kind == "b3":
            # ACB is a right angle; with the isosceles triangle cut off it gives an exterior angle equal to an
            # interior opposite one
            s6 = sub.step("I.13", [R[apex], K, R[V], R[X]],
                          f"{apex}{cut} stands on {V}{X}: the angles {apex}{cut}{V}, {apex}{cut}{X} together equal two right angles")
            s7 = sub.step("I.16", [R[apex], R[X], K, R[V]],
                          f"{X}{cut} of the triangle {apex}{X}{cut} is produced to {V}: the exterior angle {apex}{cut}{V} is greater than the interior opposite angle {apex}{X}{cut}")
            s7 = pick(s7, gt([ang(apex, cut, V)], [ang(apex, X, cut)]))
            if V == "B":
                # the angle ACK is ACB, a right angle, and AKC equals it
                r = sub.step("ax.trans", [same_X(), hyp[0]], f"the angle {apex}{X}{cut} is the angle ACB: it is a right angle")
                rK = sub.step("ax.trans", [s5, r], f"so the angle {apex}{cut}{X}, equal to it, is a right angle")
                x = sub.step("ax.subst", [s6, rK], f"the angle {apex}{cut}{X} is a right angle", out=ang(apex, cut, X))
                rV = sub.step("ax.cancel", [x], f"take a right angle from both: the angle {apex}{cut}{V} is a right angle")
            else:
                # the angle DKE equals ACB (the triangles DEK, ABC are equal), a right angle
                x = pick(s3, eq([ang(apex, cut, V)], [ang(apex2, Y, W)]))
                rV = sub.step("ax.trans", [x, hyp[0]], f"the angle {apex}{cut}{V} equals the angle ACB: it is a right angle")
                x = sub.step("ax.subst", [s6, rV], f"the angle {apex}{cut}{V} is a right angle", out=ang(apex, cut, V))
                rK = sub.step("ax.cancel", [x], f"take a right angle from both: the angle {apex}{cut}{X} is a right angle")
                r = sub.step("ax.trans", [s5, rK], f"so the angle {apex}{X}{cut}, equal to it, is a right angle")
            x = sub.step("ax.trans", [rV, r], f"so the angles {apex}{cut}{V} and {apex}{X}{cut} are equal, both right angles")
            sub.step("ax.absurd", [x, s7], "but the exterior angle is greater than the interior opposite one: impossible")
        else:
            # c: the angle AKV is greater than the angle AVK, so AV is greater than AK, which is AX
            s6 = sub.step("I.16", [R[apex], R[V], K, R[X]],
                          f"{V}{cut} of the triangle {apex}{V}{cut} is produced to {X}: the exterior angle {apex}{cut}{X} is greater than the interior opposite angle {apex}{V}{cut}")
            s7 = sub.step("I.16", [R[apex], R[X], K, R[V]],
                          f"{X}{cut} of the triangle {apex}{X}{cut} is produced to {V}: the exterior angle {apex}{cut}{V} is greater than the interior opposite angle {apex}{X}{cut}")
            x = sub.step("ax.subst", [pick(s7, gt([ang(apex, cut, V)], [ang(apex, X, cut)])), s5],
                         f"the angle {apex}{X}{cut} equals the angle {apex}{cut}{X}: the angle {apex}{cut}{V} is greater than the angle {apex}{cut}{X}",
                         out=ang(apex, X, cut))
            x = sub.step("ax.trans_unequal", [x, pick(s6, gt([ang(apex, cut, X)], [ang(apex, V, cut)]))],
                         f"which is greater than the angle {apex}{V}{cut}: the angle {apex}{cut}{V} is greater than the angle {apex}{V}{cut}")
            x = sub.step("I.19", [x], f"the greater angle has the greater side opposite it: {apex}{V} is greater than {apex}{cut}")
            x = sub.step("ax.subst", [x, s4], f"{apex}{cut} equals {apex}{X}: {apex}{V} is greater than {apex}{X}", out=seg(apex, cut))
            if V != "B":
                x = sub.step("ax.subst", [x, hAB], "DE equals AB", out=seg("D", "E"))
                x = sub.step("ax.subst", [x, hAC], "and DF equals AC: AB is greater than AC", out=seg("D", "F"))
            sub.step("ax.absurd", [x, hyp[0]], "but AB is not greater than AC: impossible")
    return argue


def _trace(kind):
    g, pts = _givens(kind)
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    hyps = [t.g(h) for h in ("h1", "h2", "h3", "h4", "h5") if h in g]
    n1 = t.suppose(gt([seg("B", "C")], [seg("E", "F")]), _figure(pts, "BC"), hyps, "suppose BC were greater than EF",
                   _argue(kind, "B", "C", "E", "F", "A", "D", "G"))
    n2 = t.suppose(gt([seg("E", "F")], [seg("B", "C")]), _figure(pts, "EF"), hyps, "suppose EF were greater than BC",
                   _argue(kind, "E", "F", "B", "C", "D", "A", "G"))
    s1 = t.step("ax.trichotomy", [n1, n2], "BC is neither greater nor less than EF: they are equal")
    t.step("I.4", [t.g("h1"), s1, t.g("h3")],
           "AB, BC equal DE, EF and contain equal angles: the triangles ABC and DEF are equal in every respect")
    return g, t


def solve():
    out = [_trace(k) for k in ("a", "b1", "b2", "b3", "c")]
    return out[0][0], [("cut_off_the_greater_base", t) for _, t in out]
