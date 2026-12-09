KIND = "relation"

# The triangle ABC with the angle at B acute, AD the perpendicular from A on BC or BC produced: the square on AC is
# less than the squares on CB, BA by twice the rectangle CB, BD (Book II.13). The angle at B being acute, the
# perpendicular falls on the side of B towards C; where it falls turns on the angle at C: within BC when that
# angle is acute, at C when it is right (AC is then the perpendicular and the rectangle CB, BD is the square on
# BC), beyond C when it is obtuse.
#
# Two methods, each its own traces, each trace on its own figure opening with the step that sees where the
# perpendiculars fall:
#
# 1. By I.47 and II.7 (II.7 proved from Book I as lem:squares_on_whole_and_part): within BC, II.7 on BC cut at D;
#    beyond C, II.7 on BD cut at C; the square on AD is added and I.47 used on the two right-angled triangles at D.
#    At C, I.47 on the triangle right-angled at C and the square on BC added. Both cases end in the one equation,
#    the squares on CB, BD equal twice the rectangle CB, BD with the square on CD, so the demonstrations that take
#    the first two cases together have these traces' steps.
# 2. By the squares on the three sides and the perpendiculars from the three angles, as in I.47: at each angle the
#    perpendiculars from the other two cut off equal rectangles (lem:rectangles_cut_off_by_perpendiculars, Euclid's
#    proof of I.47 at that angle); the square on a side is the two rectangles on it where the perpendicular on it
#    falls within it (II.2, lem:rectangles_whole_and_each_part_equal_square_on_whole), and where it falls beyond an
#    end the rectangle reaching it is the square with the other rectangle (II.3, lem:rectangle_whole_and_part).
#    Where the steps differ is where the perpendiculars from B and C fall, which turns on the angles at A and C:
#    all three angles acute; the angle at C obtuse (AD and the perpendicular from B fall beyond C); the angle at A
#    right (both fall at A, the right angle given) or obtuse (both beyond A). With the angle at C right the
#    perpendiculars from A and B fall at C, the figure is I.47's and the method's steps are I.47's proof: that is
#    method 1's trace at C, whose I.47 step carries that proof beneath it.
#
# The relation enunciated with the projection on the other side about the angle B (the perpendicular from C on BA)
# is this item under the letter swap of A and C, and needs no trace of its own.

import math

B0 = (0.14, 0.22)


def _foot(A0, B0, C0):
    u = P.sub(C0, B0)
    k = P.dot(P.sub(A0, B0), u) / P.dot(u, u)
    return (B0[0] + k * u[0], B0[1] + k * u[1])


def _figure(case):
    """The given figure in each case: the triangle, the perpendicular AD (none where it is AC itself), the angle
    at B acute, and the goal."""
    C0 = {"within": (0.8, 0.27), "at": (0.6, 0.25), "beyond": (0.52, 0.25)}[case]
    if case == "at":
        u = P.sub(C0, B0)
        A0 = (C0[0] - 0.85 * u[1], C0[1] + 0.85 * u[0])
    else:
        A0 = {"within": (0.37, 0.83), "beyond": (0.79, 0.74)}[case]
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0)}
    g.update(segs("AB", "BC", "CA"))
    g["h1"] = P.gt(["R"], [ang("A", "B", "C")])
    sq, rect = P.sq, P.rect
    if case == "at":
        # the perpendicular from A on BC is AC: the angle ACB is right
        g["h2"] = eq([ang("A", "C", "B")], ["R"])
        g["goal"] = eq([sq("A", "C"), sq("B", "C"), sq("B", "C")], [sq("C", "B"), sq("B", "A")])
        return g
    g["D"] = pt("D", *_foot(A0, B0, C0))
    g.update(segs("AD"))
    g["l1"] = P.line_fact(*("BDC" if case == "within" else "BCD"))
    g["h2"] = eq([ang("A", "D", "B")], ["R"])
    g["goal"] = eq([sq("A", "C"), rect("C", "B", "B", "D"), rect("C", "B", "B", "D")], [sq("C", "B"), sq("B", "A")])
    return g


