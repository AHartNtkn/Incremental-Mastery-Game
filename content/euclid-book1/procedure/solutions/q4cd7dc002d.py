KIND = "locus"


def solve():
    import math
    L = 0.8
    M0, th = (0.55, 0.52), math.radians(-24)
    P0 = (M0[0] - L / 2 * math.cos(th), M0[1] - L / 2 * math.sin(th))
    Q0 = (M0[0] + L / 2 * math.cos(th), M0[1] + L / 2 * math.sin(th))
    pts = [("A", (0.1, 0.2)), ("B", (0.1 + L, 0.2)), ("C", (0.1 + L, 0.2 + 0.75 * L)), ("D", (0.1, 0.2 + 0.75 * L)),
           ("P", P0), ("Q", Q0), ("M", M0),
           ("K", (0.1 + L / 2 * math.cos(math.radians(35)), 0.2 + L / 2 * math.sin(math.radians(35))))]
    g = place(pts, 7)
    g.update(segs("AB", "BC", "CD", "DA", "PQ"))
    g.update(l1=P.line_fact("P", "M", "Q"),
             h1=eq([ang("D", "A", "B")], ["R"]), h2=eq([ang("A", "B", "C")], ["R"]), h3=eq([ang("B", "C", "D")], ["R"]),
             h4=eq([ang("C", "D", "A")], ["R"]), h5=eq([seg("A", "D")] * 4, [seg("A", "B")] * 3),
             h6=eq([seg("P", "Q")], [seg("A", "B")]), h7=eq([seg("P", "M")], [seg("M", "Q")]),
             h8=eq([seg("A", "K")] * 2, [seg("A", "B")]),
             goal=[eq([seg("K", "X")], [seg("K", "Y")]), eq([seg("X", "Y")], [seg("A", "B")]),
                   ["not", gt([seg("A", "B")], [seg("A", "M")] * 2)]])
    t, (A, B, C, D, Pp, Q, M, K) = setup(g, *"ABCDPQMK")
    # K a point within the rectangle half the rod from A (on the circle with centre A and radius half the rod): it
    # is the middle point of a position of the rod with its ends
    # on the sides at A
    k = t.step("g.circle", [K, A], "with centre K and distance KA describe a circle")
    m = t.coords
    u = P.sub(m["B"], m["A"])
    s_ = 2 * P.dot(P.sub(m["K"], m["A"]), u) / P.dot(u, u)
    X = t.step("g.mark", [k, t.g("sAB"), K, A, B], "mark X where the circle cuts AB again",
               result=pt("X", m["A"][0] + s_ * u[0], m["A"][1] + s_ * u[1]))
    Y = line_meet(t, X, K, A, D, "Y")
    rX = t.step("def.circle", [k, K, A, X], "X is on the circle with centre K: KX equals KA")
    t.step("g.join", [A, K], "join AK")
    i1 = t.step("I.5", [rX], "KA equals KX: the base angles KAX, KXA are equal")
    y1 = t.step("fig.same_angle", [B, A, D, X], "X is on AB, so the angle DAX is the angle DAB")
    y2 = t.step("fig.same_angle", [D, A, X, Y], "Y is on AD, so the angle XAY is the angle XAD")
    rr = t.step("ax.trans", [y2, y1], "so the angle XAY is the angle DAB")
    rr = t.step("ax.trans", [rr, t.g("h1")], "a right angle")
    s1 = t.step("I.32.sum", [A, X, Y], "the three angles of the triangle AXY together equal two right angles")
    s1 = t.step("ax.subst", [s1, rr], "the angle XAY is a right angle", out=ang("X", "A", "Y"))
    s1 = t.step("ax.cancel", [s1], "take one right angle from both: the angles AXY, AYX together equal a right angle")
    w = t.step("fig.ang_sum", [X, A, Y, K], "AK falls within the angle XAY: it is the angles XAK, KAY together")
    w = t.step("ax.trans", [rr, w], "so the angles XAK, KAY together equal a right angle")
    s1 = t.step("ax.trans", [s1, w], "so the angles AXY, AYX together equal the angles XAK, KAY together")
    z1 = t.step("fig.same_angle", [Y, X, A, K], "K is on XY, so the angle AXY is the angle AXK")
    z2 = t.step("fig.same_angle", [X, Y, A, K], "K is on YX, so the angle AYX is the angle AYK")
    s1 = t.step("ax.subst", [s1, z1], "the angle AXY is the angle AXK", out=ang("A", "X", "Y"))
    s1 = t.step("ax.subst", [s1, i1], "which equals the angle KAX", out=ang("A", "X", "K"))
    s1 = t.step("ax.cancel", [s1], "take it from both: the angle AYX equals the angle KAY")
    s1 = t.step("ax.trans", [z2, s1], "so the angle AYK equals the angle KAY")
    rY = t.step("I.6", [s1], "the angles KAY, KYA of the triangle AKY are equal: KY equals KA")
    t.step("ax.trans", [rX, rY], "KX and KY both equal KA: K is the middle point of XY")
    u1 = t.step("fig.seg_sum", [X, K, Y], "K is on XY: XY is XK, KY together")
    u1 = t.step("ax.subst", [u1, rX], "XK equals KA", out=seg("K", "X"))
    u1 = t.step("ax.subst", [u1, rY], "and KY equals KA: XY is twice AK", out=seg("K", "Y"))
    t.step("ax.trans", [u1, t.g("h8")], "twice AK is AB: XY equals AB, so the rod can lie with its ends X, Y on the sides "
                                         "at A and its middle point at K")
    # the middle point of the rod is never nearer to A than half the rod
    # the supposed figure (not drawn to scale): M nearer to A than half the rod, the rod within the angle BAD
    a0, r0 = (0.1, 0.2), 0.3
    P1 = (a0[0] + r0 * math.cos(math.radians(130)), a0[1] + r0 * math.sin(math.radians(130)))
    Q1 = (a0[0] + r0 * math.cos(math.radians(20)), a0[1] + r0 * math.sin(math.radians(20)))
    fig = {"A": pt("A", *a0), "B": pt("B", 0.9, 0.2), "D": pt("D", -0.3, 0.6), "P": pt("P", *P1), "Q": pt("Q", *Q1),
           "M": pt("M", (P1[0] + Q1[0]) / 2, (P1[1] + Q1[1]) / 2), "s1": {"seg": "AB"}, "s2": {"seg": "AD"},
           "s3": {"seg": "PQ"}}

    def argue(sub, sup, args):
        A_, B_, D_, P_, Q_, M_ = (sub.g(k) for k in "ABDPQM")
        h6, h7, h1 = args
        for X_, x in ((P_, "P"), (M_, "M"), (Q_, "Q")):
            sub.step("g.join", [A_, X_], f"join A{x}")
        u = sub.step("ax.subst", [sup, h6], "the rod PQ is equal to AB: PQ is greater than twice AM", out=seg("A", "B"))
        w = sub.step("fig.seg_sum", [P_, M_, Q_], "M is on PQ: PQ is PM, MQ together")
        w = sub.step("ax.subst", [w, h7], "MQ equals PM: PQ is twice PM", out=seg("M", "Q"))
        u = sub.step("ax.subst", [u, w], "so twice PM is greater than twice AM", out=seg("P", "Q"))
        u = sub.step("ax.halves_unequal", [u], "halves of unequals are unequal: PM is greater than AM")
        v = sub.step("ax.subst", [u, h7], "and MQ, equal to PM, is greater than AM", out=seg("P", "M"))
        g1 = sub.step("I.18", [u], "in the triangle AMP the greater side MP has the greater angle opposite it: the angle MAP is greater than the angle MPA")
        g2 = sub.step("I.18", [v], "in the triangle AMQ the angle MAQ is greater than the angle MQA")
        g3 = sub.step("ax.add_unequal", [g1, g2], "add: the angles MAP, MAQ together are greater than the angles MPA, MQA together")
        w = sub.step("fig.ang_sum", [P_, A_, Q_, M_], "AM falls within the angle PAQ: it is the angles PAM, MAQ together")
        g3 = sub.step("ax.subst", [g3, w], "so the angle PAQ is greater than the angles MPA, MQA together", out=ang("M", "A", "P"))
        x1 = sub.step("fig.same_angle", [Q_, P_, A_, M_], "M is on PQ, so the angle APQ is the angle APM")
        x2 = sub.step("fig.same_angle", [P_, Q_, A_, M_], "M is on QP, so the angle AQP is the angle AQM")
        g3 = sub.step("ax.subst", [g3, x1], "the angle MPA is the angle QPA", out=ang("A", "P", "M"))
        g3 = sub.step("ax.subst", [g3, x2], "the angle MQA is the angle PQA: the angle PAQ is greater than the other two angles of the triangle APQ", out=ang("A", "Q", "M"))
        cm = sub.step("ax.common", [P_, A_, Q_], "add the angle PAQ to both")
        g4 = sub.step("ax.add_unequal", [g3, cm], "twice the angle PAQ is greater than the three angles of the triangle APQ")
        s3 = sub.step("I.32.sum", [A_, P_, Q_], "the three angles of the triangle APQ together equal two right angles")
        g4 = sub.step("ax.subst", [g4, s3], "so twice the angle PAQ is greater than two right angles", out=ang("A", "P", "Q"))
        g4 = sub.step("ax.halves_unequal", [g4], "halves of unequals: the angle PAQ is greater than a right angle")
        k1 = sub.step("ax.whole_part_ang", [B_, A_, D_, P_], "the rod is within the rectangle: AP falls within the angle BAD, so the angle BAD is greater than the angle BAP")
        k2 = sub.step("ax.whole_part_ang", [P_, A_, B_, Q_], "and AQ within the angle BAP, so the angle BAP is greater than the angle PAQ")
        k3 = sub.step("ax.trans_unequal", [k1, k2], "so the angle BAD is greater than the angle PAQ")
        k3 = sub.step("ax.trans_unequal", [k3, h1], "the angle BAD is a right angle: a right angle is greater than the angle PAQ")
        sub.step("ax.absurd", [g4, k3], "but the angle PAQ is greater than a right angle: impossible")
    t.suppose(gt([seg("A", "B")], [seg("A", "M")] * 2), fig, [t.g("h6"), t.g("h7"), t.g("h1")],
              "suppose the middle point M of the rod in any position within the rectangle were nearer to A than half the rod: "
              "AB greater than twice AM", argue)
    return g, [("half_the_rod_from_the_corners", t)]
