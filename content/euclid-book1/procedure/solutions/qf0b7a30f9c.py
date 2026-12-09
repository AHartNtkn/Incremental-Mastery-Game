KIND = "relation"

# The triangle ABC, M the middle of BC, the squares on AB, BC, CA together eight times the square on AM: the angle
# BAC is right. The squares on AB, AC are double the squares on AM, BM, and the square on BC is four times the
# square on BM; so six times the square on BM is six times the square on AM, AM equals BM and MC, and the angles
# at A are the angles at B and C. How the squares on AB, AC are found turns on where the perpendicular from A on
# BC falls: on one side of M (the perpendicular let fall, I.47 three times and II.9), or at M itself, a boundary
# read only from the datum that AM stands at right angles on BC (I.47 twice). The perpendicular falling on the
# side of B is the side of C with B and C exchanged. The data rule out its falling at B or C or beyond them: every
# figure with these data has its angle at A right (wherever the perpendicular falls, the squares on AB, AC are
# double the squares on AM, BM, and the argument of the traces makes AM equal to BM), so its angles at B and C
# are acute.
# Each case is its own figure and its own trace, opening with the step that sees where the perpendicular falls.

import math

B0, C0 = (0.14, 0.3), (0.86, 0.34)
M0 = ((B0[0] + C0[0]) / 2, (B0[1] + C0[1]) / 2)

FOOT = ("where the perpendicular from A on BC will fall with respect to the middle point M: between M and C, at M, "
        "or on the side of B (the same with B and C exchanged)")


def _figure(case):
    r = math.dist(B0, C0) / 2
    # A on the circle on BC: the squares on the three sides are then eight times the square on AM
    th = math.atan2(C0[1] - B0[1], C0[0] - B0[0]) + math.radians({"side": 62, "at": 90}[case])
    A0 = (M0[0] + r * math.cos(th), M0[1] + r * math.sin(th))
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "M": pt("M", *M0)}
    g.update(segs("AB", "BC", "CA", "AM"))
    g.update(l1=P.line_fact("B", "M", "C"), h1=eq([seg("B", "M")], [seg("M", "C")]),
             h2=eq([P.sq("A", "B"), P.sq("B", "C"), P.sq("C", "A")], [P.sq("A", "M")] * 8))
    if case == "at":
        # the boundary: AM at right angles to BC
        g["h3"] = eq([ang("A", "M", "C")], ["R"])
    g["goal"] = eq([ang("B", "A", "C")], ["R"])
    return g


def _two_sides(t, case, A, B, C, M):
    """The squares on AB, AC together equal twice the squares on AM, BM."""
    S = P.sq
    if case == "side":
        on = t.step("rec.foot", [A, M, C], "the perpendicular from A on BC falls between M and C",
                    decision=(P.foot_options("M", "C"), FOOT))
        return squares_on_two_sides_double_median_and_half_base(
            t, A, B, C, M, t.g("h1"), on,
            "AM is drawn to the middle point of BC: the squares on AB, AC together are double the squares on AM, BM")
    h3 = t.g("h3")
    t.step("rec.foot", [A, M, C, h3], "the angle AMC is given right: the perpendicular from A on BC is AM, and falls at M",
           decision=(P.foot_options("M", "C"), FOOT))
    q2 = t.step("I.47", [h3], "AMC is right-angled at M: the square on AC equals the squares on AM, MC")
    s = t.step("I.13", [A, M, B, C], "AM stands on BC: the angles AMB, AMC together equal two right angles")
    s = t.step("ax.subst", [s, h3], "the angle AMC is a right angle", out=ang("A", "M", "C"))
    rB = t.step("ax.cancel", [s], "take one right angle from both: the angle AMB is a right angle")
    q1 = t.step("I.47", [rB], "AMB is right-angled at M: the square on AB equals the squares on AM, MB")
    e = t.step("lem.sq_of_equal", [t.g("h1")], "MC equals BM, so the squares on them are equal")
    q2 = t.step("ax.subst", [q2, e], "put the square on BM for the square on MC", out=S("C", "M"))
    return t.step("ax.add", [q1, q2], "add: the squares on AB, AC together equal twice the square on AM and twice the square on BM",
                  result=eq([S("A", "B"), S("A", "C")], [S("A", "M"), S("B", "M"), S("A", "M"), S("B", "M")]))


