KIND = "relation"


def solve():
    # AB is the greater of AB, AC (were they equal, both differences would be nothing), so the angle B is acute
    # (I.18) and where the altitude falls turns on the angle C: between B and C where C is acute, beyond C where
    # it is obtuse, at C itself where it is right. The steps differ in each, so each is its own trace.
    g, t1 = acute()
    return g, [("reflect_C", t1), ("obtuse_C", obtuse()), ("right_C", right())]


def goal():
    return gt([seg("P", "B"), seg("A", "C")], [seg("A", "B"), seg("P", "C")])


def obtuse():
    # the angle C obtuse: the foot N falls on BC produced beyond C, and PB cuts AC
    A0, B0, C0 = (0.71, 0.83), (0.08, 0.2), (0.53, 0.2)
    N0, P0 = (A0[0], B0[1]), (A0[0], 0.41)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "N": pt("N", *N0), "P": pt("P", *P0)}
    g.update(segs("AB", "AC", "BC", "AN"))
    g.update(l1=P.line_fact("B", "C", "N"), l2=P.line_fact("A", "P", "N"),
             h1=eq([ang("A", "N", "B")], ["R"]), h2=eq([ang("A", "N", "C")], ["R"]), goal=goal())
    t, (A, B, C, N, Pp) = setup(g, *"ABCNP")
    t.step("rec.ray", [N, B, C], "C lies between B and N: the foot N falls on BC produced beyond C, so P and B lie "
           "on opposite sides of AC and PB cuts AC",
           decision=(["same", "opposite"], "whether C lies on the same side of N as B (the foot beyond C) or on the "
                     "other side (the foot between B and C)"))
    t.step("g.join", [Pp, B], "join PB")
    t.step("g.join", [Pp, C], "join PC")
    Q0 = line_x(t, "P", "B", "A", "C")
    Q = t.step("g.mark", [t.segs["BP"], t.segs["AC"], Pp, B, A, C], "mark Q, where PB cuts AC", result=pt("Q", *Q0))
    s13 = t.step("I.20", [A, Q, B], "in the triangle AQB the sides AQ, QB together are greater than AB")
    s14 = t.step("I.20", [Pp, Q, C], "in the triangle PQC the sides PQ, QC together are greater than PC")
    s15 = t.step("ax.add_unequal", [s13, s14], "add: AQ, QB, PQ, QC together are greater than AB, PC together")
    s16 = t.step("fig.seg_sum", [A, Q, C], "Q is on AC, so AC is AQ, QC together")
    s17 = t.step("fig.seg_sum", [Pp, Q, B], "Q is on PB, so PB is PQ, QB together")
    s18 = t.step("ax.subst", [s15, s16], "put AC for AQ, QC: AC, QB, PQ are greater than AB, PC", out=seg("A", "Q"))
    t.step("ax.subst", [s18, s17], "put PB for PQ, QB: AC, PB together are greater than AB, PC; so AB exceeds AC by "
           "less than PB exceeds PC", out=seg("P", "Q"))
    return t


def right():
    # the angle C right: the altitude from A is AC itself, and P is a point of AC
    A0, B0, C0 = (0.66, 0.84), (0.08, 0.2), (0.66, 0.2)
    P0 = (A0[0], 0.47)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "P": pt("P", *P0)}
    g.update(segs("AB", "AC", "BC"))
    g.update(l1=P.line_fact("A", "P", "C"), h1=eq([ang("A", "C", "B")], ["R"]), goal=goal())
    t, (A, B, C, Pp) = setup(g, *"ABCP")
    t.step("rec.foot", [A, B, C, t.g("h1")], "the angle ACB is right: the perpendicular from A on BC falls at C, so "
           "the altitude is AC and P lies on AC",
           decision=(P.foot_options("B", "C"), "where the perpendicular from A falls on BC"))
    t.step("g.join", [Pp, B], "join PB")
    s1 = t.step("I.20", [A, Pp, B], "in the triangle APB the sides AP, PB together are greater than AB")
    s2 = t.step("ax.common", [Pp, C], "PC is common")
    s3 = t.step("ax.add_unequal", [s1, s2], "add PC to both: AP, PC, PB together are greater than AB, PC")
    s4 = t.step("fig.seg_sum", [A, Pp, C], "P is on AC, so AC is AP, PC together")
    t.step("ax.subst", [s3, s4], "put AC for AP, PC: AC, PB together are greater than AB, PC; so AB exceeds AC by "
           "less than PB exceeds PC", out=seg("A", "P"))
    return t


def acute():
    # the angle C acute, so the foot N of the altitude falls between B and C; P a point of AN
    A0, B0, C0 = (0.6, 0.86), (0.08, 0.2), (0.83, 0.2)
    N0 = (A0[0], B0[1])
    P0 = (A0[0], 0.45)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "N": pt("N", *N0), "P": pt("P", *P0)}
    g.update(segs("AB", "AC", "BC", "AN"))
    g.update(l1=P.line_fact("B", "N", "C"), l2=P.line_fact("A", "P", "N"),
             h1=eq([ang("A", "N", "B")], ["R"]), h2=eq([ang("A", "N", "C")], ["R"]),
             goal=goal())
    t, (A, B, C, N, Pp) = setup(g, *"ABCNP")
    t.step("rec.ray", [N, B, C], "C lies on the other side of N from B: the foot N falls between B and C, so P and B "
           "lie on the same side of AC and PB does not cut AC; C is first to be replaced by a point on NB whose "
           "distances from A and P are AC and PC",
           decision=(["same", "opposite"], "whether C lies on the same side of N as B (the foot beyond C) or on the "
                     "other side (the foot between B and C)"))
    t.step("g.join", [Pp, B], "join PB")
    t.step("g.join", [Pp, C], "join PC")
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
    return g, t


def line_x(t, a, b, c, d):
    m = t.coords
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = m[a], m[b], m[c], m[d]
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    u = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return x1 + u * (x2 - x1), y1 + u * (y2 - y1)
