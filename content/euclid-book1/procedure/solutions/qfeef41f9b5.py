KIND = "construction"

# The first straight line AB is the base; the second CD is the side the triangle is to have, at A. On CD the
# equilateral triangle CDE gives at C an angle of two thirds of a right angle with CD on one arm; the circle
# with centre D and the base for its radius meets the other arm at F, and the triangle CDF has the sides CD and
# DF (the base) with the angle at C opposite the base. Its like set up on AB (I.22, I.8) is the triangle asked.
# Where F falls is what the lengths decide, and the steps differ with it: AB greater than CD puts F on CE
# produced beyond E; AB equal to CD puts F at E, and the triangle is the equilateral one on AB; AB less than CD
# (but not less than the perpendicular from D on CE) puts F on CE itself.

import math

THIRD = lambda a: [a, a, a]


def _figure(ab, cd, equal=False):
    """The base AB of length ab and the second line CD of length cd, apart and in general directions."""
    A0 = (0.1, 0.18)
    B0 = (A0[0] + ab * math.cos(math.radians(9)), A0[1] + ab * math.sin(math.radians(9)))
    C0 = (0.56, 0.52)
    D0 = (C0[0] + cd * math.cos(math.radians(-13)), C0[1] + cd * math.sin(math.radians(-13)))
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0)}
    g.update(segs("AB", "CD"))
    if equal:
        g["h1"] = eq([seg("A", "B")], [seg("C", "D")])
    g["goal"] = [eq(THIRD(ang("A", "X", "B")), ["R", "R"]), eq([seg("A", "X")], [seg("C", "D")])]
    return g


def _equilateral_angle(t, C, D, E, c, d, e):
    """The angles of the equilateral triangle CDE (drawn, sides CE, DE equal to CD): three times the angle DCE is
    two right angles. Returns that step and the step stating the angles DCE and DEC are equal."""
    e1 = pick(E, eq([seg(c, e)], [seg(c, d)]))
    e2 = pick(E, eq([seg(d, e)], [seg(c, d)]))
    a1 = t.step("I.5", [e1], f"{c}{e} equals {c}{d}, so the angles {c}{d}{e} and {c}{e}{d} at the base {d}{e} are equal")
    a2 = t.step("I.5", [e2], f"{d}{e} equals {d}{c}, so the angles {d}{c}{e} and {d}{e}{c} at the base {c}{e} are equal")
    a3 = t.step("ax.trans", [a1, a2], f"both equal the angle {c}{e}{d}, so the angles {c}{d}{e} and {d}{c}{e} are equal")
    s1 = t.step("I.32.sum", [C, D, E], f"the three angles of the triangle {c}{d}{e} together equal two right angles")
    s2 = t.step("ax.subst", [s1, a2], f"put the angle {d}{c}{e} for its equal {c}{e}{d}", out=ang(c, e, d))
    s3 = t.step("ax.subst", [s2, a3], f"and the angle {d}{c}{e} for its equal {c}{d}{e}: three times the angle {d}{c}{e} is two right angles",
                out=ang(c, d, e))
    return s3, a2


