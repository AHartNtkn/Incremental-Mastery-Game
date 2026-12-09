KIND = "locus"

# Given: a circle about O, two fixed points A and B on it, and any diameter PQ. Asked: the locus of X, where PA
# and QB meet. Let T be where the straight lines at right angles to OA at A and to OB at B meet (the tangents at A
# and B; A and B not the ends of one diameter). The locus is the circle about T through A (and B), less the two
# points where AT and BT produced beyond T meet it.
# Traces:
# (1)-(3) every meeting point X is on that circle: the centre of the circle described about ABX lies on both
#     perpendiculars. Where X falls: on PA between P and A and on QB between Q and B (within the circle); beyond
#     A on PA produced and beyond Q on BQ produced; beyond A and beyond B. (Beyond P and beyond B is the second
#     with A, P exchanged for B, Q.)
# (4)-(6) every point Z of that circle other than those two is a meeting point: ZA and ZB meet the circle about
#     O again at P and Q, the angle PBQ is a right angle, so PQ is a diameter. Z on the same side of both
#     perpendiculars as O (within the circle about O); beyond the perpendicular at A only; beyond both. (Beyond the
#     perpendicular at B only is the second with A and B exchanged.)
# (7) the point D where AT produced meets the circle about T is no meeting point: AD touches the circle about O at
#     A and meets it nowhere else (and so for the point where BT produced meets it).
# (8) A and B the ends of a diameter: PA and QB are parallel and never meet.
# Where Q falls at A (or P at B) the meeting point is A (B) itself, which is on the circle about T through A and
# B: nothing to prove.

_O0, _R0 = (0.5, 0.78), 0.2
_AB = [200, 320]          # where A and B are on the circle about O, in degrees


def _at(deg):
    return (_O0[0] + _R0 * math.cos(math.radians(deg)), _O0[1] + _R0 * math.sin(math.radians(deg)))


def _T0():
    """Where the straight lines at right angles to OA at A and to OB at B meet."""
    A0, B0 = _at(_AB[0]), _at(_AB[1])
    perp = lambda p: (p[0] - (p[1] - _O0[1]), p[1] + (p[0] - _O0[0]))
    return _line_meet(A0, perp(A0), B0, perp(B0))[0]


def _meeting(p):
    """X where PA and QB meet, P at `p` degrees and Q at the other end of the diameter."""
    return _line_meet(_at(p), _at(_AB[0]), _at(p + 180), _at(_AB[1]))[0]


# ---------------------------------------------------------------- (1)-(3): every meeting point is on the circle

def _forward_figure(p):
    m = {"O": _O0, "A": _at(_AB[0]), "B": _at(_AB[1]), "P": _at(p), "Q": _at(p + 180), "X": _meeting(p)}
    k = {"circle": ["O", "A"]}
    g = {n: pt(n, *xy) for n, xy in m.items()}
    for n in "BPQ":
        g[n] = dict(g[n], on=[k])
    la, lb = P.order_on_line("PAX", m), P.order_on_line("QBX", m)
    g.update(segs("PQ", la[0] + la[2], lb[0] + lb[2]))
    g.update(k=k, l1=P.line_fact("P", "O", "Q"), l2=P.line_fact(*la), l3=P.line_fact(*lb))
    return g


