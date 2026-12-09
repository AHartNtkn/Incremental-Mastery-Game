KIND = "relation"

# The greater circle with centre O and the less with centre Q touch within at T; the chord AB of the greater
# touches the less at P. What is asked: the angles ATP and PTB are equal.
#
# TP produced meets the greater circle again at M. The triangles QTP and OTM are isosceles with the angle at T
# common, so QP is parallel to OM; QP is at right angles to AB, so OM is too, and M is the middle of the arc AB:
# MA equals MB, and equal chords subtend equal angles at T. Where the steps differ is the centre O against the
# chord: on T's side of it, on it (AB a diameter), or beyond it. OM meets AB at N, and the right angle at N
# reaches the radius ON by a different step in each.

import math


def _figure(r, phi):
    """The greater circle about O with radius 0.4, the less of radius r touching it within at T; the chord
    touches the less at P, the direction from Q to P making the angle phi (degrees) with the x-axis."""
    O0, Rr = (0.5, 0.5), 0.4
    pol = lambda c, rad, deg: (c[0] + rad * math.cos(math.radians(deg)), c[1] + rad * math.sin(math.radians(deg)))
    T0 = pol(O0, Rr, -100)
    Q0 = pol(O0, Rr - r, -100)
    P0 = pol(Q0, r, phi)
    d = (-math.sin(math.radians(phi)), math.cos(math.radians(phi)))
    w = P.sub(P0, O0)
    b, c = P.dot(w, d), P.dot(w, w) - Rr * Rr
    A0 = P.add_at(P0, d, -b - math.sqrt(b * b - c))
    B0 = P.add_at(P0, d, -b + math.sqrt(b * b - c))
    k1, k2 = {"circle": ["O", "T"]}, {"circle": ["Q", "T"]}
    g = {"O": pt("O", *O0), "Q": pt("Q", *Q0), "T": pt("T", *T0), "A": dict(pt("A", *A0), on=[k1]),
         "B": dict(pt("B", *B0), on=[k1]), "P": dict(pt("P", *P0), on=[k2])}
    g.update(segs("AB"))
    # where O falls on the chord, the chord through the centre is a given straight line through O
    on = abs(P.dot(P.sub(O0, P0), (math.cos(math.radians(phi)), math.sin(math.radians(phi))))) < 1e-9
    g.update(k1=k1, k2=k2, h1=["touch_in", "OT", "QT", "T"], h2=["touch", "QT", "PA"],
             goal=eq([ang("A", "T", "P")], [ang("P", "T", "B")]))
    if on:
        order = sorted("APOB", key=lambda n: P.dot(P.sub(g[n]["at"], A0), d))
        g.update(l1=P.line_fact(order[0], order[1], order[2]), l2=P.line_fact(order[1], order[2], order[3]))
    else:
        g.update(l1=P.line_fact("A", "P", "B"))
    return g, on