FOOT = ("where the perpendicular from A falls on BC: the angle at B being acute, it falls on the side of B towards C; "
        "within BC when the angle at C is acute, at C when it is right, beyond C when it is obtuse")


def _usual(case):
    """By I.47 and II.7: the squares on the whole and a part of the line BC (or BD) with I.47 on the two right-angled
    triangles the perpendicular makes."""
    g = _figure(case)
    sq = P.sq
    if case == "at":
        t, (A, B, C) = setup(g, *"ABC")
        t.step("rec.foot", [A, B, C, t.g("h2")], "the angle ACB is right: the perpendicular from A on BC is AC, and falls at C",
               decision=(P.foot_options("B", "C"), FOOT))
        s1 = t.step("I.47", [t.g("h2")], "the triangle ACB is right-angled at C: the square on AB equals the squares on AC, CB")
        s2 = t.step("ax.common_square", [B, C], "the square on BC is common")
        t.step("ax.add", [s1, s2],
               "add the square on BC to each: the squares on AB, BC equal the square on AC with twice the square on BC, "
               "which is the rectangle CB, BD when D is at C; so the square on AC is less than the squares on CB, BA by twice it",
               result=g["goal"])
        t.goal = g["goal"]
        return t
    t, (A, B, C, D) = setup(g, *"ABCD")
    within = case == "within"
    t.step("rec.foot", [A, B, C, t.g("l1"), t.g("h2")],
           "the perpendicular AD falls " + ("within BC, between B and C" if within else "on BC produced, beyond C"),
           decision=(P.foot_options("B", "C"), FOOT))
    if within:
        # II.7 on BC cut at D, the part BD (its square falls on the left of C to B, away from A)
        s1 = squares_on_whole_and_part(t, C, D, B, "BC is cut at D: the squares on CB, BD together equal twice the rectangle CB, BD with the square on DC")
    else:
        # II.7 on BD cut at C, the part BC
        s1 = squares_on_whole_and_part(t, D, C, B, "BD is cut at C: the squares on DB, BC together equal twice the rectangle DB, BC with the square on DC")
    s2 = t.step("ax.common_square", [A, D], "the square on AD is common")
    s3 = t.step("ax.add", [s1, s2], "add the square on AD to each",
                result=eq([sq("B", "C"), sq("B", "D"), sq("A", "D")], [P.rect("C", "B", "B", "D"), P.rect("C", "B", "B", "D"), sq("C", "D"), sq("A", "D")]))
    s4 = t.step("I.47", [t.g("h2")], "the triangle ADB is right-angled at D: the square on AB equals the squares on AD, DB")
    if within:
        a = t.step("I.13", [A, D, B, C], "AD stands on the straight line BC: the angles ADB, ADC together equal two right angles")
        a = t.step("ax.subst", [a, t.g("h2")], "the angle ADB is a right angle", out=ang("A", "D", "B"))
        rC = t.step("ax.cancel", [a], "take a right angle from both: the angle ADC is a right angle")
    else:
        a = t.step("fig.same_angle", [B, D, A, C], "C is on DB: the angle ADC is the angle ADB")
        rC = t.step("ax.trans", [a, t.g("h2")], "so the angle ADC is a right angle")
    s5 = t.step("I.47", [rC], "the triangle ADC is right-angled at D: the square on AC equals the squares on AD, DC")
    s6 = t.step("ax.subst", [s3, s4], "put the square on AB for the squares on AD, DB", out=sq("A", "D"))
    t.step("ax.subst", [s6, s5],
           "put the square on AC for the squares on AD, DC: the squares on CB, BA equal the square on AC with twice the rectangle CB, BD; "
           "so the square on AC is less than the squares on CB, BA by twice the rectangle CB, BD",
           out=sq("C", "D"))
    t.goal = g["goal"]
    return t


# ---------------------------------------------------------------- method 2: the squares on the three sides