def _trace(case):
    g = _figure(case)
    t, (A, B, C, M) = setup(g, *"ABCM")
    k = _two_sides(t, case, A, B, C, M)
    q = square_on_line_four_times_square_on_half(t, B, C, M, t.g("h1"),
                                                 "M is the middle point of BC: the square on BC is four times the square on BM",
                                                 away=A)
    s = t.step("ax.subst", [t.g("h2"), k], "put twice the squares on AM, BM for the squares on AB, AC", out=P.sq("A", "B"))
    s = t.step("ax.subst", [s, q], "and four times the square on BM for the square on BC", out=P.sq("B", "C"))
    six = t.step("ax.cancel", [s], "take twice the square on AM from both: six times the square on BM equals six times the square on AM")
    fig = {x: g[x] for x in "ABCM"}

    def argue(big, small):
        def run(sub, sup, args):
            s_ = sup
            for i in range(5):
                s_ = sub.step("ax.add_unequal", [s_, sup],
                              f"add the greater to the greater: {i + 2} times the square on {big} are greater than {i + 2} times the square on {small}")
            sub.step("ax.absurd", [s_, args[0]], "but six times each are equal: impossible")
        return run
    n1 = t.suppose(gt([P.sq("A", "M")], [P.sq("B", "M")]), fig, [six],
                   "suppose the square on AM were greater than the square on BM", argue("AM", "BM"))
    n2 = t.suppose(gt([P.sq("B", "M")], [P.sq("A", "M")]), fig, [six],
                   "suppose the square on BM were greater than the square on AM", argue("BM", "AM"))
    e = t.step("ax.trichotomy.eq", [n1, n2], "neither is greater: the squares on AM and BM are equal")
    e = t.step("lem.equal_squares", [e], "equal squares stand on equal straight lines: AM equals BM")
    e2 = t.step("ax.trans", [e, t.g("h1")], "AM and MC both equal BM: AM equals MC")
    i1 = t.step("I.5", [e], "MA equals MB: the base angles MAB, MBA of the triangle MAB are equal")
    i2 = t.step("I.5", [e2], "MA equals MC: the base angles MAC, MCA of the triangle MAC are equal")
    w = t.step("fig.ang_sum", [B, A, C, M], "M is on BC, so AM falls within the angle BAC: it is the angles BAM, MAC together")
    s = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together equal two right angles")
    x1 = t.step("fig.same_angle", [C, B, A, M], "M is on BC, so the angle ABC is the angle ABM")
    x2 = t.step("fig.same_angle", [B, C, A, M], "M is on CB, so the angle ACB is the angle ACM")
    s = t.step("ax.subst", [s, x1], "so the angles BAC, ABM, ACB together equal two right angles", out=ang("A", "B", "C"))
    s = t.step("ax.subst", [s, x2], "and the angles BAC, ABM, ACM", out=ang("A", "C", "B"))
    s = t.step("ax.subst", [s, i1], "the angle ABM equals the angle BAM", out=ang("A", "B", "M"))
    s = t.step("ax.subst", [s, i2], "the angle ACM equals the angle CAM", out=ang("A", "C", "M"))
    s = t.step("ax.subst", [s, w], "the angles BAM, MAC together are the angle BAC: twice the angle BAC is two right angles",
               out=ang("B", "A", "M"))
    t.step("ax.halves", [s], "halves of equals are equal: the vertical angle BAC is a right angle")
    t.goal = g["goal"]
    return g, t


def solve():
    g, t1 = _trace("side")
    _, t2 = _trace("at")
    return g, [("median_squares, the perpendicular between M and C", t1),
               ("median_squares, the perpendicular at M", t2)]
