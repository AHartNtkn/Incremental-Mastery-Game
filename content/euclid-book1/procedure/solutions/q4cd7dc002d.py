KIND = "locus"

# The rectangle ABCD, AB the longer side, AD three quarters of it; the rod is as long as AB. The answer: the middle
# point of the rod is never nearer to a corner than half the rod, and every point of the rectangle half the rod from
# a corner, up to the straight line through the middles of the shorter sides, is the middle point of a position of
# the rod. So the boundary is four arcs of circles with the corners for centres and half the rod for radius, each
# from the middle of a longer side to the straight line through the middles of the shorter sides, where it meets the
# arc about the next corner.
#
# Corner A only: the rectangle's two lines of symmetry swap A with B and with D, and B with C, so the traces at B,
# C and D are these with the letters swapped.
#
# I. Every position of the rod within the rectangle: the middle point M is not nearer to A than half the rod
#    (AB not greater than twice AM). Where the rod lies with respect to the angle at A, one trace each:
#    both ends within the angle BAD (A not on the rod's straight line); one end on a side at A; one end on each
#    side at A; an end at A itself; the rod on a straight line through A. A rod on a side at A lies on AB, its ends
#    at A and B (AD is shorter than the rod), which is the trace with an end at A.
# II. Every point K of the rectangle half the rod from A (AB twice AK) on the same side of FH as A, F the middle of
#    AD and FH parallel to AB, is the middle point of a rod XY within the rectangle: K on AB (the rod is AB
#    itself); K within the rectangle and short of FH (X on AB, Y on AD); K on FH (the rod's end is D).
# III. A point K of the rectangle half the rod from A beyond FH is nearer to D than half the rod, so by I at D no
#    middle point is there and the arc about A ends on FH: K within the rectangle, and K on AD.

import math

L, A0 = 0.8, (0.1, 0.2)


def _at(r, deg, o=A0):
    return (o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg)))


def _rect(extra):
    """The rectangle ABCD with AB the longer side and AD the shorter, 4 AD = 3 AB, with the further points `extra`."""
    pts = [("A", A0), ("B", (A0[0] + L, A0[1])), ("C", (A0[0] + L, A0[1] + 0.75 * L)), ("D", (A0[0], A0[1] + 0.75 * L))]
    g = place(pts + list(extra), 7)
    g.update(segs("AB", "BC", "CD", "DA"))
    # AB the longer side, AD the shorter, three quarters of it
    g.update(h0=gt([seg("A", "B")], [seg("A", "D")]), h1=eq([ang("D", "A", "B")], ["R"]), h2=eq([ang("A", "B", "C")], ["R"]), h3=eq([ang("B", "C", "D")], ["R"]),
             h4=eq([ang("C", "D", "A")], ["R"]), h5=eq([seg("A", "D")] * 4, [seg("A", "B")] * 3))
    return g


NEVER_NEARER = ["not", gt([seg("A", "B")], [seg("A", "M")] * 2)]

# ---------------------------------------------------------------- I. the middle point is never nearer A than half the rod


def _rod(P0, Q0, data=()):
    M0 = ((P0[0] + Q0[0]) / 2, (P0[1] + Q0[1]) / 2)
    g = _rect([("P", P0), ("Q", Q0), ("M", M0)])
    g.update(segs("PQ"))
    g.update(l1=P.line_fact("P", "M", "Q"), h6=eq([seg("P", "Q")], [seg("A", "B")]), h7=eq([seg("P", "M")], [seg("M", "Q")]))
    for k, v in data:
        g[k] = v
    return g


def _end_on(t, X, what, data=()):
    """Read which of the sides at A the point X (`what`: the rod's end, or the point K) lies on."""
    A, B, D = (t.points[c] for c in "ABD")
    x = X.value["pt"]
    r = t.step("rec.on_line", [X, A, B, A, D] + list(data), "",
               decision=(["AB", "AD", "AB+AD", "none"], f"which of the sides AB, AD at the corner A {what} lies on: AB, AD, both, or neither")).value
    t.steps[-1]["reason"] = {"none": f"{x} is on neither side at A: it lies within the angle BAD",
                             "AB": f"{x} is on the side AB", "AD": f"{x} is on the side AD",
                             "AB+AD": f"the end {x} of the rod is on both sides AB, AD: the rod has an end at the corner"}[r]
    return r