def _forward(p):
    """X lies on the circle described about ABX, whose centre E is where the straight lines at right angles to OA
    at A and to OB at B meet: one circle for every diameter. The angle PBX is right (the angle in a semicircle),
    so the angles APB, AXB make a right angle (X beyond A) or AXB is a right angle and APB (X between P and A);
    the angles AOB, AEB at the centres are double APB and AXB (or, X on the lesser arc, AEB is what twice AXB
    falls short of four right angles), so they make two right angles; the four-sided figure EAOB, whose angles at
    A and B are equal (I.8), has them right."""
    g = _forward_figure(p)
    t, (O, A, B, Pp, Q, X) = setup(g, *"OABPQX")
    k = t.g("k")
    a_side = t.step("rec.ray", [A, Pp, X], "", decision=(["same", "opposite"],
                    "where X falls on the straight line PA: on the side of A towards P, or on PA produced beyond A")).value
    t.steps[-1]["reason"] = {"same": "X falls on the side of A towards P", "opposite": "X falls on PA produced beyond A"}[a_side]
    b_side = t.step("rec.ray", [B, Q, X], "", decision=(["same", "opposite"],
                    "where X falls on the straight line QB: on the side of B towards Q, or on QB produced beyond B")).value
    t.steps[-1]["reason"] = {"same": "X falls on the side of B towards Q", "opposite": "X falls on QB produced beyond B"}[b_side]
    # the circle through A, B, X, whose centre is to be found on the two perpendiculars
    kE, E, _, ons = circle_described_about_triangle(t, A, B, X, "describe a circle about the triangle ABX")
    e = E.value["pt"]
    # the angle PBX is a right angle: PBQ is the angle in a semicircle
    t.step("g.join", [Pp, B], "join PB")
    rB = angle_in_semicircle_right(t, k, O, Pp, Q, B, "B is on the circle, and PQ is a diameter: the angle PBQ, in a semicircle, "
                                   "is a right angle", through=A)
    if b_side == "opposite":
        x = t.step("I.13", [Pp, B, Q, X], "PB stands on the straight line QX: the angles PBQ, PBX together equal two right angles")
        x = t.step("ax.subst", [x, rB], "the angle PBQ is a right angle", out=ang("P", "B", "Q"))
        rX = t.step("ax.cancel", [x], "take one right angle from both: the angle PBX is a right angle")
    else:
        x = t.step("fig.same_angle", [Q, B, Pp, X], "X is on BQ, so the angle PBX is the angle PBQ")
        rX = t.step("ax.trans", [x, rB], "so the angle PBX is a right angle")
    # so the angles BPX, BXP of the triangle PBX together make a right angle
    s = t.step("I.32.sum", [Pp, B, X], "the three angles of the triangle PBX together equal two right angles")
    s = t.step("ax.subst", [s, rX], "the angle PBX is a right angle", out=ang("P", "B", "X"))
    s = t.step("ax.cancel", [s], "take one right angle from both: the angles BPX, BXP together equal a right angle")
    a1 = t.step("fig.same_angle", [X, Pp, B, A], "A is on PX, so the angle BPX is the angle BPA")
    s = t.step("ax.subst", [s, a1], "put the angle APB for the angle BPX", out=ang("B", "P", "X"))
    cO = angle_at_centre_double_angle_at_circumference(t, k, O, A, Pp, A, B,
            reason="the angle AOB at the centre is double the angle APB at the circumference on the same base AB")
    if a_side == "opposite":
        # X beyond A: XA falls on XP, the angles APB, AXB together make a right angle, and X is on the greater arc
        a2 = t.step("fig.same_angle", [Pp, X, B, A], "A is on XP, so the angle BXP is the angle BXA")
        s = t.step("ax.subst", [s, a2], "put the angle AXB for the angle BXP: the angles APB, AXB together equal a right angle",
                   out=ang("B", "X", "P"))
        cE = angle_at_centre_double_angle_at_circumference(t, kE, E, A, X, A, B, ons,
                reason=f"the angle A{e}B at the centre is double the angle AXB at the circumference on the same base AB")
        d = t.step("ax.doubles", [s], "doubles of equals are equal: two right angles equal twice the angles APB, AXB together")
        d = t.step("ax.subst", [d, cO], "put the angle AOB for twice the angle APB", out=ang("A", "P", "B"))
        d = t.step("ax.subst", [d, cE], f"and the angle A{e}B for twice the angle AXB: the angles AOB, A{e}B together equal two right angles",
                   out=ang("A", "X", "B"))
    else:
        # X between P and A, within the circle about O: the angle AXB is a right angle and the angle APB together
        x = t.step("I.13", [B, X, A, Pp], "BX stands on the straight line AP: the angles BXA, BXP together equal two right angles")
        c = t.step("ax.common", [A, Pp, B], "the angle APB equals itself")
        x = t.step("ax.add", [x, c], "add the angle APB to both",
                   result=eq([ang("B", "X", "A"), ang("B", "X", "P"), ang("A", "P", "B")], ["R", "R", ang("A", "P", "B")]))
        x = t.step("ax.subst", [x, s], "the angles APB, BXP together are a right angle", out=ang("B", "X", "P"))
        x = t.step("ax.cancel", [x], "take one right angle from both: the angle AXB equals a right angle and the angle APB together")
        # X is on the lesser arc of the circle about ABX
        q4 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, kE, E, A, X, A, B, ons,
                reason=f"X is on the lesser arc AB: the angle A{e}B at the centre and twice the angle AXB together equal four right angles")
        q4 = t.step("ax.subst", [q4, x], "put a right angle and the angle APB for the angle AXB", out=ang("A", "X", "B"))
        q4 = t.step("ax.subst", [q4, x], "in both places", out=ang("A", "X", "B"))
        q4 = t.step("ax.subst", [q4, cO], "put the angle AOB for twice the angle APB", out=ang("A", "P", "B"))
        d = t.step("ax.cancel", [q4], f"take two right angles from both: the angles AOB, A{e}B together equal two right angles")
    # the four-sided figure EAOB: its angles at A and B are equal, and together make two right angles
    t.step("g.join", [O, E], f"join O{e}")
    q = quadrilateral_angles_equal_four_right_angles(t, E, A, O, B, f"the four angles of the four-sided figure {e}AOB together equal four right angles")
    eEA = radius_to(t, kE, E, A, B, ons, f"B is on the circle about {e}: {e}B equals {e}A")
    eOA = radius_to(t, k, O, A, B, None, "B is on the circle about O: OB equals OA")
    cm = t.step("ax.common", [O, E], f"O{e} is common to the triangles {e}AO, {e}BO")
    k8 = t.step("I.8", [eEA, eOA, cm], f"{e}A, AO equal {e}B, BO and the base {e}O is common: the angles {e}AO, {e}BO are equal")
    q = t.step("ax.subst", [q, d], f"put two right angles for the angles A{e}B, AOB", out=ang("A", e, "B"))
    q = t.step("ax.cancel", [q], f"take two right angles from both: the angles {e}AO, {e}BO together equal two right angles")
    q = t.step("ax.subst", [q, k8], f"put the angle {e}AO for its equal {e}BO", out=ang(e, "B", "O"))
    rA = t.step("ax.halves", [q], f"halves of equals are equal: the angle {e}AO is a right angle")
    rB2 = t.step("ax.trans", [k8, rA], f"and the angle {e}BO equals it: a right angle")
    eX = radius_to(t, kE, E, A, X, ons, f"X is on the circle about {e}: {e}X equals {e}A")
    t.step("g.state", [eX, rA, rB2], f"the centre {e} of the circle through A, B, X is on the straight line at right angles to OA at A "
           f"and on the one at right angles to OB at B: it is where those two meet, the same point for every diameter, and X is on "
           f"the circle about it through A and B")
    t.goal = [eq([seg(e, "X")], [seg(e, "A")]), eq([ang("O", "A", e)], ["R"]), eq([ang("O", "B", e)], ["R"])]
    return g, t


