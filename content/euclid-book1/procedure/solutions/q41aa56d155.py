KIND = "relation"

# Two configurations, each its own trace opening with the recognition of its side: the centres (and so the far
# ends C, D of the diameters) on opposite sides of the common chord AB, where I.14 joins CB and BD; or both on one
# side, where BC and BD, each at right angles to AB on that side, coincide (whole and part). Which of C, D is the
# nearer B on one side is a letter swap (the two circles exchanged). The boundary, a centre on the common chord, is
# not traced: there AB itself is the diameter through A, its far end is B, and the three points the statement puts
# on one straight line are two (one name, one place); both centres cannot be on AB, which is at right angles to OQ.


def _figure(O0, r1, Q0, r2):
    """Two circles, centres O and Q, cutting at A and B; AC, AD the diameters through A."""
    import math
    d = math.dist(O0, Q0)
    u = ((Q0[0] - O0[0]) / d, (Q0[1] - O0[1]) / d)
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    h = math.sqrt(r1 * r1 - x * x)
    H = (O0[0] + x * u[0], O0[1] + x * u[1])
    A0 = (H[0] - h * u[1], H[1] + h * u[0])
    B0 = (H[0] + h * u[1], H[1] - h * u[0])
    C0 = (2 * O0[0] - A0[0], 2 * O0[1] - A0[1])
    D0 = (2 * Q0[0] - A0[0], 2 * Q0[1] - A0[1])
    k1, k2 = {"circle": ["O", "A"]}, {"circle": ["Q", "A"]}
    g = {"O": pt("O", *O0), "Q": pt("Q", *Q0), "A": pt("A", *A0),
         "B": dict(pt("B", *B0), on=[k1, k2]), "C": dict(pt("C", *C0), on=[k1]), "D": dict(pt("D", *D0), on=[k2])}
    g.update(segs("AC", "AD"))
    g.update(k1=k1, k2=k2, l1=P.line_fact("A", "O", "C"), l2=P.line_fact("A", "Q", "D"))
    return g


SIDES = (["opposite", "same"], "whether the far ends C and D of the diameters lie on opposite sides of the common "
         "chord AB (the centres on opposite sides of it) or on the same side (both centres on one side of it)")


def _right_angles(t, g, A, B, C, D, O, Q):
    """The common chord and the angles in the two semicircles."""
    t.step("g.join", [B, A], "join BA, the common chord")
    t.step("g.join", [B, D], "join BD")
    t.step("g.join", [B, C], "join BC")
    r1 = angle_in_semicircle_right(t, t.g("k1"), O, A, C, B,
                                "AC is a diameter of the circle with centre O, so the angle ABC in the semicircle is a right angle")
    r2 = angle_in_semicircle_right(t, t.g("k2"), Q, A, D, B,
                                "AD is a diameter of the circle with centre Q, so the angle ABD in the semicircle is a right angle")
    return r1, r2


def solve():
    # the centres on opposite sides of the common chord: C and D on opposite sides of AB
    g = _figure((0.36, 0.5), 0.25, (0.7, 0.58), 0.19)
    g["goal"] = P.norm(["line", "CBD"])
    t, (O, Q, A, B, C, D) = setup(g, *"OQABCD")
    t.step("rec.side", [A, B, C, D], "the centres O and Q lie on opposite sides of the common chord AB, and so do the "
           "far ends C and D of the diameters", decision=SIDES)
    r1, r2 = _right_angles(t, g, A, B, C, D, O, Q)
    s = t.step("ax.add", [r1, r2], "so the angles ABC, ABD together equal two right angles",
               result=eq([ang("A", "B", "C"), ang("A", "B", "D")], ["R", "R"]))
    t.step("I.14", [s, A, B, C, D],
           "at the point B of AB the straight lines BC, BD on opposite sides of it make the adjacent angles together "
           "equal to two right angles: CB and BD are in one straight line")

    # both centres on one side of the common chord: C and D on the same side of AB
    g2 = _figure((0.5, 0.5), 0.3, (0.62, 0.5), 0.2)
    t2, (O, Q, A, B, C, D) = setup(g2, *"OQABCD")
    t2.goal = P.norm(["line", "BDC"])
    t2.step("rec.side", [A, B, C, D], "the centres O and Q lie on the same side of the common chord AB, and so do the "
            "far ends C and D of the diameters", decision=SIDES)
    r1, r2 = _right_angles(t2, g2, A, B, C, D, O, Q)
    # the supposed figure: BD not on BC, within the angle ABC
    fig = {"A": pt("A", 0.4, 0.8), "B": pt("B", 0.4, 0.3), "C": pt("C", 0.9, 0.3), "D": pt("D", 0.8, 0.5),
           "s1": {"seg": "AB"}, "s2": {"seg": "BC"}, "s3": {"seg": "BD"}}

    def argue(sub, s_, args):
        q = sub.g
        e = sub.step("ax.trans", [args[0], args[1]], "the angles ABC, ABD are both right angles: they are equal")
        w = sub.step("fig.ang_sum", [q("A"), q("B"), q("C"), q("D")],
                     "BD would lie within the angle ABC (were it beyond BC, C and D change places): the angle ABC is ABD and DBC together")
        p = sub.step("ax.whole_part_sum", [w], "the whole angle ABC is greater than its part ABD")
        sub.step("ax.absurd", [e, pick(p, gt([ang("A", "B", "C")], [ang("A", "B", "D")]))],
                 "the part equal to the whole, which is impossible")
    n = t2.suppose(["not", P.norm(["line", "BDC"])], fig, [r1, r2],
                   "BC and BD are both at right angles to AB on the same side of it: suppose D were not on BC", argue)
    t2.step("ax.not_not", [n], "so D is on BC: C, D, B are in one straight line")
    return g, [("angles_in_semicircles", t), ("angles_in_semicircles", t2)]