def _nearer(sub, sup, args):
    """The supposed figure: AB greater than twice AM. Then the angle PAQ is greater than a right angle, against
    `bound` (a right angle greater than the angle PAQ, or equal to it)."""
    A_, P_, Q_, M_ = (sub.g(k) for k in "APQM")
    h6, h7, bound = args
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
    sub.step("ax.absurd", [g4, bound], "but the angle PAQ is " + ("less than" if P.one_fact(bound.value)[0] == ">" else "equal to") +
             " a right angle: impossible")


def _suppose_nearer(t, bound):
    """Suppose M nearer to A than half the rod, on a figure of its own (not drawn to scale: the angle PAQ obtuse)."""
    P1, Q1 = _at(0.3, 130), _at(0.3, 20)
    fig = {"A": pt("A", *A0), "P": pt("P", *P1), "Q": pt("Q", *Q1), "M": pt("M", (P1[0] + Q1[0]) / 2, (P1[1] + Q1[1]) / 2),
           "s1": {"seg": "PQ"}}
    t.suppose(gt([seg("A", "B")], [seg("A", "M")] * 2), fig, [t.g("h6"), t.g("h7"), bound],
              "suppose the middle point M were nearer to A than half the rod: AB greater than twice AM", _nearer)


def _within_the_angle():
    """Both ends within the angle BAD, A not on the rod's straight line."""
    M0, th = (0.5, 0.5), math.radians(-35)
    P0 = (M0[0] - L / 2 * math.cos(th), M0[1] - L / 2 * math.sin(th))
    Q0 = (M0[0] + L / 2 * math.cos(th), M0[1] + L / 2 * math.sin(th))
    g = _rod(P0, Q0)
    g["goal"] = NEVER_NEARER
    t, (A, B, D, Pp, Q, M) = setup(g, *"ABDPQM")
    _end_on(t, Pp, "the end")
    _end_on(t, Q, "the end")
    r = t.step("rec.on_line", [A, Pp, Q], "", decision=(["PQ", "none"], "whether A is on the straight line of the rod PQ")).value
    t.steps[-1]["reason"] = "A is not on the straight line PQ"
    assert r == "none"
    w = t.step("rec.between", [A, B, Pp, Q], "", decision=(["AB", "AP", "AQ"], "which of AB, AP, AQ falls within the angle the other two make"))
    t.steps[-1]["reason"] = "AQ falls within the angle BAP"
    assert w.value == "AQ"
    k1 = t.step("ax.whole_part_ang", [B, A, D, Pp], "AP falls within the angle BAD: the angle BAD is greater than the angle BAP")
    k2 = t.step("ax.whole_part_ang", [Pp, A, B, Q], "AQ falls within the angle BAP: the angle BAP is greater than the angle PAQ")
    k3 = t.step("ax.trans_unequal", [k1, k2], "so the angle BAD is greater than the angle PAQ")
    k3 = t.step("ax.trans_unequal", [k3, t.g("h1")], "the angle BAD is a right angle: a right angle is greater than the angle PAQ")
    _suppose_nearer(t, k3)
    return g, t


def _one_end_on_a_side():
    """The end P on the side AD, Q within the angle BAD."""
    P0 = (A0[0], A0[1] + 0.5)
    Q0 = (A0[0] + math.sqrt(L * L - 0.35 ** 2), A0[1] + 0.15)
    g = _rod(P0, Q0, [("l2", P.line_fact("A", "P", "D"))])
    t, (A, B, D, Pp, Q) = setup(g, *"ABDPQ")
    _end_on(t, Pp, "the end", [t.g("l2")])
    _end_on(t, Q, "the end")
    a = t.step("fig.same_angle", [D, A, Q, Pp], "P is on AD, so the angle PAQ is the angle DAQ")
    k = t.step("ax.whole_part_ang", [D, A, B, Q], "AQ falls within the angle DAB: the angle DAB is greater than the angle DAQ")
    k = t.step("ax.subst", [k, a], "the angle DAQ is the angle PAQ", out=ang("D", "A", "Q"))
    k = t.step("ax.trans_unequal", [k, t.g("h1")], "the angle BAD is a right angle: a right angle is greater than the angle PAQ")
    _suppose_nearer(t, k)
    return t