def _figure3(case):
    """The given figure for method 2: method 1's figure within BC or beyond C, with A moved where the angle at A is
    right (A on the circle on the diameter BC, the right angle given) or obtuse."""
    if case == "C obtuse":
        return _figure("beyond")
    g = _figure("within")
    C0 = g["C"]["at"]
    if case == "A right":
        M = ((B0[0] + C0[0]) / 2, (B0[1] + C0[1]) / 2)
        r = math.dist(B0, C0) / 2
        th = math.atan2(C0[1] - B0[1], C0[0] - B0[0]) + math.radians(70)
        A0 = (M[0] + r * math.cos(th), M[1] + r * math.sin(th))
        g["h0"] = eq([ang("B", "A", "C")], ["R"])
    elif case == "A obtuse":
        A0 = (0.42, 0.4)
    else:
        return g
    g["A"] = pt("A", *A0)
    g["D"] = pt("D", *_foot(A0, B0, C0))
    return g


# the perpendiculars from B and C: the straight line each falls on, and its foot's name
FEET = {"B": ("C", "A", "E"), "C": ("A", "B", "F")}


def _feature(s, a, b):
    return (f"where the perpendicular from {s} falls on the straight line {a}{b}: between {a} and {b}, beyond either, "
            f"or at either end, which is where the triangle's angle at that end is right")


