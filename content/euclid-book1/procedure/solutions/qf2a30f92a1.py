KIND = "relation"


def _figure(A0, B0, C0, goal):
    """AB, AC meeting at A; the semicircles on AB and AC (centres M, N, the middle points) meet again at E, the
    foot of the perpendicular from A on BC."""
    bx, by = C0[0] - B0[0], C0[1] - B0[1]
    s = ((A0[0] - B0[0]) * bx + (A0[1] - B0[1]) * by) / (bx * bx + by * by)
    E0 = (B0[0] + s * bx, B0[1] + s * by)
    M0 = ((A0[0] + B0[0]) / 2, (A0[1] + B0[1]) / 2)
    N0 = ((A0[0] + C0[0]) / 2, (A0[1] + C0[1]) / 2)
    k1, k2 = {"circle": ["M", "A"]}, {"circle": ["N", "A"]}
    g = {"A": pt("A", *A0), "B": dict(pt("B", *B0), on=[k1]), "C": dict(pt("C", *C0), on=[k2]),
         "M": pt("M", *M0), "N": pt("N", *N0), "E": dict(pt("E", *E0), on=[k1, k2])}
    g.update(segs("AB", "AC"))
    g.update(k1=k1, k2=k2, l1=P.line_fact("A", "M", "B"), l2=P.line_fact("A", "N", "C"), goal=["line", goal])
    return g


def _right_angles(t, A, B, C, M, N, E):
    for x in (A, C, B):
        t.step("g.join", [E, x], f"join E{x.value['pt']}")
    r1 = angle_in_semicircle_right(t, t.g("k1"), M, A, B, E, "E is on the semicircle on AB: the angle AEB, in a semicircle, is a right angle")
    r2 = angle_in_semicircle_right(t, t.g("k2"), N, A, C, E, "E is on the semicircle on AC: the angle AEC, in a semicircle, is a right angle")
    return r1, r2


SIDE = (["opposite", "same"], "whether B and C lie on opposite sides of AE (the right angles AEB, AEC are then adjacent, and "
        "make two right angles together) or on the same side (each of EB, EC is then at right angles to AE on that side)")


def _between(g):
    """The angles at B and C acute: E falls between B and C."""
    t, (A, B, C, M, N, E) = setup(g, *"ABCMNE")
    t.step("rec.side", [A, E, B, C], "B and C lie on opposite sides of AE", decision=SIDE)
    r1, r2 = _right_angles(t, A, B, C, M, N, E)
    s1 = t.step("ax.add", [r1, r2], "add: the angles AEB and AEC together equal two right angles", result=eq([ang("A", "E", "B"), ang("A", "E", "C")], ["R", "R"]))
    t.step("I.14", [s1, A, E, B, C],
           "at the point E of EA the straight lines EB, EC, on opposite sides of it, make the adjacent angles AEB, AEC together equal to two right angles: so BE and EC are in one straight line")
    return t


def _beyond(g):
    """The angle at C obtuse: E falls on BC produced beyond C, and EB, EC lie on one side of AE."""
    t, (A, B, C, M, N, E) = setup(g, *"ABCMNE")
    t.step("rec.side", [A, E, B, C], "B and C lie on the same side of AE", decision=SIDE)
    r1, r2 = _right_angles(t, A, B, C, M, N, E)
    ray = t.step("g.produce", [t.segs["BE"], B, E], "produce BE beyond E")
    m = t.coords
    F = t.step("g.point", [ray, B, E], "take any point F on BE produced",
               result=pt("F", *P.add_at(m["E"], P.sub(m["E"], m["B"]), 0.6 * P.dist(m["B"], m["E"]))))
    s = t.step("I.13", [A, E, B, F], "AE stands on the straight line BF: the angles AEB, AEF together equal two right angles")
    s = t.step("ax.subst", [s, r1], "the angle AEB is a right angle", out=ang("A", "E", "B"))
    rF = t.step("ax.cancel", [s], "take a right angle from both: the angle AEF is a right angle")
    s = t.step("ax.add", [r2, rF], "add: the angles AEC and AEF together equal two right angles",
               result=eq([ang("A", "E", "C"), ang("A", "E", "F")], ["R", "R"]))
    ln = t.step("I.14", [s, A, E, C, F],
                "at the point E of EA the straight lines EC, EF, on opposite sides of it, make the adjacent angles AEC, AEF together equal to two right angles: so CE and EF are in one straight line")
    t.step("post.1.one_line", [ln, E, F, B, C],
           "B is on the straight line EF (it is BE produced), and C is on it too (CE and EF are one straight line): two straight lines do not enclose a space, so B, C, E are in one straight line")
    return t


def solve():
    g1 = _figure((0.22, 0.62), (0.80, 0.78), (0.62, 0.12), "BEC")
    g2 = _figure((0.20, 0.30), (0.86, 0.80), (0.56, 0.36), "BCE")
    t1, t2 = _between(g1), _beyond(g2)
    t2.goal = g2["goal"]
    return g1, [("angles_in_semicircles", t1), ("angles_in_semicircles_one_side", t2)]