def _ends_on_both_sides():
    """The end P on AD and Q on AB."""
    a = 0.45
    g = _rod((A0[0], A0[1] + a), (A0[0] + math.sqrt(L * L - a * a), A0[1]),
             [("l2", P.line_fact("A", "P", "D")), ("l3", P.line_fact("A", "Q", "B"))])
    t, (A, B, D, Pp, Q) = setup(g, *"ABDPQ")
    _end_on(t, Pp, "the end", [t.g("l2"), t.g("l3")])
    _end_on(t, Q, "the end", [t.g("l2"), t.g("l3")])
    a1 = t.step("fig.same_angle", [D, A, Q, Pp], "P is on AD, so the angle PAQ is the angle DAQ")
    a2 = t.step("fig.same_angle", [B, A, D, Q], "Q is on AB, so the angle DAQ is the angle DAB")
    k = t.step("ax.trans", [a1, a2], "so the angle PAQ is the angle DAB")
    k = t.step("ax.trans", [k, t.g("h1")], "a right angle")
    _suppose_nearer(t, k)
    return t


def _contradicts(t, fact, why):
    """AB greater than twice AM against `fact`, on the trace's own figure."""
    fig = {k: v for k, v in t.givens.items() if P.is_point(v)}

    def argue(sub, sup, args):
        sub.step("ax.absurd", [sup, args[0]], why)
    t.suppose(gt([seg("A", "B")], [seg("A", "M")] * 2), fig, [fact],
              "suppose the middle point M were nearer to A than half the rod: AB greater than twice AM", argue)


def _end_at_the_corner():
    """The rod AQ: its end at the corner A."""
    Q0 = _at(L, 40)
    M0 = ((A0[0] + Q0[0]) / 2, (A0[1] + Q0[1]) / 2)
    g = _rect([("Q", Q0), ("M", M0)])
    g.update(segs("AQ"))
    g.update(l1=P.line_fact("A", "M", "Q"), h6=eq([seg("A", "Q")], [seg("A", "B")]), h7=eq([seg("A", "M")], [seg("M", "Q")]))
    t, (A, Q, M) = setup(g, *"AQM")
    _end_on(t, A, "the end")
    s = t.step("fig.seg_sum", [A, M, Q], "M is on AQ: AQ is AM, MQ together")
    s = t.step("ax.subst", [s, t.g("h7")], "MQ equals AM: AQ is twice AM", out=seg("M", "Q"))
    s = t.step("ax.trans", [t.g("h6"), s], "AQ is the rod, equal to AB: AB is twice AM")
    _contradicts(t, s, "but AB is twice AM: impossible")
    return t


def _on_a_line_through_the_corner():
    """The rod PQ on a straight line through A, P nearer to A."""
    u = 38
    g = _rod(_at(0.1, u), _at(0.1 + L, u), [("l1", ["line", "APMQ"])])
    t, (A, Pp, Q, M) = setup(g, *"APQM")
    t.step("rec.on_line", [A, Pp, Q, t.g("l1")], "A is on the straight line of the rod PQ",
           decision=(["PQ", "none"], "whether A is on the straight line of the rod PQ"))
    r = t.step("rec.ray", [Pp, M, A], "", decision=(["same", "opposite"], "whether A lies on the ray from P through M, or beyond P")).value
    t.steps[-1]["reason"] = "A lies beyond P: P is between A and M"
    assert r == "opposite"
    k = t.step("ax.whole_part_seg", [M, Pp, A], "P is between M and A: MA is greater than MP")
    k = t.step("ax.add_unequal", [k, k], "add: twice AM is greater than twice PM")
    w = t.step("fig.seg_sum", [Pp, M, Q], "M is on PQ: PQ is PM, MQ together")
    w = t.step("ax.subst", [w, t.g("h7")], "MQ equals PM: PQ is twice PM", out=seg("M", "Q"))
    k = t.step("ax.subst", [k, w], "so twice AM is greater than PQ", out=seg("M", "P"))
    k = t.step("ax.subst", [k, t.g("h6")], "PQ is the rod, equal to AB: twice AM is greater than AB", out=seg("P", "Q"))
    _contradicts(t, k, "but twice AM is greater than AB: impossible")
    return t


# ---------------------------------------------------------------- II. every point half the rod from A, short of FH, is a middle point

def _arc(K0, data=(), mid=True):
    """The rectangle with K, half the rod from A (AB twice AK); with F the middle of AD and FH parallel to AB, H on
    BC, where `mid`."""
    extra = [("K", K0)]
    if mid:
        extra += [("F", (A0[0], A0[1] + 0.375 * L)), ("H", (A0[0] + L, A0[1] + 0.375 * L))]
    g = _rect(extra)
    g["h8"] = eq([seg("A", "K")] * 2, [seg("A", "B")])
    if mid:
        g.update(segs("FH"))
        g.update(l1=P.line_fact("A", "F", "D"), l2=P.line_fact("B", "H", "C"), h9=eq([seg("A", "F")], [seg("F", "D")]),
                 h10=P.par("FH", "AB"))
    for k, v in data:
        g[k] = v
    return g


