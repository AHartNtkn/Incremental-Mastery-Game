KIND = "construction"

# The first straight line AB is the base; the second CD is the side the triangle is to have, at A (at B is the
# same with A and B exchanged). On CD the equilateral triangle CDE gives at C an angle of two thirds of a right
# angle with CD on one arm. A point F on the other arm CE with DF equal to the base makes the triangle CDF with
# the sides CD and DF (the base) and the angle at C opposite the base; its like set up on AB (I.22, I.8) is the
# triangle asked. Where F falls is what the lengths decide, and the steps differ with it:
# - AB greater than CD: the circle about D with the base for its radius meets CE produced beyond E;
# - AB equal to CD: F is E itself, and the triangle asked is the equilateral one on AB;
# - AB less than CD with four times its square greater than three times the square on CD: the circle meets CE
#   itself twice between C and E, and either meeting serves;
# - four times the square on AB equal to three times the square on CD (the boundary, stated as a given): the
#   circle about E with the base for its radius touches CD at its middle M, found where the bisector of the angle
#   CED cuts CD (I.9, I.4); EM is shown equal to AB from the right angle at M (I.47 and the square on CD four times
#   the square on CM), and the triangle CEM, with the angle DCE at C and CE equal to CD, is the one set up on AB.
# Four times the square on AB less than three times the square on CD admits no such triangle; the item does not
# ask when its construction is possible, so that limit is not proved here.

import math

THIRD = lambda a: [a, a, a]
OPTIONS = ["AB greater than CD", "AB equal to CD",
           "AB less than CD, four times its square greater than three times the square on CD",
           "four times the square on AB equal to three times the square on CD"]
FEATURE = "the base AB against the second line CD"


def _figure(ab, cd, given=None):
    """The base AB of length ab and the second line CD of length cd, apart and in general directions; `given`
    the fact that states a boundary configuration."""
    A0 = (0.1, 0.18)
    B0 = (A0[0] + ab * math.cos(math.radians(9)), A0[1] + ab * math.sin(math.radians(9)))
    C0 = (0.56, 0.52)
    D0 = (C0[0] + cd * math.cos(math.radians(-13)), C0[1] + cd * math.sin(math.radians(-13)))
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0)}
    g.update(segs("AB", "CD"))
    if given is not None:
        g["h1"] = given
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


def _on_second_line(t, C, D):
    """The equilateral triangle CDE on the second line, and the fact that three times its angle DCE is two right
    angles. Returns E, the join CE, that fact and the step stating the angles DCE, DEC equal."""
    E = t.tool("c.I1", [C, D], "E", "on CD describe the equilateral triangle CDE, whose angles are each two thirds of a right angle")
    sCE = t.step("g.join", [C, E], "join CE")
    t.step("g.join", [D, E], "join DE")
    s3, a2 = _equilateral_angle(t, C, D, E, "C", "D", "E")
    return E, sCE, s3, a2


def _like_triangle_on_base(t, A, B, C, S, F, f2, f3, s3, eS=None):
    """The triangle CSF has at C the angle DCE (f3: the angle SCF is the angle DCE, three times which is two right
    angles, s3), the side CS the second line CD (S is D, or E with eS stating CE equal to CD) and the side SF opposite
    C equal to AB (f2): the triangle set up again on AB is the triangle asked."""
    s, f = S.value["pt"], F.value["pt"]
    g1 = t.step("I.20", [C, S, F], f"in the triangle C{s}{f}, C{s} and {s}{f} together are greater than C{f}")
    g2 = t.step("I.20", [S, F, C], f"{s}{f} and {f}C together are greater than {s}C")
    g3 = t.step("I.20", [F, C, S], f"{f}C and C{s} together are greater than {f}{s}")
    g1 = t.step("ax.subst", [g1, f2], f"{s}{f} equals AB: AB and C{s} together are greater than C{f}", out=seg(s, f))
    g2 = t.step("ax.subst", [g2, f2], f"AB and C{f} together are greater than C{s}", out=seg(s, f))
    g3 = t.step("ax.subst", [g3, f2], f"C{f} and C{s} together are greater than AB", out=seg(s, f))
    X = t.tool("c.I22", [A, B, C, S, C, F, g1, g2, g3], "X",
               f"any two of AB, C{s}, C{f} are greater than the third: on AB construct the triangle ABX with AX equal to C{s} "
               f"and BX equal to C{f}")
    t.step("g.join", [A, X], "join AX")
    t.step("g.join", [B, X], "join BX")
    eAX = pick(X, eq([seg("A", "X")], [seg("C", s)]))
    h = t.step("I.8", [eAX, pick(X, eq([seg("B", "X")], [seg("C", f)])), f2],
               f"XA, XB equal C{s}, C{f} each to each, and the base AB equals the base {s}{f}: the angle AXB equals the angle {s}C{f}")
    h2 = t.step("ax.trans", [h, f3], "so the angle AXB equals the angle DCE")
    w = t.step("ax.subst", [s3, h2], "three times the angle DCE is two right angles: put the angle AXB for one of them",
               out=ang("D", "C", "E"))
    w = t.step("ax.subst", [w, h2], "and for the second", out=ang("D", "C", "E"))
    if eS is None:
        t.step("ax.subst", [w, h2], "and for the third: three times the angle AXB is two right angles, so the triangle ABX on AB "
               "has its vertical angle two thirds of a right angle and its side AX equal to CD", out=ang("D", "C", "E"))
    else:
        t.step("ax.subst", [w, h2], "and for the third: three times the angle AXB is two right angles", out=ang("D", "C", "E"))
        t.step("ax.trans", [eAX, eS], "and AX equals CE, which equals CD: the triangle ABX on AB has its vertical angle two "
               "thirds of a right angle and its side AX equal to CD")


