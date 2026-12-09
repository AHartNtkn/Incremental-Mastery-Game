KIND = "relation"

# The triangle ABC with the angle at B acute, AD the perpendicular from A on BC or BC produced: the square on AC is
# less than the squares on CB, BA by twice the rectangle CB, BD (Book II.13). The angle at B being acute, the
# perpendicular falls on the side of B towards C; where it falls turns on the angle at C: within BC when that
# angle is acute, at C when it is right (AC is then the perpendicular and the rectangle CB, BD is the square on
# BC), beyond C when it is obtuse. Each is its own figure and its own trace, opening with the step that sees
# where the perpendicular falls.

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
        s1 = s1_squares_whole_and_part(t, C, D, B, "BC is cut at D: the squares on CB, BD together equal twice the rectangle CB, BD with the square on DC")
    else:
        # II.7 on BD cut at C, the part BC
        s1 = s1_squares_whole_and_part(t, D, C, B, "BD is cut at C: the squares on DB, BC together equal twice the rectangle DB, BC with the square on DC")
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


CASES = ("within", "at", "beyond")

def solve():
    g = _figure("within")
    return g, [(f"I.47 and II.7, the perpendicular {c}", _usual(c)) for c in CASES]
