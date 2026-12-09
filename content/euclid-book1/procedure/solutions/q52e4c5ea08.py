KIND = "relation"


def solve():
    # the triangle ABC, AB the greater of AB, AC and the angle C acute, so the foot N of the altitude falls
    # between B and C; P a point of AN
    A0, B0, C0 = (0.6, 0.86), (0.08, 0.2), (0.83, 0.2)
    N0 = (A0[0], B0[1])
    P0 = (A0[0], 0.45)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "N": pt("N", *N0), "P": pt("P", *P0)}
    g.update(segs("AB", "AC", "BC", "AN"))
    g.update(l1=P.line_fact("B", "N", "C"), l2=P.line_fact("A", "P", "N"),
             h1=eq([ang("A", "N", "B")], ["R"]), h2=eq([ang("A", "N", "C")], ["R"]),
             goal=gt([seg("P", "B"), seg("A", "C")], [seg("A", "B"), seg("P", "C")]))
    t, (A, B, C, N, Pp) = setup(g, *"ABCNP")
    t.step("g.join", [Pp, B], "join PB")
    t.step("g.join", [Pp, C], "join PC")
    t.step("rec.side", [A, C, Pp, B],
           "P and B lie on the same side of AC, so PB does not cut AC: C is first to be replaced by a point on NB "
           "whose distances from A and P are AC and PC",
           decision=(["same", "opposite"], "whether P and B lie on the same side of AC (the foot N between B and C) "
                     "or on opposite sides (N beyond C)"))
    k = t.step("g.circle", [N, C], "with centre N and distance NC describe a circle")
    D = t.step("g.mark", [k, t.segs["BC"], N, C, B, C], "mark D, where the circle cuts NB",
               result=pt("D", 2 * N0[0] - C0[0], C0[1]))
    s1 = t.step("def.circle", [k, N, C, D], "D is on the circle with centre N through C, so ND equals NC")
    t.step("g.join", [A, D], "join AD")
    t.step("g.join", [Pp, D], "join PD")
    s2 = t.step("fig.same_angle", [B, N, A, D], "D is on NB, so the angle AND is the angle ANB")
    s3 = t.step("ax.trans", [s2, t.g("h1")], "so the angle AND is a right angle")
    s4 = t.step("ax.trans", [s3, t.g("h2")], "and equals the right angle ANC")
    s5 = t.step("ax.common", [A, N], "AN is common to the triangles AND and ANC")
    s6 = t.step("I.4", [s5, s1, s4],
                "AN, ND equal AN, NC and contain equal angles: the triangles AND and ANC are equal in every respect, so AD equals AC")
    s7 = t.step("fig.same_angle", [A, N, D, Pp], "P is on NA, so the angle PND is the angle AND")
    s8 = t.step("fig.same_angle", [A, N, C, Pp], "and the angle PNC is the angle ANC")
    s9 = t.step("ax.trans", [s7, s4], "so the angle PND equals the angle ANC")
    s10 = t.step("ax.trans", [s9, s8], "and so equals the angle PNC")
    s11 = t.step("ax.common", [Pp, N], "PN is common to the triangles PND and PNC")
    s12 = t.step("I.4", [s11, s1, s10],
                 "PN, ND equal PN, NC and contain equal angles: the triangles PND and PNC are equal in every respect, so PD equals PC")
    Q0 = line_x(t, "P", "B", "A", "D")
    Q = t.step("g.mark", [t.segs["BP"], t.segs["AD"], Pp, B, A, D], "mark Q, where PB cuts AD", result=pt("Q", *Q0))
    s13 = t.step("I.20", [A, Q, B], "in the triangle AQB the sides AQ, QB together are greater than AB")
    s14 = t.step("I.20", [Pp, Q, D], "in the triangle PQD the sides PQ, QD together are greater than PD")
    s15 = t.step("ax.add_unequal", [s13, s14], "add: AQ, QB, PQ, QD together are greater than AB, PD together")
    s16 = t.step("fig.seg_sum", [A, Q, D], "Q is on AD, so AD is AQ, QD together")
    s17 = t.step("fig.seg_sum", [Pp, Q, B], "Q is on PB, so PB is PQ, QB together")
    s18 = t.step("ax.subst", [s15, s16], "put AD for AQ, QD: AD, QB, PQ are greater than AB, PD", out=seg("A", "Q"))
    s19 = t.step("ax.subst", [s18, s17], "put PB for PQ, QB: AD, PB are greater than AB, PD", out=seg("P", "Q"))
    s20 = t.step("ax.subst", [s19, pick(s6, eq([seg("A", "D")], [seg("A", "C")]))], "put AC for its equal AD: AC, PB are greater than AB, PD",
                 out=seg("A", "D"))
    t.step("ax.subst", [s20, pick(s12, eq([seg("P", "D")], [seg("P", "C")]))],
           "put PC for its equal PD: AC, PB together are greater than AB, PC; so AB exceeds AC by less than PB exceeds PC",
           out=seg("P", "D"))
    return g, [("reflect_C", t)]


def line_x(t, a, b, c, d):
    m = t.coords
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = m[a], m[b], m[c], m[d]
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    u = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return x1 + u * (x2 - x1), y1 + u * (y2 - y1)