def _by_circle(case, ab, cd):
    """AB greater than CD, or less than CD and not so small that the circle misses CE: F is where the circle about
    D with the base for its radius meets CE produced, or CE itself."""
    greater = case == OPTIONS[0]
    g = _figure(ab, cd)
    t = Trace(g)
    A, B, C, D = (t.g(n) for n in "ABCD")
    t.plan(OPTIONS, case, FEATURE,
           "the base AB is greater than the second line CD: the circle about D with the base for its radius reaches beyond E, "
           "on CE produced" if greater else
           "the base AB is less than the second line CD, and four times its square is greater than three times the square on CD: "
           "the circle about D with the base for its radius cuts CE itself twice, between C and E")
    E, sCE, s3, _ = _on_second_line(t, C, D)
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
    if greater:
        ray = t.produce(C, E, "produce CE beyond E, the arm the circle meets")
        F = t.step("g.mark", [k, ray, D, G, C, E], "mark F where the circle meets CE produced", result=at)
    else:
        F = t.step("g.mark", [k, sCE, D, G, C, E], "mark F where the circle meets CE (it meets it twice; take either)", result=at,
                   free="either point where the circle cuts CE: the same construction")
    t.step("g.join", [D, F], "join DF")
    f1 = t.step("def.circle", [k, D, G, F], "F is on the circle with centre D through W, so DF equals DW")
    f2 = t.step("ax.trans", [f1, pick(G, eq([seg("D", "W")], [seg("A", "B")]))], "DW equals AB, so DF equals AB")
    f3 = t.step("fig.same_angle", [E, C, D, F], "F is on " + ("CE produced" if greater else "CE")
                + ", so the angle DCF is the angle DCE")
    _like_triangle_on_base(t, A, B, C, D, F, f2, f3, s3)
    return g, t