def _trace(g, on, case):
    t = Trace(g)
    R = {n: t.g(n) for n in "OQTABP"}
    k1, k2 = t.g("k1"), t.g("k2")
    m = t.coords
    t.plan(["on the side of AB towards T", "on AB", "beyond AB from T"], case,
           "where the centre O of the greater circle lies against the chord AB", f"the centre O lies {case}")
    # the line of centres passes through the contact
    lOQT = line_of_centres_through_contact_within(t, k1, R["O"], R["Q"], R["T"], t.g("h1"),
                                           "the circles touch within at T: the straight line through their centres O, Q falls on T")
    # TP produced meets the greater circle at M
    t.step("g.join", [R["T"], R["P"]], "join TP")
    ray = t.produce(R["T"], R["P"], "produce TP beyond P to the greater circle")
    u = P.sub(m["P"], m["T"])
    u = (u[0] / math.hypot(*u), u[1] / math.hypot(*u))
    bb = P.dot(P.sub(m["T"], m["O"]), u)
    M = t.step("g.mark", [k1, ray, R["O"], R["T"], R["T"], R["P"]], "mark M where it meets the greater circle",
               result=pt("M", *P.add_at(m["T"], u, -2 * bb)))
    R["M"] = M
    # the triangles QTP, OTM are isosceles with the angle at T common: QP is parallel to OM
    t.step("g.join", [R["Q"], R["P"]], "join QP")
    rP = t.step("def.circle", [k2, R["Q"], R["T"], R["P"]], "P is on the less circle: QP equals QT")
    e1 = t.step("I.5", [rP], "QP equals QT: the angles QTP, QPT of the triangle QTP are equal")
    if not t.drawn("O", "T"):
        t.step("g.join", [R["O"], R["T"]], "join OT, through Q")
    t.step("g.join", [R["O"], M], "join OM")
    rM = t.step("def.circle", [k1, R["O"], R["T"], M], "M is on the greater circle: OM equals OT")
    e2 = t.step("I.5", [rM], "OM equals OT: the angles OTM, OMT of the triangle OTM are equal")
    a1 = t.step("fig.same_angle", [R["O"], R["T"], R["P"], R["Q"], lOQT], "Q is on TO: the angle QTP is the angle OTP")
    a2 = t.step("fig.same_angle", [R["P"], R["T"], R["O"], M], "M is on TP produced: the angle OTM is the angle OTP")
    a3 = t.step("fig.same_angle", [R["T"], M, R["O"], R["P"]], "P is on MT: the angle OMP is the angle OMT")
    q = t.step("ax.trans", [e1, a1], "so the angle QPT equals the angle OTP")
    q = t.step("ax.trans", [q, a2], "which is the angle OTM")
    q = t.step("ax.trans", [q, e2], "which equals the angle OMT")
    q = t.step("ax.trans", [q, a3], "which is the angle OMP: the exterior angle TPQ equals the interior and opposite angle PMO")
    pQM = t.step("I.28.ext", [q, R["P"], R["Q"], M, R["O"], R["P"], M, R["T"]],
                 "TM falls on PQ and MO making the exterior angle TPQ equal to the interior and opposite angle PMO: PQ is parallel to MO")
    # where OM meets the chord
    if on:
        N, nN = R["O"], "O"
    else:
        N = line_meet(t, R["O"], M, R["A"], R["B"], "N")
        R["N"] = N
        nN = "N"
    # the radius QP is at right angles to the chord, which touches the less circle at P
    rQPN = tangent_at_right_angles_to_radius(t, k2, R["Q"], R["T"], R["P"], R["A"], N, t.g("h2"),
                            f"AB touches the less circle at P: the radius QP is at right angles to it, so the angle QP{nN} is right", radius=rP)
    c1 = t.step("I.29.alt", [pQM, R["Q"], R["P"], R["O"], M, R["P"], N],
                f"P{nN} falls on the parallels PQ and OM: the alternate angles QP{nN}, P{nN}M are equal")
    rNM = t.step("ax.trans", [c1, rQPN], f"so the angle P{nN}M is a right angle")
    # the angles at N on either side of the chord
    W = R["B"] if P.between(m["P"], t.coords[nN], m["B"]) else R["A"]
    V = R["A"] if W is R["B"] else R["B"]
    nW, nV = W.value["pt"], V.value["pt"]
    sPN = t.step("fig.same_angle", [R["P"], N, M, V], f"{nV} is on {nN}P: the angle {nV}{nN}M is the angle P{nN}M")
    rV = t.step("ax.trans", [sPN, rNM], f"so the angle {nV}{nN}M is a right angle")
    s = t.step("I.13", [M, N, R["A"], R["B"]], f"M{nN} stands on AB: the angles M{nN}A, M{nN}B together are two right angles")
    s = t.step("ax.subst", [s, rV], f"the angle M{nN}{nV} is a right angle", out=ang("M", nN, nV))
    rW = t.step("ax.cancel", [s], f"so the angle M{nN}{nW} is a right angle")
    rAB = {nV: rV, nW: rW}
    if on:
        # the chord is a diameter: OA and OB are radii
        rA = t.step("def.circle", [k1, R["O"], R["T"], R["A"]], "A is on the greater circle: OA equals OT")
        rB = t.step("def.circle", [k1, R["O"], R["T"], R["B"]], "B is on the greater circle: OB equals OT")
        half = t.step("ax.trans", [rA, rB], "so OA equals OB: O is the middle of AB")
    else:
        # the radius ON, on the line OM, is at right angles to the chord: it bisects it
        if case == "on the side of AB towards T":
            # N between O and M: the angle ONA is the one next to MNA
            s = t.step("I.13", [R["A"], N, R["O"], M], "AN stands on OM: the angles ANO, ANM together are two right angles")
            s = t.step("ax.subst", [s, rAB["A"]], "the angle ANM is a right angle", out=ang("A", "N", "M"))
            rO = t.step("ax.cancel", [s], "so the angle ONA is a right angle")
        else:
            # O between N and M: the angle ONA is the angle MNA
            s = t.step("fig.same_angle", [M, N, R["A"], R["O"]], "O is on NM: the angle ONA is the angle MNA")
            rO = t.step("ax.trans", [s, rAB["A"]], "so the angle ONA is a right angle")
        half = perpendicular_from_centre_bisects_chord(t, k1, R["O"], R["T"], R["A"], R["B"], N, rO,
                                                          reason="ON is drawn from the centre at right angles to the chord AB: it bisects it")
    # the triangles MNA, MNB: MA equals MB
    t.step("g.join", [M, R["A"]], "join MA")
    t.step("g.join", [M, R["B"]], "join MB")
    cm = t.step("ax.common", [M, N], f"M{nN} is common to the triangles M{nN}A, M{nN}B")
    rr = t.step("ax.trans", [rAB["A"], rAB["B"]], f"the angles M{nN}A, M{nN}B are right angles, so they are equal")
    k = t.step("I.4", [cm, half, rr, M, N, R["A"], M, N, R["B"]],
               f"M{nN}, {nN}A equal M{nN}, {nN}B and contain equal angles: the base MA equals the base MB")
    eM = pick(k, eq([seg("A", "M")], [seg("B", "M")]))
    # equal chords subtend equal angles at T
    t.step("g.join", [R["T"], R["A"]], "join TA")
    t.step("g.join", [R["T"], R["B"]], "join TB")
    h = equal_chords_subtend_equal_angles_in_segments_greater_than_semicircles(t, k1, R["O"], R["T"], R["A"], M, R["T"], M, R["B"], R["T"], eM,
                                     reason="the chords AM, MB are equal: the angles ATM, MTB they subtend at T are equal")
    f1 = t.step("fig.same_angle", [M, R["T"], R["A"], R["P"]], "P is on TM: the angle ATP is the angle ATM")
    f2 = t.step("fig.same_angle", [M, R["T"], R["B"], R["P"]], "and the angle PTB is the angle MTB")
    t.step("ax.trans", [t.step("ax.trans", [f1, h], "so the angle ATP equals the angle MTB"), f2],
           "which is the angle PTB: the segments AP, PB of the chord subtend equal angles at T")
    return t


def solve():
    out, first = [], None
    # the less circle's radius sets where O falls: O's distance from the chord, towards T, is
    # r + (0.4 - r) cos 125 degrees for this slope of the chord
    c = math.cos(math.radians(125))
    r_on = -0.4 * c / (1 - c)
    names_ = {"on the side of AB towards T": "parallel_radii", "on AB": "parallel_radii_chord_a_diameter",
              "beyond AB from T": "parallel_radii_centre_beyond_chord"}
    for case, r in (("on the side of AB towards T", 0.2), ("on AB", r_on), ("beyond AB from T", 0.11)):
        g, on = _figure(r, 25)
        t = _trace(g, on, case)
        if first is None:
            first = g
        else:
            t.goal = g["goal"]
        out.append((names_[case], t))
    return first, out