def _on_the_longer_side():
    """K on AB: the rod lies along AB."""
    g = _arc(_at(L / 2, 0), [("l1", P.line_fact("A", "K", "B"))], mid=False)
    t, (A, B, D, K) = setup(g, *"ABDK")
    t.goal = [eq([seg("A", "K")], [seg("K", "B")])]
    _end_on(t, K, "the point K", [t.g("l1")])
    s = t.step("fig.seg_sum", [A, K, B], "K is on AB: AB is AK, KB together")
    s = t.step("ax.trans", [t.g("h8"), s], "and AB is twice AK: AK, KB together equal twice AK")
    t.step("ax.cancel", [s], "take AK from both: KB equals AK, so the rod lying on AB, with its ends at A and B, has its middle point at K")
    return t


def _short_of_the_middle_line():
    """K within the rectangle, on the same side of FH as A."""
    g = _arc(_at(L / 2, 35))
    t, (A, B, D, F, H, K) = setup(g, *"ABDFHK")
    t.goal = [eq([seg("K", "X")], [seg("K", "Y")]), eq([seg("X", "Y")], [seg("A", "B")]),
              gt([seg("A", "B")], [seg("A", "X")]), gt([seg("A", "D")], [seg("A", "Y")])]
    sd = t.step("rec.side", [F, H, K, A], "", decision=(["same", "opposite"], "whether K is on the same side of FH as A, or beyond FH")).value
    t.steps[-1]["reason"] = "K is on the same side of FH as A"
    assert sd == "same"
    k = t.step("g.circle", [K, A], "with centre K and distance KA describe a circle")
    m = t.coords
    u = P.sub(m["B"], m["A"])
    s_ = 2 * P.dot(P.sub(m["K"], m["A"]), u) / P.dot(u, u)
    X = t.step("g.mark", [k, t.g("sAB"), K, A, B], "mark X where the circle cuts AB again",
               result=pt("X", m["A"][0] + s_ * u[0], m["A"][1] + s_ * u[1]))
    Y = line_meet(t, X, K, A, D, "Y")
    rX = t.step("def.circle", [k, K, A, X], "X is on the circle with centre K: KX equals KA")
    t.step("g.join", [A, K], "join AK")
    # K is the middle point of XY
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
    eXY = t.step("ax.trans", [rX, rY], "KX and KY both equal KA: K is the middle point of XY")
    u1 = t.step("fig.seg_sum", [X, K, Y], "K is on XY: XY is XK, KY together")
    u1 = t.step("ax.subst", [u1, rX], "XK equals KA", out=seg("K", "X"))
    u1 = t.step("ax.subst", [u1, rY], "and KY equals KA: XY is twice AK", out=seg("K", "Y"))
    t.step("ax.trans", [u1, t.g("h8")], "twice AK is AB: XY equals AB, so the rod can lie with its ends X, Y on the sides "
                                         "at A and its middle point at K")
    # X falls within AB
    v = t.step("I.20", [A, K, X], "in the triangle AKX the sides AK, KX together are greater than AX")
    v = t.step("ax.subst", [v, rX], "KX equals KA: twice AK is greater than AX", out=seg("K", "X"))
    t.step("ax.subst", [v, t.g("h8")], "twice AK is AB: AB is greater than AX, so X falls within AB", out=seg("A", "K"))
    # Y falls within AD, because K is short of FH
    N, pKN, _ = parallel_to_meet(t, K, A, B, A, F, "through K draw a straight line parallel to AB", name="N")
    pAX = t.step("fig.par_on_line", [pKN, A, B, X], "X is on AB, so KN is parallel to AX")
    eYN = parallel_through_middle_of_side_bisects_third_side(
        t, Y, X, A, K, N, eXY, pAX, "in the triangle YXA, KN is drawn through the middle point K of YX parallel to XA: "
                                      "it bisects YA, so YN equals NA")
    a1 = t.step("fig.seg_sum", [A, N, Y], "N is on AY: AY is AN, NY together")
    a1 = t.step("ax.subst", [a1, eYN], "NY equals AN: AY is twice AN", out=seg("N", "Y"))
    b1 = t.step("ax.whole_part_seg", [A, N, F], "N is between A and F: AF is greater than AN")
    b1 = t.step("ax.add_unequal", [b1, b1], "add: twice AF is greater than twice AN")
    b1 = t.step("ax.trans_unequal", [b1, a1], "twice AN is AY: twice AF is greater than AY")
    c1 = t.step("fig.seg_sum", [A, F, D], "F is on AD: AD is AF, FD together")
    c1 = t.step("ax.subst", [c1, t.g("h9")], "FD equals AF: AD is twice AF", out=seg("D", "F"))
    t.step("ax.trans_unequal", [b1, c1], "twice AF is AD: AD is greater than AY, so Y falls within AD and the rod XY "
                                         "within the rectangle")
    return t