def _three_squares(case):
    """By the squares on the three sides and the perpendiculars from the angles, as in I.47."""
    g = _figure3(case)
    t, (A, B, C, D) = setup(g, *"ABCD")
    within = case != "C obtuse"
    place = {"A": t.step("rec.foot", [A, B, C, t.g("l1"), t.g("h2")],
                         "the perpendicular AD falls " + ("within BC, between B and C" if within else "on BC produced, beyond C"),
                         decision=(P.foot_options("B", "C"), FOOT)).value}
    right = {}
    if case == "A right":
        for s, (a, b, _) in FEET.items():
            place[s] = t.step("rec.foot", [t.points[s], t.points[a], t.points[b], t.g("h0")],
                              f"the angle BAC is right: the perpendicular from {s} on {a}{b} is {s}A, and falls at A",
                              decision=(P.foot_options(a, b), _feature(s, a, b))).value
    else:
        for s, (a, b, f) in FEET.items():
            place[s] = t.step("rec.foot", [t.points[s], t.points[a], t.points[b]], "",
                              decision=(P.foot_options(a, b), _feature(s, a, b))).value
            t.steps[-1]["reason"] = (f"the perpendicular from {s} falls within {a}{b}" if place[s].startswith("between")
                                     else f"the perpendicular from {s} falls on {a}{b} produced, {place[s]}")
            Fr = t.tool("c.I12", [t.points[s], t.points[a], t.points[b]], f, f"from {s} draw {s}{f} perpendicular to {a}{b}")
            t.step("g.join", [t.points[s], Fr], f"join {s}{f}")
            right[f] = pick(Fr, P.facts_of(Fr.value)[0])
    right["D"] = t.g("h2")

    def right_at(f, s, x):
        """The angle s f x is right, from the right angle at the foot f that is known: the same angle where x lies
        on the ray from f through the known angle's arm, the other of two angles on a straight line (I.13) where
        f falls between them."""
        k = right[f]
        term = next(v for v in P.facts_of(k.value)[0][1] + P.facts_of(k.value)[0][2] if v.startswith("a:"))
        y = term[2] if term[4] == s else term[4]
        if y == x:
            return k
        S_, F_, X_, Y_ = (t.points[c] for c in (s, f, x, y))
        if place[{"D": "A", "E": "B", "F": "C"}[f]].startswith("between"):
            a = t.step("I.13", [S_, F_, X_, Y_],
                       f"{s}{f} stands on the straight line {x}{y}: the angles {s}{f}{x}, {s}{f}{y} together equal two right angles")
            a = t.step("ax.subst", [a, k], f"the angle {s}{f}{y} is a right angle", out=ang(s, f, y))
            return t.step("ax.cancel", [a], f"take a right angle from both: the angle {s}{f}{x} is a right angle")
        a = t.step("fig.same_angle", [Y_, F_, S_, X_], f"{x} is on {f}{y}, so the angle {s}{f}{x} is the angle {s}{f}{y}")
        return t.step("ax.trans", [k, a], f"so the angle {s}{f}{x} is a right angle")

    sq = {}
    for a, b, c in (("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B")):
        st, nm, na, nb = square_out(t, a, b, c)
        sq[a + b], sq[b + a] = (st, nm, na, nb), (st, nm, nb, na)
    rect, sqr = P.rect, P.sq
    goal = g["goal"]
    if case == "A right":
        q1 = square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(
            t, B, A, C, D, t.g("h0"), t.g("h2"), sq["BA"], sq["BC"],
            "the triangle BAC is right-angled at A and AD is the perpendicular on BC: the square on BA equals the "
            "rectangle BC, BD")
        rDC = right_at("D", "A", "C")
        q2 = square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(
            t, C, A, B, D, t.g("h0"), rDC, sq["CA"], sq["CB"], "and the square on CA equals the rectangle CB, CD")
        s1 = rectangles_whole_and_each_part_equal_square_on_whole(
            t, B, D, C, "BC is cut at D: the square on BC equals the rectangles BC, BD and BC, DC together", away=A)
        x = t.step("ax.add", [q1, s1], "add the square on BA and its equal",
                   result=eq([sqr("A", "B"), sqr("B", "C")], [rect("B", "C", "B", "D"), rect("B", "C", "B", "D"), rect("B", "C", "C", "D")]))
        t.step("ax.subst", [x, q2],
               "put the square on CA for the rectangle CB, CD: the squares on CB, BA equal the square on AC with twice "
               "the rectangle CB, BD; so the square on AC is less than the squares on CB, BA by twice the rectangle CB, BD",
               out=rect("B", "C", "C", "D"))
        t.goal = goal
        return t
    E, F = t.points["E"], t.points["F"]
    # at each angle the perpendiculars from the other two cut off equal rectangles
    LB = rectangles_cut_off_by_perpendiculars(t, B, C, A, F, D, right_at("F", "C", "B"), right_at("D", "A", "B"), sq["BC"], sq["BA"],
                                              "the perpendiculars from C and A cut off at B the rectangles BA, BF and BC, BD: they are equal")
    LA = rectangles_cut_off_by_perpendiculars(t, A, B, C, E, F, right_at("E", "B", "A"), right_at("F", "C", "A"), sq["AB"], sq["AC"],
                                              "the perpendiculars from B and C cut off at A the rectangles AC, AE and AB, AF: they are equal")
    LC = rectangles_cut_off_by_perpendiculars(t, C, A, B, D, E, right_at("D", "A", "C"), right_at("E", "B", "C"), sq["CA"], sq["CB"],
                                              "the perpendiculars from A and B cut off at C the rectangles CB, CD and CA, CE: they are equal")
    last = ("so the square on AC is less than the squares on CB, BA by twice the rectangle CB, BD")
    if case == "acute":
        sA = rectangles_whole_and_each_part_equal_square_on_whole(
            t, A, F, B, "AB is cut at F: the square on AB equals the rectangles AB, AF and AB, FB together")
        sB = rectangles_whole_and_each_part_equal_square_on_whole(
            t, B, D, C, "BC is cut at D: the square on BC equals the rectangles BC, BD and BC, DC together")
        sC = rectangles_whole_and_each_part_equal_square_on_whole(
            t, C, E, A, "CA is cut at E: the square on CA equals the rectangles CA, CE and CA, EA together")
        x = t.step("ax.add", [sA, sB], "add: the squares on AB, BC equal the rectangles AB, AF; AB, BF; BC, BD and BC, CD together",
                   result=eq([sqr("A", "B"), sqr("B", "C")], [rect("A", "B", "A", "F"), rect("A", "B", "B", "F"), rect("B", "C", "B", "D"), rect("B", "C", "C", "D")]))
        x = t.step("ax.subst", [x, LB], "put the rectangle BC, BD for its equal BA, BF", out=rect("A", "B", "B", "F"))
        x = t.step("ax.subst", [x, LA], "the rectangle AC, AE for its equal AB, AF", out=rect("A", "B", "A", "F"))
        x = t.step("ax.subst", [x, LC], "and the rectangle CA, CE for its equal CB, CD", out=rect("B", "C", "C", "D"))
        t.step("ax.subst", [x, sC], "the rectangles CA, CE and AC, AE together are the square on AC: the squares on CB, BA equal "
               "the square on AC with twice the rectangle CB, BD; " + last, out=rect("A", "C", "A", "E"))
    elif case == "C obtuse":
        sA = rectangles_whole_and_each_part_equal_square_on_whole(
            t, A, F, B, "AB is cut at F: the square on AB equals the rectangles AB, AF and AB, FB together")
        x = t.step("ax.subst", [sA, LB], "put the rectangle BC, BD for its equal BA, BF", out=rect("A", "B", "B", "F"))
        x = t.step("ax.subst", [x, LA], "and the rectangle AC, AE for its equal AB, AF", out=rect("A", "B", "A", "F"))
        tC = rectangle_whole_and_part(t, E, C, A, "EA is cut at C: the rectangle EA, AC equals the rectangle EC, CA with the square on CA")
        x = t.step("ax.subst", [x, tC], "put the rectangle EC, CA and the square on CA for the rectangle AE, AC", out=rect("A", "C", "A", "E"))
        x = t.step("ax.subst", [x, LC], "and the rectangle CB, CD for its equal CA, CE: the square on AB equals the rectangles "
                   "BC, BD and BC, CD with the square on AC", out=rect("A", "C", "C", "E"))
        c = t.step("ax.common_square", [B, C], "the square on BC is common")
        x = t.step("ax.add", [x, c], "add the square on BC to each")
        tB = rectangle_whole_and_part(t, D, C, B, "DB is cut at C: the rectangle DB, BC equals the rectangle DC, CB with the square on CB")
        t.step("ax.subst", [x, tB], "the rectangle BC, CD with the square on BC is the rectangle BC, BD: the squares on CB, BA equal "
               "the square on AC with twice the rectangle CB, BD; " + last, out=sqr("B", "C"))
    else:
        sB = rectangles_whole_and_each_part_equal_square_on_whole(
            t, B, D, C, "BC is cut at D: the square on BC equals the rectangles BC, BD and BC, DC together")
        x = t.step("ax.subst", [sB, LC], "put the rectangle CA, CE for its equal CB, CD", out=rect("B", "C", "C", "D"))
        tA = rectangle_whole_and_part(t, E, A, C, "EC is cut at A: the rectangle EC, CA equals the rectangle EA, AC with the square on AC")
        x = t.step("ax.subst", [x, tA], "put the rectangle EA, AC and the square on AC for the rectangle CE, CA", out=rect("A", "C", "C", "E"))
        x = t.step("ax.subst", [x, LA], "and the rectangle AB, AF for its equal AC, AE: the square on BC equals the rectangles "
                   "BC, BD and AB, AF with the square on AC", out=rect("A", "C", "A", "E"))
        c = t.step("ax.common_square", [A, B], "the square on AB is common")
        x = t.step("ax.add", [x, c], "add the square on AB to each")
        tB = rectangle_whole_and_part(t, F, A, B, "FB is cut at A: the rectangle FB, BA equals the rectangle FA, AB with the square on AB")
        x = t.step("ax.subst", [x, tB], "the rectangle AB, AF with the square on AB is the rectangle AB, BF", out=sqr("A", "B"))
        t.step("ax.subst", [x, LB], "and the rectangle BA, BF equals BC, BD: the squares on CB, BA equal "
               "the square on AC with twice the rectangle CB, BD; " + last, out=rect("A", "B", "B", "F"))
    t.goal = goal
    return t


def solve():
    g = _figure("within")
    out = [(f"I.47 and II.7, the perpendicular {c}", _usual(c)) for c in ("within", "at", "beyond")]
    out += [(f"the squares on the three sides, {c}", _three_squares(c)) for c in ("acute", "C obtuse", "A right", "A obtuse")]
    return g, out


CASES3 = {"acute": "every angle acute", "C obtuse": "the angle at C obtuse", "A right": "the angle at A right",
          "A obtuse": "the angle at A obtuse"}


def solve():
    g = _figure("within")
    out = [(f"I.47 and II.7, the perpendicular {c}", _usual(c)) for c in ("within", "at", "beyond")]
    out += [(f"the squares on the three sides as in I.47, {w}", _three_squares(c)) for c, w in CASES3.items()]
    return g, out