# ---------------------------------------------------------------- (4)-(6): every point of the circle is a meeting point

def _converse_figure(p):
    """Z on the circle about T through A: the meeting point for the diameter whose end P is at `p` degrees."""
    m = {"O": _O0, "A": _at(_AB[0]), "B": _at(_AB[1]), "T": _T0(), "Z": _meeting(p)}
    k, kT = {"circle": ["O", "A"]}, {"circle": ["T", "A"]}
    g = {n: pt(n, *xy) for n, xy in m.items()}
    g["B"] = dict(g["B"], on=[k])
    g["Z"] = dict(g["Z"], on=[kT])
    g.update(segs("OA", "OB", "AT", "BT"))
    g.update(k=k, kT=kT, h1=eq([ang("O", "A", "T")], ["R"]), h2=eq([ang("O", "B", "T")], ["R"]))
    return g


def _converse(p):
    """Z on the circle about T through A is where PA and QB meet for a diameter PQ: ZA and ZB meet the circle about O
    again at P and Q; the angles AOB, ATB at the centres make two right angles (the four-sided figure OATB has right
    angles at A and B), so the angles APB, AZB make a right angle (or AZB is a right angle and APB, Z on the lesser
    arc), the angle PBZ of the triangle PBZ is right, and so is PBQ: PQ passes through O."""
    g = _converse_figure(p)
    t, (O, A, B, T, Z) = setup(g, *"OABTZ")
    k, kT = t.g("k"), t.g("kT")
    sa = t.step("rec.side", [A, T, Z, O], "", decision=(["same", "opposite"],
                "whether Z is on the same side as O of AT, the straight line at right angles to OA at A, or on the other side")).value
    t.steps[-1]["reason"] = {"same": "Z is on the same side of AT as O", "opposite": "Z is on the other side of AT from O"}[sa]
    sb = t.step("rec.side", [B, T, Z, O], "", decision=(["same", "opposite"],
                "whether Z is on the same side as O of BT, the straight line at right angles to OB at B, or on the other side")).value
    t.steps[-1]["reason"] = {"same": "Z is on the same side of BT as O", "opposite": "Z is on the other side of BT from O"}[sb]
    # B is on the circle about T
    t.step("g.join", [O, T], "join OT")
    eOB = radius_to(t, k, O, A, B, None, "B is on the circle about O: OB equals OA")
    eT = right_triangles_hypotenuse_and_side(t, t.g("h1"), t.g("h2"), None, eOB,
            "the triangles OAT, OBT are right-angled at A and B, with the hypotenuse OT common and OA equal to OB: AT equals BT")
    onB = t.step("def.circle", [kT, T, A, B, eT], "TB equals TA, the radius: B is on the circle about T")
    m = t.coords
    # ZA meets the circle about O again at P, ZB at Q
    if sa == "opposite":
        t.step("g.join", [A, Z], "join AZ")
        ra = t.produce(Z, A, "produce ZA beyond A")
        Pp = t.step("g.mark", [ra, k, Z, A, O, A], "mark P where it meets the circle about O",
                    result=pt("P", *ray_circle(m, "A", "Z", "O", "A")))
    else:
        ra = t.produce(A, Z, "produce AZ beyond Z")
        Pp = t.step("g.mark", [ra, k, A, Z, O, A], "mark P where it meets the circle about O",
                    result=pt("P", *ray_circle(m, "A", "Z", "O", "A")))
    if sb == "opposite":
        t.step("g.join", [B, Z], "join BZ")
        rb = t.produce(Z, B, "produce ZB beyond B")
        Q = t.step("g.mark", [rb, k, Z, B, O, A], "mark Q where it meets the circle about O",
                   result=pt("Q", *ray_circle(m, "B", "Z", "O", "A")))
    elif sa == "opposite":
        sBZ = t.step("g.join", [B, Z], "join BZ")
        Q = t.step("g.mark", [sBZ, k, B, Z, O, A], "mark Q where it cuts the circle about O",
                   result=pt("Q", *ray_circle(m, "B", "Z", "O", "A")))
    else:
        rb = t.produce(B, Z, "produce BZ beyond Z")
        Q = t.step("g.mark", [rb, k, B, Z, O, A], "mark Q where it meets the circle about O",
                   result=pt("Q", *ray_circle(m, "B", "Z", "O", "A")))
    t.step("g.join", [Pp, B], "join PB")
    # the angles AOB, ATB together make two right angles
    q = quadrilateral_angles_equal_four_right_angles(t, O, A, T, B, "the four angles of the four-sided figure OATB together equal four right angles")
    q = t.step("ax.subst", [q, t.g("h1")], "the angle OAT is a right angle", out=ang("O", "A", "T"))
    q = t.step("ax.subst", [q, t.g("h2")], "and so is the angle OBT", out=ang("O", "B", "T"))
    q = t.step("ax.cancel", [q], "take two right angles from both: the angles AOB, ATB together equal two right angles")
    cO = angle_at_centre_double_angle_at_circumference(t, k, O, A, Pp, A, B,
            reason="the angle AOB at the centre is double the angle APB at the circumference on the same base AB")
    tri_ = t.step("I.32.sum", [Pp, B, Z], "the three angles of the triangle PBZ together equal two right angles")
    a1 = t.step("fig.same_angle", [Z, Pp, B, A], "A is on PZ, so the angle BPZ is the angle BPA")
    tri_ = t.step("ax.subst", [tri_, a1], "put the angle APB for the angle BPZ", out=ang("B", "P", "Z"))
    if sa == "opposite":
        # Z on the greater arc of the circle about T, and A on ZP
        cT = angle_at_centre_double_angle_at_circumference(t, kT, T, A, Z, A, B, {"B": onB},
                reason="the angle ATB at the centre is double the angle AZB at the circumference on the same base AB")
        q = t.step("ax.subst", [q, cO], "put twice the angle APB for the angle AOB", out=ang("A", "O", "B"))
        q = t.step("ax.subst", [q, cT], "and twice the angle AZB for the angle ATB", out=ang("A", "T", "B"))
        q = t.step("ax.halves", [q], "halves of equals are equal: the angles APB, AZB together equal a right angle")
        a2 = t.step("fig.same_angle", [Pp, Z, B, A], "A is on ZP, so the angle BZP is the angle BZA")
        tri_ = t.step("ax.subst", [tri_, a2], "put the angle AZB for the angle BZP", out=ang("B", "Z", "P"))
        tri_ = t.step("ax.subst", [tri_, q], "the angles APB, AZB together are a right angle", out=ang("A", "P", "B"))
        rZ = t.step("ax.cancel", [tri_], "take one right angle from both: the angle PBZ is a right angle")
    else:
        # Z on the lesser arc of the circle about T, and between P and A
        q4 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, kT, T, A, Z, A, B, {"B": onB},
                reason="Z is on the lesser arc AB: the angle ATB at the centre and twice the angle AZB together equal four right angles")
        c = t.step("ax.common", [A, O, B], "the angle AOB equals itself")
        q4 = t.step("ax.add", [q4, c], "add the angle AOB to both",
                    result=eq([ang("A", "Z", "B"), ang("A", "Z", "B"), ang("A", "T", "B"), ang("A", "O", "B")], ["R"] * 4 + [ang("A", "O", "B")]))
        q4 = t.step("ax.subst", [q4, q], "the angles ATB, AOB together are two right angles", out=ang("A", "T", "B"))
        q4 = t.step("ax.cancel", [q4], "take two right angles from both: twice the angle AZB equals two right angles and the angle AOB")
        q4 = t.step("ax.subst", [q4, cO], "put twice the angle APB for the angle AOB", out=ang("A", "O", "B"))
        q4 = t.step("ax.halves", [q4], "halves of equals are equal: the angle AZB equals a right angle and the angle APB together")
        x = t.step("I.13", [B, Z, A, Pp], "BZ stands on the straight line AP: the angles BZA, BZP together equal two right angles")
        x = t.step("ax.trans", [tri_, x], "so the angles APB, BZP, PBZ together equal the angles AZB, BZP together")
        x = t.step("ax.cancel", [x], "take the angle BZP from both: the angles APB, PBZ together equal the angle AZB")
        x = t.step("ax.trans", [x, q4], "which equals a right angle and the angle APB together")
        rZ = t.step("ax.cancel", [x], "take the angle APB from both: the angle PBZ is a right angle")
    if sb == "opposite":
        x = t.step("I.13", [Pp, B, Z, Q], "PB stands on the straight line ZQ: the angles PBZ, PBQ together equal two right angles")
        x = t.step("ax.subst", [x, rZ], "the angle PBZ is a right angle", out=ang("P", "B", "Z"))
        rQ = t.step("ax.cancel", [x], "take one right angle from both: the angle PBQ is a right angle")
    else:
        x = t.step("fig.same_angle", [Z, B, Pp, Q], "Q is on BZ, so the angle PBQ is the angle PBZ")
        rQ = t.step("ax.trans", [x, rZ], "so the angle PBQ is a right angle")
    right_angle_at_circumference_stands_on_diameter(t, k, O, A, B, Pp, Q, rQ,
            reason="the angle PBQ at the circumference is a right angle: PQ passes through the centre O, so it is a diameter, "
                   "and Z is where PA and QB meet")
    t.goal = [P.line_fact("P", "O", "Q")]
    return g, t


