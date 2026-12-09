KIND = "relation"


def solve():
    # AB, AC meeting at A; the semicircles on AB and AC (centres M, N, the middle points) meet again at E
    A0, B0, C0 = (0.22, 0.62), (0.80, 0.78), (0.62, 0.12)
    # E: the foot of the perpendicular from A on BC
    bx, by = C0[0] - B0[0], C0[1] - B0[1]
    s = ((A0[0] - B0[0]) * bx + (A0[1] - B0[1]) * by) / (bx * bx + by * by)
    E0 = (B0[0] + s * bx, B0[1] + s * by)
    M0 = ((A0[0] + B0[0]) / 2, (A0[1] + B0[1]) / 2)
    N0 = ((A0[0] + C0[0]) / 2, (A0[1] + C0[1]) / 2)
    k1, k2 = {"circle": ["M", "A"]}, {"circle": ["N", "A"]}
    g = {"A": pt("A", *A0), "B": dict(pt("B", *B0), on=[k1]), "C": dict(pt("C", *C0), on=[k2]),
         "M": pt("M", *M0), "N": pt("N", *N0), "E": dict(pt("E", *E0), on=[k1, k2])}
    g.update(segs("AB", "AC"))
    g.update(k1=k1, k2=k2, l1=P.line_fact("A", "M", "B"), l2=P.line_fact("A", "N", "C"),
             goal=["line", "BEC"])
    t, (A, B, C, M, N, E) = setup(g, *"ABCMNE")
    for x in (A, B, C):
        t.step("g.join", [E, x], f"join E{x.value['pt']}")
    r1 = s3_angle_in_semicircle(t, t.g("k1"), M, A, B, E, "E is on the semicircle on AB: the angle AEB, in a semicircle, is a right angle")
    r2 = s3_angle_in_semicircle(t, t.g("k2"), N, A, C, E, "E is on the semicircle on AC: the angle AEC, in a semicircle, is a right angle")
    s1 = t.step("ax.add", [r1, r2], "add: the angles AEB and AEC together equal two right angles", result=eq([ang("A", "E", "B"), ang("A", "E", "C")], ["R", "R"]))
    t.step("I.14", [s1, A, E, B, C],
           "at the point E of EA the straight lines EB, EC, on opposite sides of it, make the adjacent angles AEB, AEC together equal to two right angles: so BE and EC are in one straight line")
    return g, [("angles_in_semicircles", t)]