def _touching(cd):
    """Four times the square on AB equal to three times the square on CD (stated): the circle about E with the base
    for its radius touches CD at its middle M, where the bisector of the angle CED cuts CD; EM is shown equal to AB,
    and the triangle CEM, with the angle DCE at C and CE equal to CD, is set up again on AB."""
    sq = P.sq
    g = _figure(cd * math.sqrt(3) / 2, cd, given=eq([sq("A", "B")] * 4, [sq("C", "D")] * 3))
    t = Trace(g)
    A, B, C, D = (t.g(n) for n in "ABCD")
    t.plan(OPTIONS, OPTIONS[3], FEATURE,
           "four times the square on AB is equal to three times the square on CD: a circle about a vertex of the equilateral "
           "triangle on CD with the base for its radius touches the opposite side, at its middle")
    E, sCE, s3, _ = _on_second_line(t, C, D)
    eCE, eDE = pick(E, eq([seg("C", "E")], [seg("C", "D")])), pick(E, eq([seg("D", "E")], [seg("C", "D")]))
    # the middle of CD, where the perpendicular from E falls: the bisector of the angle CED (I.10's argument, the
    # equilateral triangle on CD being CDE itself)
    m = t.coords
    at = ((m["C"][0] + m["D"][0]) / 2, (m["C"][1] + m["D"][1]) / 2)
    G = free_point(t, "c.I9", [C, E, D], "G", "bisect the angle CED by the straight line EG, taken beyond CD", past=[at],
                   free="any point of the bisector beyond CD: the same argument")
    jEG = t.step("g.join", [E, G], "join EG")
    M = t.step("g.mark", [jEG, t.g("sCD"), E, G, C, D], "mark M where EG cuts CD", result=pt("M", *at))
    y1 = t.step("fig.same_angle", [G, E, C, M], "M is on EG, so the angle CEM is the angle CEG")
    y2 = t.step("fig.same_angle", [G, E, D, M], "and the angle DEM is the angle DEG")
    y3 = t.step("ax.trans", [t.step("ax.trans", [y1, pick(G, G.value["facts"][0])], "so the angle CEM equals the angle GED"), y2],
                "which is the angle DEM")
    eE = t.step("ax.trans", [eCE, eDE], "CE and DE both equal CD, so EC equals ED")
    cEM = t.step("ax.common", [E, M], "EM is common to the triangles CEM and DEM")
    k = t.step("I.4", [eE, cEM, y3],
               "EC, EM equal ED, EM and contain equal angles: the triangles CEM, DEM are equal in every respect")
    eM = pick(k, eq([seg("C", "M")], [seg("D", "M")]))
    x = t.step("def.right", [pick(k, eq([ang("E", "M", "C")], [ang("E", "M", "D")])), C, M, D, E],
               "EM stands on CD making the adjacent angles EMC, EMD equal: each is a right angle")
    rM = pick(x, eq([ang("E", "M", "C")], ["R"]))
    # the square on EM is three quarters of the square on CD
    q1 = t.step("I.47", [rM], "EMC is right-angled at M: the square on CE equals the squares on EM, MC")
    e1 = t.step("lem.sq_of_equal", [eCE], "CE equals CD, so the squares on them are equal")
    q1 = t.step("ax.subst", [q1, e1], "so the square on CD equals the squares on EM, MC", out=sq("C", "E"))
    q2 = square_on_line_four_times_square_on_half(
        t, C, D, M, eM, "CD is bisected at M: the square on CD is four times the square on CM", away=E)
    q1 = t.step("ax.doubles", [q1], "doubles of equals are equal: twice the square on CD equals twice the squares on EM, MC")
    q1 = t.step("ax.doubles", [q1], "and again: four times the square on CD equals four times the squares on EM, MC")
    q1 = t.step("ax.subst", [q1, q2], "put the square on CD for four times the square on CM", out=sq("C", "M"))
    q1 = t.step("ax.cancel", [q1], "take the square on CD from both: three times the square on CD equals four times the square on EM")
    q1 = t.step("ax.trans", [t.g("h1"), q1], "four times the square on AB is three times the square on CD, so it equals four times the square on EM")
    q1 = t.step("ax.halves", [q1], "halves of equals are equal: twice the square on AB equals twice the square on EM")
    q1 = t.step("ax.halves", [q1], "and again: the square on AB equals the square on EM")
    f2 = t.step("lem.equal_squares", [q1], "equal squares stand on equal straight lines: EM equals AB")
    f3 = t.step("fig.same_angle", [D, C, E, M], "M is on CD, so the angle ECM is the angle ECD")
    _like_triangle_on_base(t, A, B, C, E, M, f2, f3, s3, eS=eCE)
    return g, t


def _equal(ab):
    g = _figure(ab, ab, given=eq([seg("A", "B")], [seg("C", "D")]))
    t = Trace(g)
    A, B = t.g("A"), t.g("B")
    t.plan(OPTIONS, OPTIONS[1], FEATURE,
           "the base AB is equal to the second line CD: the triangle asked is the equilateral triangle on AB")
    X = t.tool("c.I1", [A, B], "X", "on AB describe the equilateral triangle ABX")
    t.step("g.join", [A, X], "join AX")
    t.step("g.join", [B, X], "join BX")
    a1 = t.step("I.5", [pick(X, eq([seg("A", "X")], [seg("A", "B")]))],
                "AX equals AB, so the angles ABX and AXB at the base BX are equal")
    a2 = t.step("I.5", [pick(X, eq([seg("B", "X")], [seg("A", "B")]))],
                "BX equals BA, so the angles BAX and BXA at the base AX are equal")
    s = t.step("I.32.sum", [A, B, X], "the three angles of the triangle ABX together equal two right angles")
    s = t.step("ax.subst", [s, a1], "put the angle AXB for its equal ABX", out=ang("A", "B", "X"))
    t.step("ax.subst", [s, a2], "and for its equal BAX: three times the angle AXB is two right angles", out=ang("B", "A", "X"))
    t.step("ax.trans", [pick(X, eq([seg("A", "X")], [seg("A", "B")])), t.g("h1")],
           "and AX equals AB, which equals CD: the triangle ABX on AB has its vertical angle two thirds of a right angle and "
           "its side AX equal to CD")
    return g, t


def solve():
    g1, t1 = _by_circle(OPTIONS[0], 0.37, 0.26)
    g2, t2 = _equal(0.3)
    g3, t3 = _by_circle(OPTIONS[2], 0.3, 0.33)
    g4, t4 = _touching(0.32)
    for g, t in ((g2, t2), (g3, t3), (g4, t4)):
        t.goal = g["goal"]
    return g1, [("triangle_on_second_line, the base greater", t1), ("equilateral_triangle_on_base, the base equal", t2),
                ("triangle_on_second_line, the base less", t3), ("triangle_on_second_line, the circle touching", t4)]