# ---------------------------------------------------------------- (7): the two points left out

def _excluded():
    """D, where AT produced beyond T meets the circle about T, is no meeting point: AD is at right angles to OA at
    A, so every point of it other than A is without the circle about O, and no PA passes through D."""
    T0, A0 = _T0(), _at(_AB[0])
    m = {"O": _O0, "A": A0, "B": _at(_AB[1]), "T": T0, "D": (2 * T0[0] - A0[0], 2 * T0[1] - A0[1])}
    k, kT = {"circle": ["O", "A"]}, {"circle": ["T", "A"]}
    g = {n: pt(n, *xy) for n, xy in m.items()}
    g["B"] = dict(g["B"], on=[k])
    g["D"] = dict(g["D"], on=[kT])
    g.update(segs("OA", "OB", "AD", "BT"))
    g.update(k=k, kT=kT, l1=P.line_fact("A", "T", "D"), h1=eq([ang("O", "A", "T")], ["R"]), h2=eq([ang("O", "B", "T")], ["R"]))
    t, (O, A, D) = setup(g, *"OAD")
    line_at_right_angles_to_radius_at_its_end_touches(
        t, t.g("k"), O, A, A, D, t.g("sAD"), t.g("h1"), "T", 0.3,
        reason="AD is at right angles to the radius OA at its end A: every point of it other than A is without the circle about "
               "O, so it touches the circle at A. Were D where PA and QB meet for a diameter PQ, PA would pass through D and be "
               "the straight line AD (two straight lines do not enclose a space), and P, a point of the circle other than A, "
               "would be a point of AD without the circle: D is no meeting point")
    t.goal = [["touch", "OA", "AD"]]
    return g, t