def _on_the_middle_line():
    """K on FH: the rod's end is at D."""
    g = _arc((A0[0] + math.sqrt((L / 2) ** 2 - (0.375 * L) ** 2), A0[1] + 0.375 * L), [("l3", P.line_fact("F", "K", "H"))])
    t, (A, B, D, F, H, K) = setup(g, *"ABDFHK")
    t.goal = [eq([seg("K", "D")], [seg("K", "X")]), eq([seg("D", "X")], [seg("A", "B")]), gt([seg("A", "B")], [seg("A", "X")])]
    t.step("rec.on_line", [K, F, H, t.g("l3")], "K is on FH",
           decision=(["FH", "none"], "whether K is on FH, the straight line through the middles of the shorter sides"))
    X = line_meet(t, D, K, A, B, "X")
    p1 = t.step("fig.par_on_line", [t.g("h10"), F, H, K], "K is on FH, so FK is parallel to AB")
    p1 = t.step("fig.par_on_line", [p1, A, B, X], "X is on AB, so FK is parallel to AX")
    eDK = parallel_through_middle_of_side_bisects_third_side(
        t, D, A, X, F, K, t.g("h9"), p1, "in the triangle DAX, FK is drawn through the middle point F of DA parallel to "
                                         "AX: it bisects DX, so DK equals KX")
    y1 = t.step("fig.same_angle", [B, A, D, X], "X is on AB, so the angle DAX is the angle DAB")
    rA = t.step("ax.trans", [y1, t.g("h1")], "a right angle")
    t.step("g.join", [A, K], "join AK")
    eAK = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(
        t, D, A, X, K, eDK, rA, "DAX is right-angled at A and K is the middle point of DX: KA equals KD")
    u1 = t.step("fig.seg_sum", [D, K, X], "K is on DX: DX is DK, KX together")
    u1 = t.step("ax.subst", [u1, eDK], "KX equals DK: DX is twice DK", out=seg("K", "X"))
    u1 = t.step("ax.subst", [u1, eAK], "DK equals AK", out=seg("D", "K"))
    u1 = t.step("ax.subst", [u1, eAK], "and again: DX is twice AK", out=seg("D", "K"))
    t.step("ax.trans", [u1, t.g("h8")], "twice AK is AB: DX equals AB, so the rod can lie with its ends at D and at X on "
                                         "AB and its middle point at K")
    eKX = t.step("ax.trans", [eAK, eDK], "KA and KX both equal KD: KX equals KA")
    v = t.step("I.20", [A, K, X], "in the triangle AKX the sides AK, KX together are greater than AX")
    v = t.step("ax.subst", [v, eKX], "KX equals KA: twice AK is greater than AX", out=seg("K", "X"))
    t.step("ax.subst", [v, t.g("h8")], "twice AK is AB: AB is greater than AX, so X falls within AB", out=seg("A", "K"))
    return t


# ---------------------------------------------------------------- III. beyond FH the arc about A is nearer D than half the rod