def _by_triangle(case, ab, cd):
    g = _figure(ab, cd)
    t = Trace(g)
    A, B, C, D = (t.g(n) for n in "ABCD")
    t.plan(["AB greater than CD", "AB equal to CD", "AB less than CD"], case, "the base AB against the second line CD",
           f"the base AB is {case.split(' ', 1)[1].replace(' CD', '')} the second line CD: the circle about D with the base "
           + ("for its radius reaches beyond E, on CE produced" if case.endswith("greater than CD") else "for its radius meets CE itself, between C and E"))
    # an angle of two thirds of a right angle, with the second line on one arm: the equilateral triangle on CD
    E = t.tool("c.I1", [C, D], "E", "on CD describe the equilateral triangle CDE, whose angles are each two thirds of a right angle")
    sCE = t.step("g.join", [C, E], "join CE")
    t.step("g.join", [D, E], "join DE")
    s3, _ = _equilateral_angle(t, C, D, E, "C", "D", "E")
    # on the other arm, the point whose distance from D is the first line
    G = t.tool("c.I2", [D, A, B], "W", "at the point D place DW equal to AB")
    k = t.step("g.circle", [D, G], "with centre D and distance DW describe a circle")
    m = t.coords
    u = P.sub(m["E"], m["C"])
    u = (u[0] / math.hypot(*u), u[1] / math.hypot(*u))
    w = P.sub(m["C"], m["D"])
    r = P.dist(m["D"], m["W"])
    bq = P.dot(u, w)
    s = -bq + math.sqrt(bq * bq - (P.dot(w, w) - r * r))   # the meeting farther from C
    at = pt("F", m["C"][0] + s * u[0], m["C"][1] + s * u[1])
    if case.endswith("greater than CD"):
        ray = t.produce(C, E, "produce CE beyond E, the arm the circle meets")
        F = t.step("g.mark", [k, ray, D, G, C, E], "mark F where the circle meets CE produced", result=at)
    else:
        # the circle meets CE twice between C and E; either point serves, F the one nearer E
        F = t.step("g.mark", [k, sCE, D, G, C, E], "mark F where the circle meets CE (it meets it twice; take either)", result=at)
    t.step("g.join", [D, F], "join DF")
    f1 = t.step("def.circle", [k, D, G, F], "F is on the circle with centre D through W, so DF equals DW")
    f2 = t.step("ax.trans", [f1, pick(G, eq([seg("D", "W")], [seg("A", "B")]))], "DW equals AB, so DF equals AB")
    f3 = t.step("fig.same_angle", [E, C, D, F], "F is on " + ("CE produced" if case.endswith("greater than CD") else "CE")
                + ", so the angle DCF is the angle DCE")
    # the triangle CDF has the sides CD, the base, and CF: set up its like on AB
    g1 = t.step("I.20", [C, D, F], "in the triangle CDF, CD and DF together are greater than CF")
    g2 = t.step("I.20", [D, F, C], "DF and FC together are greater than DC")
    g3 = t.step("I.20", [F, C, D], "FC and CD together are greater than FD")
    g1 = t.step("ax.subst", [g1, f2], "DF equals AB: AB and CD together are greater than CF", out=seg("D", "F"))
    g2 = t.step("ax.subst", [g2, f2], "AB and CF together are greater than CD", out=seg("D", "F"))
    g3 = t.step("ax.subst", [g3, f2], "CF and CD together are greater than AB", out=seg("D", "F"))
    X = t.tool("c.I22", [A, B, C, D, C, F, g1, g2, g3], "X",
               "any two of AB, CD, CF are greater than the third: on AB construct the triangle ABX with AX equal to CD and BX equal to CF")
    t.step("g.join", [A, X], "join AX")
    t.step("g.join", [B, X], "join BX")
    h = t.step("I.8", [pick(X, eq([seg("A", "X")], [seg("C", "D")])), pick(X, eq([seg("B", "X")], [seg("C", "F")])), f2],
               "XA, XB equal CD, CF each to each, and the base AB equals the base DF: the angle AXB equals the angle DCF")
    h2 = t.step("ax.trans", [h, f3], "so the angle AXB equals the angle DCE")
    w = t.step("ax.subst", [s3, h2], "three times the angle DCE is two right angles: put the angle AXB for one of them",
               out=ang("D", "C", "E"))
    w = t.step("ax.subst", [w, h2], "and for the second", out=ang("D", "C", "E"))
    t.step("ax.subst", [w, h2], "and for the third: three times the angle AXB is two right angles, so the triangle ABX on AB "
           "has its vertical angle two thirds of a right angle and its side AX equal to CD", out=ang("D", "C", "E"))
    return g, t


def _equal(ab):
    g = _figure(ab, ab, equal=True)
    t = Trace(g)
    A, B = t.g("A"), t.g("B")
    t.plan(["AB greater than CD", "AB equal to CD", "AB less than CD"], "AB equal to CD", "the base AB against the second line CD",
           "the base AB is equal to the second line CD: the triangle asked is the equilateral triangle on AB")
    X = t.tool("c.I1", [A, B], "X", "on AB describe the equilateral triangle ABX")
    t.step("g.join", [A, X], "join AX")
    t.step("g.join", [B, X], "join BX")
    s3, a2 = _equilateral_angle(t, A, B, X, "A", "B", "X")
    # the angle BXA is the angle BAX (I.5 above): put it for each of the three
    e1 = pick(X, eq([seg("A", "X")], [seg("A", "B")]))
    w = t.step("ax.subst", [s3, a2], "three times the angle BAX is two right angles: put the angle AXB for one of them", out=ang("B", "A", "X"))
    w = t.step("ax.subst", [w, a2], "and for the second", out=ang("B", "A", "X"))
    t.step("ax.subst", [w, a2], "and for the third: three times the angle AXB is two right angles", out=ang("B", "A", "X"))
    t.step("ax.trans", [e1, t.g("h1")], "and AX equals AB, which equals CD: the triangle ABX on AB has its vertical angle two "
           "thirds of a right angle and its side AX equal to CD")
    return g, t


def solve():
    g1, t1 = _by_triangle("AB greater than CD", 0.37, 0.26)
    g2, t2 = _equal(0.3)
    g3, t3 = _by_triangle("AB less than CD", 0.3, 0.33)
    t2.goal = g2["goal"]
    t3.goal = g3["goal"]
    return g1, [("equilateral_triangle", t1), ("equal_lines", t2), ("equilateral_triangle_shorter_base", t3)]