# ---------------------------------------------------------------- (8): A and B the ends of a diameter

def _diameter():
    m = {"O": _O0, "A": _at(200), "B": _at(20), "P": _at(290), "Q": _at(110)}
    k = {"circle": ["O", "A"]}
    g = {n: pt(n, *xy) for n, xy in m.items()}
    for n in "BPQ":
        g[n] = dict(g[n], on=[k])
    g.update(segs("PQ", "AB", "AP", "BQ"))
    g.update(k=k, l1=P.line_fact("P", "O", "Q"), l2=P.line_fact("A", "O", "B"))
    t, (O, A, B, Pp, Q) = setup(g, *"OABPQ")
    k = t.g("k")
    t.step("g.join", [A, Q], "join AQ")
    r1 = angle_in_semicircle_right(t, k, O, Pp, Q, A, "A is on the circle, and PQ is a diameter: the angle PAQ, in a semicircle, "
                                   "is a right angle", through=A)
    r2 = angle_in_semicircle_right(t, k, O, A, B, Q, "Q is on the circle, and AB is a diameter: the angle AQB, in a semicircle, "
                                   "is a right angle")
    s = t.step("ax.add", [r1, r2], "the angles PAQ, AQB together equal two right angles", side=["R", "R"])
    p = t.step("I.28", [s, A, Pp, Q, B, A, Q], "AQ falls on PA and QB making the interior angles PAQ, AQB on one side together "
               "equal to two right angles: PA is parallel to QB, so they never meet, and there is no meeting point (where P is "
               "B, PA and QB are both the straight line AB)")
    t.goal = [p.value]
    return g, t


def solve():
    g, t1 = _forward(350)
    g["goal"] = t1.goal
    traces = [("centre_on_the_perpendiculars", t1), ("centre_on_the_perpendiculars", _forward(80)[1]),
              ("centre_on_the_perpendiculars", _forward(170)[1])]
    traces += [("right_angle_on_a_diameter", _converse(p)[1]) for p in (10, 100, 165)]
    traces += [("touching_line_meets_once", _excluded()[1]), ("parallel_when_a_diameter", _diameter()[1])]
    return g, traces
