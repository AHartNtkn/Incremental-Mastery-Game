KIND = "relation"

# The statement gives the two sides and the angle opposite one pair with three alternative further conditions.
# This file stores the first: the given angles right or obtuse (not less than a right angle). The givens: AB, AC
# equal to DE, DF; the angles ABC, DEF opposite AC, DF equal; the angle ABC not less than a right angle.


def _tri(B0, turn, mirror, ab=0.22, bc=0.3, b_deg=118):
    s = -1 if mirror else 1
    u = (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
    w = (math.cos(math.radians(turn + s * b_deg)), math.sin(math.radians(turn + s * b_deg)))
    return (B0[0] + ab * w[0], B0[1] + ab * w[1]), B0, (B0[0] + bc * u[0], B0[1] + bc * u[1])


def solve():
    a, b, c = _tri((0.12, 0.3), 5, False)
    d, e, f = _tri((0.88, 0.62), 196, True)
    pts = dict(zip("ABCDEF", (a, b, c, d, e, f)))
    g = {k: pt(k, *v) for k, v in pts.items()}
    g.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
    g.update(h1=eq([seg("A", "B")], [seg("D", "E")]), h2=eq([seg("A", "C")], [seg("D", "F")]),
             h3=eq([ang("A", "B", "C")], [ang("D", "E", "F")]),
             h4=["not", gt(["R"], [ang("A", "B", "C")])],
             goal=[eq([seg("B", "C")], [seg("E", "F")]), eq([ang("B", "A", "C")], [ang("E", "D", "F")]),
                   eq([ang("A", "C", "B")], [ang("D", "F", "E")]), eq([tri("A", "B", "C")], [tri("D", "E", "F")])])
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")

    def figure(longer):
        # the supposed figure: the triangle whose base is supposed the greater drawn with that base longer
        f_ = {k: pt(k, *v) for k, v in pts.items()}
        V, X = longer
        k = 1.45
        f_[X] = pt(X, pts[V][0] + k * (pts[X][0] - pts[V][0]), pts[V][1] + k * (pts[X][1] - pts[V][1]))
        f_.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
        return f_

    def greater(V, X, W, Y, apex, apex2, cut):
        """Suppose VX (the base of the triangle with the apex) greater than WY: from VX cut off VK equal to WY."""
        def argue(sub, sup, args):
            hAB, hAC, hB, hR = args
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
            sub.step("ax.absurd", [s11, hR], "but the angle ABC is not less than a right angle: impossible")
        return argue

    n1 = t.suppose(gt([seg("B", "C")], [seg("E", "F")]), figure("BC"), [t.g("h1"), t.g("h2"), t.g("h3"), t.g("h4")],
                   "suppose BC were greater than EF",
                   greater("B", "C", "E", "F", "A", "D", "G"))
    n2 = t.suppose(gt([seg("E", "F")], [seg("B", "C")]), figure("EF"), [t.g("h1"), t.g("h2"), t.g("h3"), t.g("h4")],
                   "suppose EF were greater than BC",
                   greater("E", "F", "B", "C", "D", "A", "G"))
    s1 = t.step("ax.trichotomy", [n1, n2], "BC is neither greater nor less than EF: they are equal")
    t.step("I.4", [t.g("h1"), s1, t.g("h3")],
           "AB, BC equal DE, EF and contain equal angles: the triangles ABC and DEF are equal in every respect")
    return g, [("cut_off_the_greater_base", t)]