def _beyond_the_middle_line():
    g = _arc(_at(L / 2, 65))
    t, (A, B, D, F, H, K) = setup(g, *"ABDFHK")
    t.goal = [gt([seg("A", "B")], [seg("D", "K")] * 2)]
    sd = t.step("rec.side", [F, H, K, A], "", decision=(["same", "opposite"], "whether K is on the same side of FH as A, or beyond FH")).value
    t.steps[-1]["reason"] = "K is beyond FH, on the side of D"
    assert sd == "opposite"
    S = line_meet(t, A, K, F, H, "S")
    t.step("g.join", [D, S], "join DS")
    p1 = t.step("fig.par_on_line", [t.g("h10"), F, H, S], "S is on FH, so FS is parallel to AB")
    i1 = t.step("I.29.int", [p1, F, S, A, B, F, A],
                "AF falls on the parallels FS, AB: the interior angles SFA, FAB together equal two right angles")
    a1 = t.step("fig.same_angle", [D, A, B, F], "F is on AD, so the angle FAB is the angle DAB")
    i1 = t.step("ax.subst", [i1, a1], "the angle FAB is the angle DAB", out=ang("B", "A", "F"))
    i1 = t.step("ax.subst", [i1, t.g("h1")], "a right angle", out=ang("B", "A", "D"))
    i1 = t.step("ax.cancel", [i1], "take one right angle from both: the angle AFS is a right angle")
    j1 = t.step("I.13", [S, F, A, D], "SF stands on AD: the angles SFA, SFD together equal two right angles")
    j1 = t.step("ax.subst", [j1, i1], "the angle SFA is a right angle", out=ang("A", "F", "S"))
    j1 = t.step("ax.cancel", [j1], "take one right angle from both: the angle DFS is a right angle")
    j1 = t.step("ax.trans", [i1, j1], "so the angles AFS, DFS are equal")
    cm = t.step("ax.common", [F, S], "FS is common to the triangles AFS and DFS")
    k = t.step("I.4", [t.g("h9"), cm, j1], "AF, FS equal DF, FS and contain equal angles: the bases SA and SD are equal")
    eSD = pick(k, eq([seg("A", "S")], [seg("D", "S")]))
    v = t.step("I.20", [D, S, K], "in the triangle DSK the sides DS, SK together are greater than DK")
    v = t.step("ax.subst", [v, eSD], "DS equals SA: AS, SK together are greater than DK", out=seg("D", "S"))
    w = t.step("fig.seg_sum", [A, S, K], "S is on AK: AK is AS, SK together")
    v = t.step("ax.subst", [v, w], "AS, SK together are AK: AK is greater than DK")
    v = t.step("ax.add_unequal", [v, v], "add: twice AK is greater than twice DK")
    t.step("ax.subst", [v, t.g("h8")], "twice AK is AB: AB is greater than twice DK. K is nearer to D than half the rod, "
                                       "where no middle point lies (the rod's middle point is never nearer a corner than "
                                       "half the rod): the arc about A ends on FH, where it meets the arc about D", out=seg("A", "K"))
    return t


def _on_the_shorter_side():
    """K on AD."""
    g = _arc((A0[0], A0[1] + L / 2), [("l1", P.line_fact("A", "K", "D"))], mid=False)
    t, (A, B, D, K) = setup(g, *"ABDK")
    t.goal = [gt([seg("A", "B")], [seg("D", "K")] * 2)]
    _end_on(t, K, "the point K", [t.g("l1")])
    s = t.step("fig.seg_sum", [A, K, D], "K is on AD: AD is AK, KD together")
    v = t.step("ax.subst", [t.g("h0"), t.g("h8")], "AB is twice AK: twice AK is greater than AD", out=seg("A", "B"))
    v = t.step("ax.subst", [v, s], "AD is AK, KD together: twice AK is greater than AK, KD together", out=seg("A", "D"))
    v = t.step("ax.subtract_unequal", [v, t.step("ax.common", [A, K], "AK is common")],
               "take AK from both: AK is greater than KD")
    v = t.step("ax.add_unequal", [v, v], "add: twice AK is greater than twice DK")
    t.step("ax.subst", [v, t.g("h8")], "twice AK is AB: AB is greater than twice DK. K is nearer to D than half the rod, "
                                       "where no middle point lies", out=seg("A", "K"))
    return t


def solve():
    g, t1 = _within_the_angle()
    never = "middle_point_never_nearer_a_corner_than_half_the_rod"
    every = "every_point_half_the_rod_from_a_corner_short_of_the_middle_line_a_middle_point"
    return g, [(never, t1), (never, _one_end_on_a_side()), (never, _ends_on_both_sides()),
               (never, _end_at_the_corner()), (never, _on_a_line_through_the_corner()),
               (every, _on_the_longer_side()), (every, _short_of_the_middle_line()), (every, _on_the_middle_line()),
               ("arc_about_a_corner_ends_on_the_middle_line", _beyond_the_middle_line()),
               ("arc_about_a_corner_ends_on_the_middle_line", _on_the_shorter_side())]
