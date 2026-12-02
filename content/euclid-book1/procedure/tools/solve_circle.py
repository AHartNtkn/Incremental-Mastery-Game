"""Group "circle": full traces for witnesses of the circle definitions of
Books III and IV (productions.py, the circle block) and of I.7, I.24,
I.32.ext, c.I22, c.I23 and ax.subtract_unequal (note 134 C2-C3). solve.py
runs this file in its own namespace, so solver, P, Trace, pt, setup, segs,
place, pick and the term helpers are its own."""


def _circ_circle_obj(c, p):
    return {"circle": [c, p]}


def _circ_on(name, at, *circles):
    """A given point lying on the given circles (a datum of the statement)."""
    return dict(pt(name, *at), on=[_circ_circle_obj(*c) for c in circles])


def _circ_polar(c, r, deg):
    a = math.radians(deg)
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))


# ---------------------------------------------------------------- isosceles_in_a_row_thrice (I.32.ext)

@solver("isosceles_in_a_row_thrice")
def isosceles_in_a_row(params):
    L, a_deg, be, turn = params["AB"], params["angle_A_deg"], params["BE"], params["turn_deg"]
    a = math.radians(a_deg)
    C0 = (L / 2, L / 2 * math.tan(a))
    # D on AC produced with BD equal to BC: C reflected in the foot of the
    # perpendicular from B on the straight line AC
    u = (math.cos(a), math.sin(a))
    k = 2 * (L * u[0]) - math.hypot(*C0)        # AD = 2 * (projection of AB on AC) - AC
    D0 = (k * u[0], k * u[1])
    g = place([("A", (0, 0)), ("B", (L, 0)), ("E", (L + be, 0)), ("C", C0), ("D", D0)], turn)
    g.update(segs("AE", "AD", "BC", "BD"))
    g.update(h1=eq([seg("C", "A")], [seg("C", "B")]), h2=eq([seg("B", "C")], [seg("B", "D")]))
    t, (A, B, C, D, Ee) = setup(g, "A", "B", "C", "D", "E")
    s1 = t.step("I.5", [t.g("h1")], "CA equals CB, so the base angles CAB and CBA of the triangle ABC are equal")
    s2 = t.step("I.32.ext", [B, A, C, D], "AC of the triangle BAC is produced to D: the exterior angle BCD equals the interior opposite angles ABC and BAC together")
    s3 = t.step("ax.subst", [s2, s1], "the angle ABC equals the angle BAC: so the angle BCD is twice the angle BAC",
                out=ang("A", "B", "C"))
    s4 = t.step("I.5", [t.g("h2")], "BC equals BD, so the base angles BCD and BDC of the triangle BCD are equal")
    s5 = t.step("ax.trans", [s4, s3], "so the angle BDC is twice the angle BAC")
    s6 = t.step("I.32.ext", [D, A, B, Ee], "AB of the triangle DAB is produced to E: the exterior angle DBE equals the interior opposite angles ADB and DAB together")
    s7 = t.step("fig.same_angle", [A, D, B, C], "C is on DA, so the angle ADB is the angle CDB")
    s8 = t.step("fig.same_angle", [D, A, B, C], "C is on AD, so the angle DAB is the angle CAB")
    s9 = t.step("ax.subst", [s6, s7], "so the angle DBE equals the angles BDC and DAB together", out=ang("A", "D", "B"))
    s10 = t.step("ax.subst", [s9, s8], "and the angle DAB is the angle BAC", out=ang("D", "A", "B"))
    t.step("ax.subst", [s10, s5], "the angle BDC is twice the angle BAC: so the angle DBE is three times the angle BAC, the angle A",
           out=ang("B", "D", "C"))
    return g, [("exterior_angles", t)]


# ---------------------------------------------------------------- circles_meet_once_on_a_side (I.7)

@solver("circles_meet_once_on_a_side")
def circles_meet_once(params):
    r1, d, h, turn, dd = params["AC"], params["AB"], params["C_angle_deg"], params["turn_deg"], params["D_angle_deg"]
    A0, B0 = (0, 0), (d, 0)
    C0 = _circ_polar(A0, r1, h)
    D0 = _circ_polar(A0, r1, dd)
    g = place([("A", A0), ("B", B0), ("C", C0), ("D", D0)], turn)
    g["D"] = dict(g["D"], on=[_circ_circle_obj("A", "C")])
    g.update(segs("AB"))
    g.update(k1=_circ_circle_obj("A", "C"), k2=_circ_circle_obj("B", "C"))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    for x, y in ((A, C), (A, D), (B, C), (B, D)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    s1 = t.step("def.circle", [t.g("k1"), A, C, D], "D is on the circle with centre A through C, so AD equals AC")
    sup = ["on", "D", "BC"]
    fig = {"A": pt("A", 0, 0), "B": pt("B", 0.6, 0), "C": pt("C", 0.2, 0.4), "D": pt("D", 0.4, 0.35),
           "k2": _circ_circle_obj("B", "C")}

    def argue(sub, s_, args):
        A_, B_, C_, D_ = (sub.g(x) for x in "ABCD")
        s2 = sub.step("def.circle", [sub.g("k2"), B_, C_, D_, s_], "if D were on the circle with centre B through C, BD would equal BC")
        sub.step("I.7", [args[0], s2, A_, B_, C_, D_],
                 "then on AB the straight lines AC, BC from its ends, meeting at C, would equal AD, BD meeting at D on the same side of it, which I.7 shows impossible")
    t.suppose(sup, fig, [s1], "suppose D, a point of the first circle on the same side of AB as C, were also on the second circle", argue)
    return g, [("I.7", t)]


# ---------------------------------------------------------------- chord_equal_to_line (def.IV.7)

@solver("chord_equal_to_line")
def chord_equal_to_line(params):
    r, xy_len, xy_deg, turn = params["OA"], params["XY"], params["XY_angle_deg"], params["turn_deg"]
    g = place([("O", (0, 0)), ("A", (-r, 0)), ("B", (r, 0)),
               ("X", (-0.9 * r, -1.35 * r)), ("Y", _circ_polar((-0.9 * r, -1.35 * r), xy_len, xy_deg))], turn)
    g["B"] = dict(g["B"], on=[_circ_circle_obj("O", "A")])
    g.update(segs("AB", "XY"))
    g.update(k=_circ_circle_obj("O", "A"), h1=gt([seg("A", "B")], [seg("X", "Y")]), l1=P.norm(["line", "AOB"]))
    t, (O, A, B, X, Y) = setup(g, "O", "A", "B", "X", "Y")
    E = t.tool("c.I3.on", [A, B, X, Y, t.g("h1")], "E", "the diameter BA is greater than XY: from B along BA cut off BE equal to XY")
    k2 = t.step("g.circle", [B, E], "with centre B and distance BE describe a circle")
    m = t.coords
    # the circles meet on either side of the diameter: the same argument
    rr, rb = P.dist(m["O"], m["A"]), P.dist(m["B"], m["E"])
    dob = P.dist(m["O"], m["B"])
    x = (dob ** 2 + rb ** 2 - rr ** 2) / (2 * dob)
    hh = math.sqrt(rb ** 2 - x ** 2)
    e = ((m["O"][0] - m["B"][0]) / dob, (m["O"][1] - m["B"][1]) / dob)
    at = (m["B"][0] + x * e[0] - hh * e[1], m["B"][1] + x * e[1] + hh * e[0])
    F = t.step("g.mark", [k2, t.g("k"), B, E, O, A], "mark F where the two circles meet", result=pt("F", *at),
               free="either meeting of the circles: the same argument")
    t.step("g.join", [B, F], "join BF")
    s1 = t.step("def.circle", [k2, B, E, F], "F is on the circle with centre B through E, so BF equals BE")
    s2 = t.step("ax.trans", [s1, pick(E, eq([seg("B", "E")], [seg("X", "Y")]))], "BE equals XY, so BF equals XY")
    s3 = t.step("def.IV.7", [t.g("k"), B, F], "the ends B and F of BF are on the circumference of the given circle, so BF is fitted into it")
    t.step("g.state", [s3, s2], "so BF is placed in the circle, and it equals the given straight line XY")
    return g, [("IV.1", t)]


# ---------------------------------------------------------------- segment_containing_angle (def.III.6, def.III.8, c.I23)

@solver("segment_containing_angle")
def segment_containing_angle(params):
    r, G, turn = params["OA"], params["angle_deg"], params["turn_deg"]
    # the given angle XYZ, beside the circle
    Y0 = (1.6 * r, -0.9 * r)
    g = place([("O", (0, 0)), ("A", (r, 0)), ("Y", Y0), ("Z", (Y0[0] + 0.9 * r, Y0[1])),
               ("X", _circ_polar(Y0, 0.9 * r, G))], turn)
    g.update(segs("XY", "YZ"))
    g.update(k=_circ_circle_obj("O", "A"))
    t, (O, A, X, Y, Z) = setup(g, "O", "A", "X", "Y", "Z")
    m = t.coords
    # C anywhere on the circle such that the arm at the given angle enters the
    # circle: the angle AOC is taken as the supplement of the given angle
    # (between a sixth and five sixths of two right angles), on the side the
    # figure turns
    th = min(150.0, max(30.0, 180.0 - G))
    o, a = m["O"], m["A"]
    base = math.degrees(math.atan2(a[1] - o[1], a[0] - o[0]))
    C = t.step("g.point", [t.g("k"), O, A], "take any point C on the circle", result=pt("C", *_circ_polar(o, r, base + th)),
               free="any point of the circumference: the same construction")
    t.step("g.join", [C, A], "join CA")
    # the arm on the side of CA where the centre is, which meets the circle again
    for order in ((X, Y, Z), (Z, Y, X)):
        at0 = P.WANT["c.I23"]([C.value, A.value] + [v.value for v in order], "F")[0]
        if P.same_side(at0, m["O"], m["C"], m["A"]):
            break
    c = m["C"]
    u = (at0[0] - c[0], at0[1] - c[1])
    nu = math.hypot(*u)
    # where the arm meets the circle again: the chord from C
    w = (u[0] / nu, u[1] / nu)
    chord = 2 * ((o[0] - c[0]) * w[0] + (o[1] - c[1]) * w[1])
    F = t.tool("c.I23", [C, A] + list(order), "F",
               "at the point C of CA construct the angle ACF equal to the given angle XYZ, on the side of CA towards the centre",
               at=(c[0] + 1.35 * chord * w[0], c[1] + 1.35 * chord * w[1]),
               free="any point of the arm: the same construction")
    sCF = t.step("g.join", [C, F], "draw CF")
    B = t.step("g.mark", [sCF, t.g("k"), C, F, O, A], "mark B where CF meets the circle again",
               result=pt("B", c[0] + chord * w[0], c[1] + chord * w[1]))
    t.step("g.join", [A, B], "join AB")
    fF = pick(F, P.one_fact(F.value))
    s1 = t.step("fig.same_angle", [F, C, A, B], "B is on CF, so the angle ACB is the angle ACF")
    s2 = t.step("ax.trans", [s1, fF], "so the angle ACB equals the given angle XYZ")
    s3 = t.step("def.III.6", [t.g("k"), A, C, B], "the straight line AB and the circumference through C contain a segment of the circle")
    s4 = t.step("def.III.8", [s3, A, C, B, C], "C is on the circumference of the segment and is joined to A and B, the ends of its base: the angle ACB is an angle in the segment")
    t.step("g.state", [s4, s2], "so AB cuts off from the circle the segment ACB, which contains an angle equal to the given angle")
    return g, [("angle_at_the_circumference", t)]


# ---------------------------------------------------------------- lines_from_a_point_on_a_diameter (I.24)

@solver("lines_from_a_point_on_a_diameter")
def lines_from_a_point_on_a_diameter(params):
    r, co, dr, ds, turn = params["CA"], params["CO"], params["R_deg"], params["S_deg"], params["turn_deg"]
    # R and S on the circle on one side of the diameter; the angles ACR, ACS
    # are 180 - R_deg and 180 - S_deg, so ACR is the greater when R_deg < S_deg
    g = place([("C", (0, 0)), ("A", (-r, 0)), ("B", (r, 0)), ("O", (co, 0)),
               ("R", _circ_polar((0, 0), r, dr)), ("S", _circ_polar((0, 0), r, ds))], turn)
    for x in "BRS":
        g[x] = dict(g[x], on=[_circ_circle_obj("C", "A")])
    g.update(segs("AB", "CR", "CS"))
    g.update(k=_circ_circle_obj("C", "A"), h1=gt([ang("A", "C", "R")], [ang("A", "C", "S")]),
             l1=P.norm(["line", "ACB"]), l2=P.norm(["line", "COB"]))
    t, (C, A, B, O, R, S) = setup(g, "C", "A", "B", "O", "R", "S")
    for x, y in ((O, R), (O, S)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    s1 = t.step("fig.ang_sum", [B, C, S, R],
                "the angle ACR is greater than ACS, so CS falls within the angle ACR and CR within the angle BCS: the angle BCS is the angles BCR, RCS together")
    s2 = t.step("ax.whole_part_sum", [s1], "the whole is greater than its part: the angle BCS is greater than the angle BCR")
    s3 = t.step("fig.same_angle", [B, C, S, O], "O is on CB, so the angle BCS is the angle OCS")
    s4 = t.step("fig.same_angle", [B, C, R, O], "O is on CB, so the angle BCR is the angle OCR")
    s5 = t.step("ax.subst", [pick(s2, gt([ang("B", "C", "S")], [ang("B", "C", "R")])), s3], "so the angle OCS is greater than the angle BCR", out=ang("B", "C", "S"))
    s6 = t.step("ax.subst", [s5, s4], "and the angle BCR is the angle OCR: the angle OCS is greater than the angle OCR",
                out=ang("B", "C", "R"))
    s7 = t.step("def.circle", [t.g("k"), C, A, R], "R is on the circle with centre C, so CR equals CA")
    s8 = t.step("def.circle", [t.g("k"), C, A, S], "S is on the circle with centre C, so CS equals CA")
    s9 = t.step("ax.trans", [s7, s8], "so CR equals CS")
    s10 = t.step("ax.common", [C, O], "CO is common to the triangles OCR and OCS")
    t.step("I.24", [s10, s9, s6], "the two sides OC, CS equal the two sides OC, CR each to each, and the angle OCS is greater than the angle OCR: so the base OS is greater than the base OR")
    return g, [("I.24", t)]


# ---------------------------------------------------------------- triangle_of_three_given_sides (c.I22)

@solver("triangle_of_three_given_sides")
def triangle_of_three_given_sides(params):
    a, c, e, turn = params["AB"], params["CD"], params["EF"], params["turn_deg"]
    g = place([("A", (0, 0)), ("B", (a, 0)),
               ("C", (-0.05, -0.25)), ("D", (-0.05 + c, -0.25)),
               ("E", (-0.05, -0.38)), ("F", (-0.05 + e, -0.38))], turn)
    g.update(segs("AB", "CD", "EF"))
    s = seg
    g.update(h1=gt([s("A", "B"), s("C", "D")], [s("E", "F")]), h2=gt([s("A", "B"), s("E", "F")], [s("C", "D")]),
             h3=gt([s("C", "D"), s("E", "F")], [s("A", "B")]))
    t, (A, B, C, D, Ee, Fp) = setup(g, "A", "B", "C", "D", "E", "F")
    K = t.tool("c.I22", [A, B, C, D, Ee, Fp, t.g("h1"), t.g("h2"), t.g("h3")], "K",
               "any two of the three given straight lines are together greater than the third: on AB construct the triangle ABK with AK equal to CD and BK equal to EF")
    t.step("g.join", [A, K], "join AK")
    t.step("g.join", [B, K], "join BK")
    t.step("g.state", [K], "so ABK is the triangle whose sides AB, AK, BK equal the three given straight lines AB, CD, EF")
    return g, [("I.22", t)]


# ---------------------------------------------------------------- circle_about_a_triangle (def.IV.6)

def _circ_equal_from_bisector(t, R, F, M, a, b, K):
    """M bisects ab, MK is at right angles to ab at M, F is on MK: Fa equals Fb
    (I.4). Returns the step."""
    rA = _right_transfer(t, R, M, a, K, a, F, pick(R[K], eq([ang(a, M, K)], ["R"])))
    s1 = t.step("I.13", [R[F], R[M], R[a], R[b]], f"F{M} stands on {a}{b}: the angles F{M}{a} and F{M}{b} together equal two right angles")
    s2 = t.step("ax.subst", [s1, rA], f"the angle F{M}{a} is a right angle", out=ang(a, M, F))
    rB = t.step("ax.cancel", [s2], f"take one right angle from both: the angle F{M}{b} is a right angle")
    s4 = t.step("ax.trans", [rA, rB], f"both are right angles, so the angles F{M}{a} and F{M}{b} are equal")
    s5 = t.step("ax.common", [R[F], R[M]], f"F{M} is common to the triangles F{M}{a} and F{M}{b}")
    k = t.step("I.4", [pick(R[M], eq([seg(a, M)], [seg(M, b)])), s5, s4],
               f"{a}{M}, {M}F equal {b}{M}, {M}F and contain equal angles: so F{a} equals F{b}")
    return pick(k, eq([seg("F", a)], [seg("F", b)]))


@solver("circle_about_a_triangle")
def circle_about_a_triangle(params):
    g = place([("A", (params["Ax"], params["Ay"])), ("B", (0, 0)), ("C", (params["BC"], 0))], params["turn_deg"])
    g.update(segs("AB", "BC", "CA"))
    t, (A, B, C) = setup(g, "A", "B", "C")
    m = t.coords
    D = t.tool("c.I10", [A, B], "D", "bisect AB at D")
    Ee = t.tool("c.I10", [A, C], "E", "bisect AC at E")
    k0 = P.WANT["c.I11"]([D.value, A.value, B.value], "K")[0]
    l0 = P.WANT["c.I11"]([Ee.value, A.value, C.value], "L")[0]
    hit = _line_meet(m["D"], k0, m["E"], l0)[0]
    K = free_point(t, "c.I11", [D, A, B], "K", "at D draw DK at right angles to AB", avoid=[hit], avoid_lines=[(m["E"], l0)])
    L = free_point(t, "c.I11", [Ee, A, C], "L", "at E draw EL at right angles to AC", avoid=[hit], avoid_lines=[(m["D"], k0)])
    F = line_meet(t, D, K, Ee, L, "F")
    for x in (A, B, C):
        t.step("g.join", [F, x], f"join F{x.value['pt']}")
    R_ = {"A": A, "B": B, "C": C, "D": D, "E": Ee, "K": K, "L": L, "F": F}
    eB = _circ_equal_from_bisector(t, R_, "F", "D", "A", "B", "K")
    eC = _circ_equal_from_bisector(t, R_, "F", "E", "A", "C", "L")
    k = t.step("g.circle", [F, A], "with centre F and distance FA describe a circle")
    oB = t.step("def.circle", [k, F, A, B, eB], "FB equals FA, the radius: so B is on the circle")
    oC = t.step("def.circle", [k, F, A, C, eC], "FC equals FA, the radius: so C is on the circle")
    t.step("def.IV.6", [k, A, B, C, oB, oC], "the circumference passes through each angle A, B, C of the triangle: the circle is described about it")
    return g, [("perpendicular_bisectors", t)]


# ---------------------------------------------------------------- difference_of_two_sides (ax.subtract_unequal)

@solver("difference_of_two_sides")
def difference_of_two_sides(params):
    g = place([("A", (0, 0)), ("C", (params["AC"], 0)), ("B", _circ_polar((0, 0), params["AB"], params["A_deg"]))],
              params["turn_deg"])
    g.update(segs("AB", "BC", "CA"))
    g.update(h1=gt([seg("A", "C")], [seg("A", "B")]))
    t, (A, B, C) = setup(g, "A", "B", "C")
    D = t.tool("c.I3.on", [C, A, A, B, t.g("h1")], "D", "AC is the greater: from AC cut off AD equal to AB; DC is the difference of AC and AB")
    s1 = t.step("I.20", [A, B, C], "the two sides AB, BC of the triangle ABC are together greater than the third AC")
    s2 = t.step("fig.seg_sum", [A, D, C], "D is on AC: AC is AD and DC together")
    s3 = t.step("ax.subst", [s1, s2], "so AB, BC together are greater than AD, DC together", out=seg("A", "C"))
    t.step("ax.subtract_unequal", [s3, pick(D, eq([seg("A", "D")], [seg("A", "B")]))],
           "take the equals AB and AD from the unequals: the remainder BC is greater than the remainder DC, the difference of AC and AB")
    return g, [("I.20", t)]


# ---------------------------------------------------------------- three_equal_circles_touching (def.III.3)

def _circ_halves_of_equals(t, V, a, Ma, b, Mb, e_ab):
    """Va equals Vb, Ma and Mb bisect them: VMa equals VMb (halves of equals)."""
    nV, na, nMa, nb, nMb = (x.value["pt"] for x in (V, a, Ma, b, Mb))
    s1 = t.step("fig.seg_sum", [V, Ma, a], f"{nMa} is on {nV}{na}: {nV}{na} is {nV}{nMa} and {nMa}{na} together")
    s2 = t.step("ax.subst", [s1, pick(Ma, eq([seg(nV, nMa)], [seg(nMa, na)]))],
                f"{nMa}{na} equals {nV}{nMa}: so {nV}{na} is twice {nV}{nMa}", out=seg(nMa, na))
    s3 = t.step("fig.seg_sum", [V, Mb, b], f"{nMb} is on {nV}{nb}: {nV}{nb} is {nV}{nMb} and {nMb}{nb} together")
    s4 = t.step("ax.subst", [s3, pick(Mb, eq([seg(nV, nMb)], [seg(nMb, nb)]))],
                f"{nMb}{nb} equals {nV}{nMb}: so {nV}{nb} is twice {nV}{nMb}", out=seg(nMb, nb))
    s5 = t.step("ax.trans", [s2, e_ab], f"{nV}{na} equals {nV}{nb}: so twice {nV}{nMa} equals {nV}{nb}")
    s6 = t.step("ax.subst", [s5, s4], f"and {nV}{nb} is twice {nV}{nMb}", out=seg(nV, nb))
    return t.step("ax.halves", [s6], f"halves of equals are equal: {nV}{nMa} equals {nV}{nMb}")


def _circ_touch_without(t, k1, c1, p1, k2, c2, p2, T, on_T, at, name, reach):
    """The circles k1 (centre c1, through p1) and k2 (centre c2, through p2)
    meet at T, and c1 T equals c1 p1 (reach: the step saying so, or None when
    T is p1): any point W of k2 other than T is without k1, so they touch."""
    n1, n2, nT = (x.value["pt"] for x in (c1, c2, T))
    W = t.step("g.point", [k2, c2, p2], f"take any point {name} of the circle with centre {n2} other than {nT}",
               result=pt(name, *at), free=f"any point of the circle but {nT}: the same argument (on the straight line {n1}{n2} produced, {n1}{name} is {n1}{n2} and {n2}{name} together, greater still)")
    t.step("g.join", [c1, W], f"join {n1}{name}")
    t.step("g.join", [c2, W], f"join {n2}{name}")
    s1 = t.step("I.20", [c1, W, c2], f"the two sides {n1}{name}, {name}{n2} of the triangle {n1}{name}{n2} are together greater than {n1}{n2}")
    s2 = t.step("fig.seg_sum", [c1, T, c2], f"{nT} is on {n1}{n2}: {n1}{n2} is {n1}{nT} and {nT}{n2} together")
    s3 = t.step("ax.subst", [s1, s2], f"so {n1}{name}, {name}{n2} together are greater than {n1}{nT}, {nT}{n2} together", out=seg(n1, n2))
    r2 = t.step("def.circle", [k2, c2, p2, W], f"{name} is on the circle with centre {n2}: {n2}{name} equals {n2}{p2.value['pt']}")
    if p2 is not T:
        r2 = t.step("ax.trans", [r2, on_T[1]], f"and {n2}{p2.value['pt']} equals {n2}{nT}: so {n2}{name} equals {n2}{nT}")
    s4 = t.step("ax.subtract_unequal", [s3, r2], f"take the equals {n2}{name}, {n2}{nT} from the unequals: {n1}{name} is greater than {n1}{nT}")
    if reach is not None:
        s4 = t.step("ax.trans_unequal", [s4, reach], f"and {n1}{nT} equals {n1}{p1.value['pt']}, the radius: so {n1}{name} is greater than {n1}{p1.value['pt']}")
    o = t.step("def.circle", [k1, c1, p1, W, s4], f"{n1}{name} is greater than the radius: {name} is without the circle with centre {n1}")
    ons = [x for x in on_T[:1] if x is not None] + [x for x in on_T[2:] if x is not None]
    return t.step("def.III.3", [k1, c1, p1, k2, c2, p2, T, W, o] + ons,
                  f"the circles meet at {nT} and any other point of the circle with centre {n2} is without the circle with centre {n1}: they meet and do not cut, so they touch at {nT}")


@solver("three_equal_circles_touching")
def three_equal_circles_touching(params):
    d, turn = params["XY"], params["turn_deg"]
    g = place([("X", (0, 0)), ("Y", (d, 0))], turn)
    g.update(segs("XY"))
    t, (X, Y) = setup(g, "X", "Y")
    Z = t.tool("c.I1", [X, Y], "Z", "on XY describe the equilateral triangle XYZ", free="either side of XY: the same construction")
    t.step("g.join", [X, Z], "join XZ")
    t.step("g.join", [Y, Z], "join YZ")
    M = t.tool("c.I10", [X, Y], "M", "bisect XY at M")
    N = t.tool("c.I10", [X, Z], "N", "bisect XZ at N")
    L = t.tool("c.I10", [Y, Z], "L", "bisect YZ at L")
    eXZ, eYZ = pick(Z, eq([seg("X", "Z")], [seg("X", "Y")])), pick(Z, eq([seg("Y", "Z")], [seg("X", "Y")]))
    hX = _circ_halves_of_equals(t, X, Z, N, Y, M, eXZ)                       # XN = XM
    hY = _circ_halves_of_equals(t, Y, Z, L, X, M, eYZ)                       # YL = YM
    eZ = t.step("ax.trans", [eXZ, eYZ], "XZ and YZ both equal XY: so ZX equals ZY")
    hZ = _circ_halves_of_equals(t, Z, Y, L, X, N, eZ)                         # ZL = ZN
    kX = t.step("g.circle", [X, M], "with centre X and distance XM, half the given diameter, describe a circle")
    kY = t.step("g.circle", [Y, M], "with centre Y and distance YM describe a circle")
    kZ = t.step("g.circle", [Z, N], "with centre Z and distance ZN describe a circle")
    oNX = t.step("def.circle", [kX, X, M, N, hX], "XN equals XM, the radius: N is on the circle with centre X")
    oLY = t.step("def.circle", [kY, Y, M, L, hY], "YL equals YM, the radius: L is on the circle with centre Y")
    oLZ = t.step("def.circle", [kZ, Z, N, L, hZ], "ZL equals ZN, the radius: L is on the circle with centre Z")
    m = t.coords
    r = P.dist(m["X"], m["M"])

    def away(c, frm, deg):
        u = P.sub(m[frm], m[c])
        a = math.atan2(u[1], u[0]) + math.radians(deg)
        return (m[c][0] + r * math.cos(a), m[c][1] + r * math.sin(a))
    s1 = _circ_touch_without(t, kX, X, M, kY, Y, M, M, (None, None), away("Y", "M", 70), "U", None)
    s2 = _circ_touch_without(t, kX, X, M, kZ, Z, N, N, (oNX, None), away("Z", "N", -70), "V", hX)
    s3 = _circ_touch_without(t, kY, Y, M, kZ, Z, N, L, (oLY, hZ, oLZ), away("Z", "L", 70), "W", hY)
    t.step("g.state", [s1, s2, s3], "so the three equal circles, each of diameter XY, touch one another two and two")
    return g, [("equilateral_triangle_of_centres", t)]


# ---------------------------------------------------------------- circle_in_a_triangle (def.IV.5, def.III.2)

def _circ_bisected_at(t, V, a, c, D, F, Ka, Gc, fact):
    """D bisects the angle aVc (fact: aVD equals DVc), F is on VD, Ka on Va and
    Gc on Vc: the angle FVKa equals the angle FVGc."""
    nV, na, nc, nD, nF, nK, nG = (x.value["pt"] for x in (V, a, c, D, F, Ka, Gc))
    a1 = t.step("fig.same_angle", [D, V, a, F], f"{nF} is on {nV}{nD}, so the angle {nD}{nV}{na} is the angle {nF}{nV}{na}")
    e = t.step("ax.subst", [fact, a1], f"so the angle {na}{nV}{nF} equals the angle {nD}{nV}{nc}", out=ang(na, nV, nD))
    a2 = t.step("fig.same_angle", [D, V, c, F], f"and the angle {nD}{nV}{nc} is the angle {nF}{nV}{nc}")
    e = t.step("ax.subst", [e, a2], f"so the angle {na}{nV}{nF} equals the angle {nc}{nV}{nF}", out=ang(nD, nV, nc))
    a3 = t.step("fig.same_angle", [c, V, F, Gc], f"{nG} is on {nV}{nc}, so the angle {nc}{nV}{nF} is the angle {nG}{nV}{nF}")
    e = t.step("ax.subst", [e, a3], f"so the angle {na}{nV}{nF} equals the angle {nF}{nV}{nG}", out=ang(nc, nV, nF))
    a4 = t.step("fig.same_angle", [a, V, F, Ka], f"{nK} is on {nV}{na}, so the angle {na}{nV}{nF} is the angle {nK}{nV}{nF}")
    return t.step("ax.subst", [e, a4], f"so the angle {nF}{nV}{nK} equals the angle {nF}{nV}{nG}", out=ang(na, nV, nF))


def _circ_side_touches(t, R, k, side, T, U, rT, Y0, frac, name, to_radius, on_T):
    """The perpendicular FT falls on the side at T (rT: the right angle F T Y0):
    any point X of the side other than T is without the circle (I.17, I.19),
    so the side touches it at T (III Def. 2)."""
    m = t.coords
    at = tuple(m[T][j] + frac * (m[U][j] - m[T][j]) for j in (0, 1))
    X = t.step("g.point", [side] + [R[e] for e in side.value["seg"]], f"take any point {name} of the side other than {T}", result=pt(name, *at),
               free=f"any point of the straight line other than {T}, on either side of {T} and produced: the same argument")
    R[name] = X
    t.step("g.join", [R["F"], X], f"join F{name}")
    rX = _right_transfer(t, R, T, Y0, "F", name, "F", rT)
    s1 = t.step("I.17", [R["F"], R[T], X], f"the angles F{T}{name} and F{name}{T} of the triangle F{T}{name} are together less than two right angles")
    s2 = t.step("ax.subst", [s1, rX], f"the angle F{T}{name} is a right angle", result=gt(["R", "R"], ["R", ang("F", name, T)]))
    s3 = t.step("ax.cancel", [s2], f"take one right angle from both: the angle F{name}{T} is less than a right angle")
    s4 = t.step("ax.subst", [s3, rX], f"so the angle F{T}{name}, a right angle, is greater than the angle F{name}{T}",
                result=gt([ang("F", T, name)], [ang("F", name, T)]))
    s5 = t.step("I.19", [s4], f"the greater angle has the greater side opposite it: F{name} is greater than F{T}")
    if to_radius is not None:
        s5 = t.step("ax.trans_unequal", [s5, to_radius], f"and F{T} equals FG, the radius: so F{name} is greater than FG")
    o = t.step("def.circle", [k, R["F"], R["G"], X, s5], f"F{name} is greater than the radius: {name} is without the circle")
    return t.step("def.III.2", [k, R["F"], R["G"], R[T], R[U], X, o] + ([on_T] if on_T is not None else []),
                  f"the side meets the circle at {T}, and any other point of it is without the circle: it meets the circle and does not cut it, so it touches the circle at {T}")


@solver("circle_in_a_triangle")
def circle_in_a_triangle(params):
    g = place([("A", (params["Ax"], params["Ay"])), ("B", (0, 0)), ("C", (params["BC"], 0))], params["turn_deg"])
    g.update(segs("AB", "BC", "CA"))
    t, (A, B, C) = setup(g, "A", "B", "C")
    m = t.coords
    d0 = P.WANT["c.I9"]([A.value, B.value, C.value], "D")[0]
    e0 = P.WANT["c.I9"]([A.value, C.value, B.value], "E")[0]
    hit = _line_meet(m["B"], d0, m["C"], e0)[0]
    D = free_point(t, "c.I9", [A, B, C], "D", "bisect the angle ABC by the straight line BD", avoid=[hit])
    Ee = free_point(t, "c.I9", [A, C, B], "E", "bisect the angle ACB by the straight line CE", avoid=[hit])
    F = line_meet(t, B, D, C, Ee, "F")
    G = t.tool("c.I12", [F, B, C], "G", "from F draw FG perpendicular to BC")
    H = t.tool("c.I12", [F, C, A], "H", "from F draw FH perpendicular to CA")
    K = t.tool("c.I12", [F, A, B], "K", "from F draw FK perpendicular to AB")
    for x in (G, H, K):
        t.step("g.join", [F, x], f"join F{x.value['pt']}")
    R_ = {"A": A, "B": B, "C": C, "D": D, "E": Ee, "F": F, "G": G, "H": H, "K": K}
    rG = pick(G, eq([ang("F", "G", "B")], ["R"]))
    rH = pick(H, eq([ang("F", "H", "C")], ["R"]))
    rK = pick(K, eq([ang("F", "K", "A")], ["R"]))
    # at B: the triangles FBK, FBG
    eB = _circ_bisected_at(t, B, A, C, D, F, K, G, pick(D, eq([ang("A", "B", "D")], [ang("D", "B", "C")])))
    rKB = _right_transfer(t, R_, "K", "A", "F", "B", "F", rK)
    r1 = t.step("ax.trans", [rG, rKB], "the angles FGB and FKB are right angles, so they are equal")
    c1 = t.step("ax.common", [F, B], "FB is common to the triangles FBK and FBG")
    k1 = t.step("I.26", [eB, r1, c1, F, B, K, F, B, G],
                "two angles of the triangle FBK equal two angles of FBG each to each, and the side FB opposite the right angles is common: FK equals FG")
    # at C: the triangles FCH, FCG
    eC = _circ_bisected_at(t, C, A, B, Ee, F, H, G, pick(Ee, eq([ang("A", "C", "E")], [ang("E", "C", "B")])))
    rGC = _right_transfer(t, R_, "G", "B", "F", "C", "F", rG)
    r2 = t.step("ax.trans", [rGC, rH], "the angles FGC and FHC are right angles, so they are equal")
    c2 = t.step("ax.common", [F, C], "FC is common to the triangles FCH and FCG")
    k2 = t.step("I.26", [eC, r2, c2, F, C, H, F, C, G],
                "two angles of the triangle FCH equal two angles of FCG each to each, and the side FC opposite the right angles is common: FH equals FG")
    eK, eH = pick(k1, eq([seg("F", "K")], [seg("F", "G")])), pick(k2, eq([seg("F", "H")], [seg("F", "G")]))
    k = t.step("g.circle", [F, G], "with centre F and distance FG describe a circle")
    R_["k"] = k
    oK = t.step("def.circle", [k, F, G, K, eK], "FK equals FG, the radius: K is on the circle")
    oH = t.step("def.circle", [k, F, G, H, eH], "FH equals FG, the radius: H is on the circle")
    tG = _circ_side_touches(t, R_, k, t.g("sBC"), "G", "B", rG, "B", 0.5, "X", None, None)
    tH = _circ_side_touches(t, R_, k, t.g("sCA"), "H", "C", rH, "C", 0.5, "Y", eH, oH)
    tK = _circ_side_touches(t, R_, k, t.g("sAB"), "K", "A", rK, "A", 0.5, "Z", eK, oK)
    t.step("def.IV.5", [A, B, C, K, G, H, tK, tG, tH],
           "the circumference touches each side AB, BC, CA of the triangle: the circle is inscribed in it")
    return g, [("bisectors_of_two_angles", t)]


# ---------------------------------------------------------------- equal_chords_equally_distant (def.III.1, def.III.4)

def _circ_half_chord(t, R, k, O, A, B, E, rE, nE):
    """OE perpendicular on the chord AB of the circle k (centre O, through A):
    AE equals EB (I.47 twice). Returns (that step, the I.47 step on OEA)."""
    rB = _right_transfer(t, R, nE, A, O, B, O, rE)
    q1 = t.step("I.47", [rE], f"the triangle {O}{nE}{A} is right-angled at {nE}: the square on {O}{A} equals the squares on {O}{nE} and {nE}{A}")
    q2 = t.step("I.47", [rB], f"the triangle {O}{nE}{B} is right-angled at {nE}: the square on {O}{B} equals the squares on {O}{nE} and {nE}{B}")
    r = t.step("def.circle", [k, R[O], R[A], R[B]], f"{B} is on the circle with centre {O}: {O}{B} equals {O}{A}")
    s = t.step("lem.sq_of_equal", [r], f"so the squares on {O}{B} and {O}{A} are equal")
    s = t.step("ax.trans", [q1, s], f"so the square on {O}{B} equals the squares on {O}{nE} and {nE}{A}")
    s = t.step("ax.trans", [s, q2], f"and the squares on {O}{nE}, {nE}{A} together equal the squares on {O}{nE}, {nE}{B} together")
    s = t.step("ax.cancel", [s], f"take the square on {O}{nE} from both: the squares on {nE}{A} and {nE}{B} are equal")
    return t.step("lem.equal_squares", [s], f"equal squares stand on equal straight lines: {A}{nE} equals {nE}{B}"), q1


@solver("equal_chords_equally_distant")
def equal_chords_equally_distant(params):
    r, gap, turn = params["OA"], params["gap"], params["turn_deg"]
    O0, P0 = (0, 0), (2 * r + gap, 0)
    a1, a2 = 200.0, 120.0
    th = 2 * math.degrees(math.asin(min(0.95, params["AB"] / (2 * r))))
    g = place([("O", O0), ("A", _circ_polar(O0, r, a1)), ("B", _circ_polar(O0, r, a1 + th)),
               ("P", P0), ("C", _circ_polar(P0, r, a2)), ("D", _circ_polar(P0, r, a2 + th))], turn)
    g["B"] = dict(g["B"], on=[_circ_circle_obj("O", "A")])
    g["D"] = dict(g["D"], on=[_circ_circle_obj("P", "C")])
    g.update(segs("AB", "CD"))
    g.update(k1=_circ_circle_obj("O", "A"), k2=_circ_circle_obj("P", "C"),
             h1=eq(["c:OA"], ["c:PC"]), h2=eq([seg("A", "B")], [seg("C", "D")]))
    t, (O, A, B, Pp, C, D) = setup(g, "O", "A", "B", "P", "C", "D")
    E = t.tool("c.I12", [O, A, B], "E", "from the centre O draw OE perpendicular to AB")
    F = t.tool("c.I12", [Pp, C, D], "F", "from the centre P draw PF perpendicular to CD")
    for x, y in ((O, E), (O, A), (O, B), (Pp, F), (Pp, C), (Pp, D)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    R_ = {"O": O, "A": A, "B": B, "P": Pp, "C": C, "D": D, "E": E, "F": F}
    rE, rF = pick(E, eq([ang("O", "E", "A")], ["R"])), pick(F, eq([ang("P", "F", "C")], ["R"]))
    hE, q1 = _circ_half_chord(t, R_, t.g("k1"), "O", "A", "B", E, rE, "E")
    hF, q2 = _circ_half_chord(t, R_, t.g("k2"), "P", "C", "D", F, rF, "F")
    # AE equals CF: halves of the equal chords
    s1 = t.step("fig.seg_sum", [A, E, B], "E is on AB: AB is AE and EB together")
    s1 = t.step("ax.subst", [s1, hE], "EB equals AE: so AB is twice AE", out=seg("B", "E"))
    s2 = t.step("fig.seg_sum", [C, F, D], "F is on CD: CD is CF and FD together")
    s2 = t.step("ax.subst", [s2, hF], "FD equals CF: so CD is twice CF", out=seg("D", "F"))
    s3 = t.step("ax.trans", [s1, t.g("h2")], "AB equals CD: so twice AE equals CD")
    s3 = t.step("ax.subst", [s3, s2], "and CD is twice CF", out=seg("C", "D"))
    eAC = t.step("ax.halves", [s3], "halves of equals are equal: AE equals CF")
    # the radii
    rr = t.step("def.III.1", [t.g("h1")], "the circles are equal, so their radii OA and PC are equal (III Def. 1)")
    sq1 = t.step("lem.sq_of_equal", [rr], "OA equals PC, so the squares on them are equal")
    s4 = t.step("ax.trans", [q1, sq1], "so the square on PC equals the squares on OE and EA")
    s4 = t.step("ax.trans", [s4, q2], "so the squares on OE, EA together equal the squares on PF, FC together")
    sq2 = t.step("lem.sq_of_equal", [eAC], "AE equals CF, so the squares on them are equal")
    s5 = t.step("ax.subtract", [s4, sq2], "take the equal squares on EA and FC away: the squares on OE and PF are equal")
    s6 = t.step("lem.equal_squares", [s5], "equal squares stand on equal straight lines: OE equals PF")
    t.step("def.III.4", [s6, rE, rF, O, E, A, B, Pp, F, C, D],
           "the perpendiculars OE, PF from the centres on AB and CD are equal: AB and CD are equally distant from the centres (III Def. 4)")
    return g, [("perpendiculars_from_the_centres", t)]


# ---------------------------------------------------------------- equilateral_in_circle_is_equiangular (def.IV.3)

@solver("equilateral_in_circle_is_equiangular")
def equilateral_in_circle(params):
    r, turn = params["OA"], params["turn_deg"]
    ns = "ABCDE"
    g = place([("O", (0, 0))] + [(n, _circ_polar((0, 0), r, 90 + 72 * i)) for i, n in enumerate(ns)], turn)
    g.update(segs("AB", "BC", "CD", "DE", "EA"))
    g.update(k=_circ_circle_obj("O", "A"), h0=["in_circle", P.fig_name("q", ns), "OA"])
    for i in range(4):
        a, b, c = ns[i], ns[i + 1], ns[(i + 2) % 5]
        g[f"h{i + 1}"] = eq([seg(a, b)], [seg(b, c)])
    t, pts = setup(g, "O", *ns)
    O, R_ = pts[0], dict(zip(ns, pts[1:]))
    R_["O"] = O
    for n in ns:
        t.step("g.join", [O, R_[n]], f"join O{n}")
    # every corner is on the circle (IV Def. 3), so every OX is a radius
    rad = {}
    for n in ns[1:]:
        on = t.step("def.IV.3", [t.g("h0"), R_[n]], f"the figure is inscribed in the circle: its angle {n} lies on the circumference")
        rad[n] = t.step("def.circle", [t.g("k"), O, R_["A"], R_[n], on], f"{n} is on the circle: O{n} equals OA")

    memo = {}

    def radii(x, y):
        if (x, y) in memo:
            return memo[(x, y)]
        memo[(x, y)] = _radii(x, y)
        return memo[(x, y)]

    def _radii(x, y):
        if x == "A":
            return rad[y]
        if y == "A":
            return rad[x]
        return t.step("ax.trans", [rad[x], rad[y]], f"O{x} and O{y} both equal OA: O{x} equals O{y}")
    links = []
    for i in range(4):
        a, b, c, d = ns[i], ns[i + 1], ns[(i + 2) % 5], ns[(i + 3) % 5]
        e_bc = radii(b, c)
        s1 = t.step("I.8", [e_bc, t.g(f"h{i + 1}"), radii(a, b)],
                    f"in the triangles O{b}{a}, O{c}{b}: O{b}, {b}{a} equal O{c}, {c}{b}, and the bases O{a}, O{b} are equal: the angle O{b}{a} equals the angle O{c}{b}")
        hcd = t.g(f"h{i + 2}") if i < 3 else None
        s2 = t.step("I.8", [e_bc, hcd if hcd is not None else _circ_eq_side(t, ns, b, c, d), radii(c, d)],
                    f"in the triangles O{b}{c}, O{c}{d}: O{b}, {b}{c} equal O{c}, {c}{d}, and the bases O{c}, O{d} are equal: the angle O{b}{c} equals the angle O{c}{d}")
        u1 = t.step("fig.ang_sum", [R_[a], R_[b], R_[c], O], f"the angle {a}{b}{c} is the angles {a}{b}O, O{b}{c} together")
        u2 = t.step("fig.ang_sum", [R_[b], R_[c], R_[d], O], f"the angle {b}{c}{d} is the angles {b}{c}O, O{c}{d} together")
        s3 = t.step("ax.add", [s1, s2], f"add: the angles O{b}{a}, O{b}{c} together equal the angles O{c}{b}, O{c}{d} together",
                    side=[ang("O", b, a), ang("O", b, c)])
        s4 = t.step("ax.trans", [u1, s3], f"so the angle {a}{b}{c} equals the angles O{c}{b}, O{c}{d} together")
        links.append(t.step("ax.trans", [s4, u2], f"and they make up the angle {b}{c}{d}: the angle {a}{b}{c} equals the angle {b}{c}{d}"))
    t.step("g.state", links, "so the angles at B, C, D, E are equal in turn, and the angle at A with them: the figure is equiangular")
    return g, [("radii_and_I.8", t)]


def _circ_eq_side(t, ns, b, c, d):
    """For the last link (D, E, A): EA equals AB, from the equal sides given in turn."""
    s = t.step("ax.trans", [t.g("h1"), t.g("h2")], "AB equals BC and BC equals CD: AB equals CD")
    s = t.step("ax.trans", [s, t.g("h3")], "and CD equals DE: AB equals DE")
    return t.step("ax.trans", [t.g("h4"), s], "and DE equals EA: EA equals AB")


# ---------------------------------------------------------------- similar_segments_on_one_base (def.III.11)

@solver("similar_segments_on_one_base")
def similar_segments_on_one_base(params):
    h, y1, y2, th, turn = params["AB_half"], params["O_height"], params["Q_height"], params["CAB_deg"], params["turn_deg"]
    A0, B0, O0, Q0 = (-h, 0), (h, 0), (0, y1), (0, y2)
    u = (math.cos(math.radians(th)), math.sin(math.radians(th)))
    along = lambda c: 2 * ((c[0] - A0[0]) * u[0] + (c[1] - A0[1]) * u[1])
    C0 = (A0[0] + along(O0) * u[0], A0[1] + along(O0) * u[1])
    D0 = (A0[0] + along(Q0) * u[0], A0[1] + along(Q0) * u[1])
    g = place([("A", A0), ("B", B0), ("O", O0), ("Q", Q0), ("C", C0), ("D", D0)], turn)
    k1, k2 = _circ_circle_obj("O", "A"), _circ_circle_obj("Q", "A")
    g["B"] = dict(g["B"], on=[k1, k2])
    g["C"] = dict(g["C"], on=[k1])
    g["D"] = dict(g["D"], on=[k2])
    g.update(segs("AB", "AD"))
    g.update(k1=k1, k2=k2, l1=P.norm(["line", "ACD"]))
    t, (A, B, O, Q, C, D) = setup(g, "A", "B", "O", "Q", "C", "D")
    t.step("g.join", [C, B], "join CB")
    t.step("g.join", [D, B], "join DB")
    sg1 = t.step("def.III.6", [t.g("k1"), A, C, B], "AB and the circumference ACB contain a segment of the first circle")
    sg2 = t.step("def.III.6", [t.g("k2"), A, D, B], "AB and the circumference ADB contain a segment of the second circle")
    a1 = t.step("def.III.8", [sg1, A, C, B, C], "the angle ACB, at C on its circumference, is an angle in the segment ACB")
    a2 = t.step("def.III.8", [sg2, A, D, B, D], "the angle ADB, at D on its circumference, is an angle in the segment ADB")
    x = t.step("I.16", [B, D, C, A], "DC of the triangle BDC is produced to A: the exterior angle BCA is greater than the interior opposite angle BDC")
    y = t.step("fig.same_angle", [A, D, B, C], "C is on DA, so the angle ADB is the angle CDB")
    z = t.step("ax.subst", [pick(x, gt([ang("B", "C", "A")], [ang("B", "D", "C")])), y],
               "so the angle ACB is greater than the angle ADB", out=ang("B", "D", "C"))
    sup = ["similar", ["OA", "ACB"], ["QA", "ADB"]]
    fig = {"A": pt("A", 0.2, 0.3), "B": pt("B", 0.8, 0.3), "C": pt("C", 0.4, 0.6), "D": pt("D", 0.5, 0.75)}

    def argue(sub, s_, args):
        e = sub.step("def.III.11", [s_, args[0], args[1]],
                     "if the segments were similar, the angles in them would be equal (III Def. 11): the angle ACB would equal the angle ADB")
        sub.step("ax.absurd", [e, args[2]], "but the angle ACB is greater than the angle ADB: the greater would equal the less")
    t.suppose(sup, fig, [a1, a2, z], "suppose the segments ACB and ADB on the same base AB, on the same side of it and not coinciding, were similar", argue)
    return g, [("I.16", t)]


# ---------------------------------------------------------------- square_in_a_square (def.IV.1)

def _circ_right_at(t, R, X0, V, Y0, X, Y, r):
    """From the right angle X0 V Y0 (r), the right angle X V Y, with X on V X0
    and Y on V Y0 (each on the same ray)."""
    if X != X0:
        x = t.step("fig.same_angle", [R[X0], R[V], R[Y0], R[X]], f"{X} is on {V}{X0}, so the angle {X}{V}{Y0} is the angle {X0}{V}{Y0}")
        r = t.step("ax.trans", [r, x], f"so the angle {X}{V}{Y0} is a right angle")
    if Y != Y0:
        x = t.step("fig.same_angle", [R[Y0], R[V], R[X], R[Y]], f"{Y} is on {V}{Y0}, so the angle {X}{V}{Y} is the angle {X}{V}{Y0}")
        r = t.step("ax.trans", [r, x], f"so the angle {X}{V}{Y} is a right angle")
    return r


def _circ_corner_sum(t, R, V, X, Y, rV):
    """The triangle XVY right-angled at V (rV): the angles VXY, VYX together
    equal one right angle (I.32)."""
    s = t.step("I.32.sum", [R[V], R[X], R[Y]], f"the three angles of the triangle {V}{X}{Y} together equal two right angles")
    s = t.step("ax.subst", [s, rV], f"the angle at {V} is a right angle", out=ang(X, V, Y))
    return t.step("ax.cancel", [s], f"take one right angle from both: the angles {V}{X}{Y} and {V}{Y}{X} together equal one right angle")


def _circ_inner_right(t, R, M, X, Y, P1, P2, two):
    """M on the straight line XY, P1 and P2 on one side of it, and `two` says
    the angles P1 M X and P2 M Y together equal one right angle: the angle
    P1 M P2 is a right angle (I.13)."""
    s = t.step("I.13", [R[P1], R[M], R[X], R[Y]], f"{P1}{M} stands on the straight line {X}{Y}: the angles {P1}{M}{X} and {P1}{M}{Y} together equal two right angles")
    w = t.step("fig.ang_sum", [R[P1], R[M], R[Y], R[P2]], f"{P2} lies within the angle {P1}{M}{Y}: it is the angles {P1}{M}{P2} and {P2}{M}{Y} together")
    s = t.step("ax.subst", [s, w], f"put the angles {P1}{M}{P2} and {P2}{M}{Y} for the angle {P1}{M}{Y}", out=ang(P1, M, Y))
    s = t.step("ax.subst", [s, two], f"put one right angle for the angles {P1}{M}{X} and {P2}{M}{Y}",
               result=eq(["R", ang(P1, M, P2)], ["R", "R"]))
    return t.step("ax.cancel", [s], f"take one right angle from both: the angle {P1}{M}{P2} is a right angle")


@solver("square_in_a_square")
def square_in_a_square(params):
    s_, a, turn = params["AB"], params["AP"], params["turn_deg"]
    g = place([("A", (0, 0)), ("B", (s_, 0)), ("C", (s_, s_)), ("D", (0, s_)), ("P", (a, 0))], turn)
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=["sq", P.fig_name("sq", "ABCD")], l1=P.norm(["line", "APB"]))
    t, (A, B, C, D, Pp) = setup(g, "A", "B", "C", "D", "P")
    R_ = {"A": A, "B": B, "C": C, "D": D, "P": Pp}
    sq = t.g("h1")
    side = {k: t.step("def.square", [sq], f"the sides of the square are equal: {k[0]}{k[1]} equals {k[2]}{k[3]}",
                      result=eq([seg(k[0], k[1])], [seg(k[2], k[3])])) for k in ("ABBC", "ABCD", "ABDA")}
    right = {V: t.step("def.square", [sq], f"the angle {X}{V}{Y} of the square is a right angle", result=eq([ang(X, V, Y)], ["R"]))
             for X, V, Y in ("DAB", "ABC", "BCD", "CDA")}
    # AP is less than each side, so it can be cut off from each
    w = t.step("fig.seg_sum", [A, Pp, B], "P is on AB: AB is AP and PB together")
    g1 = pick(t.step("ax.whole_part_sum", [w], "the whole AB is greater than its part AP"), gt([seg("A", "B")], [seg("A", "P")]))
    gBC = t.step("ax.subst", [g1, side["ABBC"]], "AB equals BC: so BC is greater than AP", out=seg("A", "B"))
    gCD = t.step("ax.subst", [g1, side["ABCD"]], "AB equals CD: so CD is greater than AP", out=seg("A", "B"))
    gDA = t.step("ax.subst", [g1, side["ABDA"]], "AB equals DA: so DA is greater than AP", out=seg("A", "B"))
    Q = t.tool("c.I3.on", [C, B, A, Pp, gBC], "Q", "from BC cut off BQ equal to AP")
    Rr = t.tool("c.I3.on", [D, C, A, Pp, gCD], "R", "from CD cut off CR equal to AP")
    S = t.tool("c.I3.on", [A, D, A, Pp, gDA], "S", "from DA cut off DS equal to AP")
    R_.update(Q=Q, R=Rr, S=S)
    for x, y in ((Pp, Q), (Q, Rr), (Rr, S), (S, Pp)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    eQ = pick(Q, eq([seg("B", "Q")], [seg("A", "P")]))
    eR = pick(Rr, eq([seg("C", "R")], [seg("A", "P")]))
    eS = pick(S, eq([seg("D", "S")], [seg("A", "P")]))
    # the remainders PB, QC, RD, SA are equal (equals from equals)
    parts = {}
    for (X, M, Y) in (("A", "P", "B"), ("B", "Q", "C"), ("C", "R", "D"), ("D", "S", "A")):
        parts[X] = w if X == "A" else t.step("fig.seg_sum", [R_[X], R_[M], R_[Y]], f"{M} is on {X}{Y}: {X}{Y} is {X}{M} and {M}{Y} together")
    cut = {"A": None, "B": eQ, "C": eR, "D": eS}

    def remainder(X, Y, eXY):
        """X..Y and Y..Z consecutive sides, equal (eXY): the remainders after the cut-off parts are equal."""
        e = t.step("ax.trans", [parts[X], eXY], f"{X}{Y}, made up of its parts, equals the next side")
        e = t.step("ax.trans", [e, parts[Y]], f"so the parts of the one side together equal the parts of the next")
        m = {"A": "P", "B": "Q", "C": "R", "D": "S"}
        nxt = {"A": "B", "B": "C", "C": "D", "D": "A"}
        cx, cy = m[X], m[Y]
        if cut[X] is None:
            ec = cut[Y]
        elif cut[Y] is None:
            ec = cut[X]
        else:
            ec = t.step("ax.trans", [cut[X], cut[Y]], f"{X}{cx} and {Y}{cy} both equal AP, so they are equal")
        cuts_eq[X] = ec
        return t.step("ax.subtract", [e, ec], f"take the equal parts {X}{cx} and {Y}{cy}: the remainders {cx}{nxt[X]} and {cy}{nxt[Y]} are equal",
                      result=eq([seg(cx, nxt[X])], [seg(cy, nxt[Y])]))
    cuts_eq = {}
    eBC = side["ABBC"]
    eCD = t.step("ax.trans", [side["ABBC"], side["ABCD"]], "BC and CD both equal AB, so they are equal")
    eDA = t.step("ax.trans", [side["ABCD"], side["ABDA"]], "CD and DA both equal AB, so they are equal")
    rPB_QC = remainder("A", "B", eBC)
    rQC_RD = remainder("B", "C", eCD)
    rRD_SA = remainder("C", "D", eDA)
    rSA_PB = t.step("ax.trans", [rPB_QC, rQC_RD], "PB equals QC and QC equals RD")
    rSA_PB = t.step("ax.trans", [rSA_PB, rRD_SA], "and RD equals SA: so SA equals PB")
    # the right angles of the four corner triangles
    rA = _circ_right_at(t, R_, "D", "A", "B", "S", "P", right["A"])
    rB = _circ_right_at(t, R_, "A", "B", "C", "P", "Q", right["B"])
    rC = _circ_right_at(t, R_, "B", "C", "D", "Q", "R", right["C"])
    rD = _circ_right_at(t, R_, "C", "D", "A", "R", "S", right["D"])
    eAB_P = t.step("ax.trans", [rA, rB], "the angles at A and B are right, so they are equal")
    eBC_P = t.step("ax.trans", [rB, rC], "the angles at B and C are right, so they are equal")
    eCD_P = t.step("ax.trans", [rC, rD], "the angles at C and D are right, so they are equal")
    eDA_P = t.step("ax.trans", [rD, rA], "the angles at D and A are right, so they are equal")
    eAP_CR, eCR_DS = cuts_eq["B"], cuts_eq["C"]
    k1 = t.step("I.4", [rSA_PB, eQ, eAB_P], "AS, AP equal BP, BQ and contain equal angles: SP equals PQ, the angle ASP equals BPQ and APS equals BQP")
    k2 = t.step("I.4", [rPB_QC, eAP_CR, eBC_P], "BP, BQ equal CQ, CR and contain equal angles: PQ equals QR, the angle BPQ equals CQR and BQP equals CRQ")
    k3 = t.step("I.4", [rQC_RD, eCR_DS, eCD_P], "CQ, CR equal DR, DS and contain equal angles: QR equals RS, the angle CQR equals DRS and CRQ equals DSR")
    k4 = t.step("I.4", [rRD_SA, eS, eDA_P], "DR, DS equal AS, AP and contain equal angles: RS equals SP, the angle DRS equals ASP and DSR equals APS")
    # the two acute angles of each corner triangle make one right angle
    sA = _circ_corner_sum(t, R_, "A", "S", "P", rA)
    sB = _circ_corner_sum(t, R_, "B", "P", "Q", rB)
    sC = _circ_corner_sum(t, R_, "C", "Q", "R", rC)
    sD = _circ_corner_sum(t, R_, "D", "R", "S", rD)
    tP = t.step("ax.subst", [sA, pick(k1, eq([ang("A", "S", "P")], [ang("B", "P", "Q")]))], "the angle ASP equals the angle BPQ: so APS and BPQ together make one right angle", out=ang("A", "S", "P"))
    tQ = t.step("ax.subst", [sB, pick(k2, eq([ang("B", "P", "Q")], [ang("C", "Q", "R")]))], "the angle BPQ equals the angle CQR: so BQP and CQR together make one right angle", out=ang("B", "P", "Q"))
    tR = t.step("ax.subst", [sC, pick(k3, eq([ang("C", "Q", "R")], [ang("D", "R", "S")]))], "the angle CQR equals the angle DRS: so CRQ and DRS together make one right angle", out=ang("C", "Q", "R"))
    tS = t.step("ax.subst", [sD, pick(k4, eq([ang("D", "R", "S")], [ang("A", "S", "P")]))], "the angle DRS equals the angle ASP: so DSR and ASP together make one right angle", out=ang("D", "R", "S"))
    iP = _circ_inner_right(t, R_, "P", "A", "B", "S", "Q", tP)
    iQ = _circ_inner_right(t, R_, "Q", "B", "C", "P", "R", tQ)
    iR = _circ_inner_right(t, R_, "R", "C", "D", "Q", "S", tR)
    iS = _circ_inner_right(t, R_, "S", "D", "A", "R", "P", tS)
    sqP = t.step("def.square_from", [Pp, Q, Rr, S, pick(k1, eq([seg("P", "S")], [seg("P", "Q")])), pick(k2, eq([seg("P", "Q")], [seg("Q", "R")])),
                                     pick(k3, eq([seg("Q", "R")], [seg("R", "S")])), iP, iQ, iR, iS],
                 "PQRS has its four sides equal and its four angles right angles: it is a square")
    inF = t.step("def.IV.1", [A, B, C, D, Pp, Q, Rr, S], "the angles P, Q, R, S of PQRS lie on the sides AB, BC, CD, DA in turn: PQRS is inscribed in ABCD")
    t.step("g.state", [sqP, inF], "so the square PQRS, with its angle at the given point P, is inscribed in the square ABCD")
    return g, [("equal_cuts_from_the_corners", t)]


# ---------------------------------------------------------------- square_about_a_circle (def.IV.4)

def _circ_touches_at(t, R, k, ctr, thr, side, T, U, rT, frac, name, to_radius):
    """The radius ctr-T is at right angles to the side at T (rT: the angle
    ctr T U is right): any point of the side other than T is without the
    circle (I.17, I.19), so the side touches the circle at T (III Def. 2)."""
    m = t.coords
    at = tuple(m[T][j] + frac * (m[U][j] - m[T][j]) for j in (0, 1))
    side = side or t.on_drawn(T, U, at)
    ends = side.value.get("seg") or side.value.get("ray")
    X = t.step("g.point", [side] + [R[e] for e in ends], f"take any point {name} of the side other than {T}", result=pt(name, *at),
               free=f"any point of the straight line other than {T}, on either side of {T} and produced: the same argument")
    R[name] = X
    t.step("g.join", [R[ctr], X], f"join {ctr}{name}")
    rX = _right_transfer(t, R, T, ctr, U, ctr, name, rT)
    s1 = t.step("I.17", [R[ctr], R[T], X], f"the angles {ctr}{T}{name} and {ctr}{name}{T} of the triangle {ctr}{T}{name} are together less than two right angles")
    s2 = t.step("ax.subst", [s1, rX], f"the angle {ctr}{T}{name} is a right angle", result=gt(["R", "R"], ["R", ang(ctr, name, T)]))
    s3 = t.step("ax.cancel", [s2], f"take one right angle from both: the angle {ctr}{name}{T} is less than a right angle")
    s4 = t.step("ax.subst", [s3, rX], f"so the angle {ctr}{T}{name}, a right angle, is greater than the angle {ctr}{name}{T}",
                result=gt([ang(ctr, T, name)], [ang(ctr, name, T)]))
    s5 = t.step("I.19", [s4], f"the greater angle has the greater side opposite it: {ctr}{name} is greater than {ctr}{T}")
    if to_radius is not None:
        s5 = t.step("ax.trans_unequal", [s5, to_radius], f"and {ctr}{T} equals {ctr}{thr}, the radius: so {ctr}{name} is greater than {ctr}{thr}")
    o = t.step("def.circle", [k, R[ctr], R[thr], X, s5], f"{ctr}{name} is greater than the radius: {name} is without the circle")
    return t.step("def.III.2", [k, R[ctr], R[thr], R[T], R[U], X, o],
                  f"the side meets the circle at {T}, and any other point of it is without the circle: it meets the circle and does not cut it, so it touches the circle at {T}")


@solver("square_about_a_circle")
def square_about_a_circle(params):
    r, turn = params["OA"], params["turn_deg"]
    g = place([("O", (0, 0)), ("A", (r, 0))], turn)
    g.update(k=_circ_circle_obj("O", "A"))
    t, (O, A) = setup(g, "O", "A")
    k = t.g("k")
    m = t.coords
    R_ = {"O": O, "A": A}
    u = P.sub(m["A"], m["O"])
    ray = t.produce(A, O, "produce AO beyond O")
    C = t.step("g.mark", [k, ray, O, A, A, O], "mark C where AO produced meets the circle again: AC is a diameter",
               result=pt("C", m["O"][0] - u[0], m["O"][1] - u[1]))
    R_["C"] = C
    w = (u[1], -u[0])          # the perpendicular diameter, on the side c.I11 takes
    rr = P.dist(m["O"], m["A"])
    marks = [P.add_at(m["O"], w, rr), P.add_at(m["O"], (-w[0], -w[1]), rr)]
    E = free_point(t, "c.I11", [O, A, C], "E", "at the centre O draw OE at right angles to AC", avoid=marks,
                   free="either side of AC: the same construction")
    R_["E"] = E
    t.step("g.join", [O, E], "draw OE")
    ray2 = t.produce(E, O, "produce EO beyond O")
    B = t.step("g.mark", [k, ray2, O, A, E, O], "mark B where OE meets the circle", result=pt("B", *marks[0]))
    D = t.step("g.mark", [k, ray2, O, A, E, O], "mark D where EO produced meets the circle: BD is a diameter", result=pt("D", *marks[1]))
    R_.update(B=B, D=D)
    m = t.coords
    corner = {"F": ("A", "B"), "G": ("B", "C"), "H": ("C", "D"), "K": ("D", "A")}
    cat = {c: P.add_at(P.add_at(m["O"], P.sub(m[a], m["O"]), rr), P.sub(m[b], m["O"]), rr) for c, (a, b) in corner.items()}
    # the straight lines touching at A, B, C, D: at right angles to the diameters
    tan = {}
    for X, (Y, Z), nm in (("A", ("O", "C"), "L"), ("B", ("O", "D"), "M"), ("C", ("O", "A"), "N"), ("D", ("O", "B"), "Q")):
        tan[X] = free_point(t, "c.I11", [R_[X], R_[Y], R_[Z]], nm, f"at {X} draw {X}{nm} at right angles to the diameter",
                            avoid=list(cat.values()), free="either way along the straight line: the same construction")
        R_[nm] = tan[X]
    F = line_meet(t, A, tan["A"], B, tan["B"], "F")
    G = line_meet(t, B, tan["B"], C, tan["C"], "G")
    H = line_meet(t, C, tan["C"], D, tan["D"], "H")
    K = line_meet(t, D, tan["D"], A, tan["A"], "K")
    R_.update(F=F, G=G, H=H, K=K)
    # the right angles at the centre
    rAOE = pick(E, eq([ang("A", "O", "E")], ["R"]))
    x = t.step("fig.same_angle", [E, O, A, B], "B is on OE, so the angle AOB is the angle AOE")
    rAOB = t.step("ax.trans", [rAOE, x], "so the angle AOB is a right angle")
    rBOC = _right_transfer(t, R_, "O", "A", "B", "C", "B", rAOB)
    rCOD = _right_transfer(t, R_, "O", "C", "B", "C", "D", rBOC)
    rDOA = _right_transfer(t, R_, "O", "A", "B", "A", "D", rAOB)
    # the right angles at A, B, C, D, towards each corner
    rt = {}
    for X, nm in (("A", "L"), ("B", "M"), ("C", "N"), ("D", "Q")):
        f0 = pick(tan[X], eq([ang("O", X, nm)], ["R"]))
        for c, (a, b) in corner.items():
            if X in (a, b):
                rt[(X, c)] = _right_transfer(t, R_, X, "O", nm, "O", c, f0)
    # each corner with the centre and its two contacts is a parallelogram
    rO = {"F": rAOB, "G": rBOC, "H": rCOD, "K": rDOA}
    nxt = {"F": "G", "G": "H", "H": "K", "K": "F"}
    prv = {v: k_ for k_, v in nxt.items()}
    opp = {"A": "C", "B": "D", "C": "A", "D": "B"}
    I34 = {}
    par = {}  # the tangent at a point is parallel to the other diameter: proved once, used by both corners on it
    for c, (a, b) in corner.items():
        # c a ∥ O b: the angles c a O and a O b together are two right angles
        if a not in par:
            s1 = t.step("ax.add", [rt[(a, c)], rO[c]], f"the angles {c}{a}O and {a}O{b} are right angles: together they make two right angles",
                        result=eq([ang(c, a, "O"), ang(a, "O", b)], ["R", "R"]))
            par[a] = t.step("I.28.int", [s1, R_[prv[c]], R_[c], R_[opp[b]], R_[b], R_[a], O],
                            f"O{a} falls on {prv[c]}{c} and {opp[b]}{b} making the interior angles on one side two right angles: {a}{c} is parallel to O{b}")
        p1 = par[a]
        if b not in par:
            s2 = t.step("ax.add", [rt[(b, c)], rO[c]], f"the angles {c}{b}O and {b}O{a} are right angles: together they make two right angles",
                        result=eq([ang(c, b, "O"), ang(b, "O", a)], ["R", "R"]))
            par[b] = t.step("I.28.int", [s2, R_[nxt[c]], R_[c], R_[opp[a]], R_[a], R_[b], O],
                            f"O{b} falls on {nxt[c]}{c} and {opp[a]}{a} making the interior angles on one side two right angles: {b}{c} is parallel to O{a}")
        p2 = par[b]
        vals = [R_[a].value, O.value, R_[b].value, R_[c].value, p1.value, p2.value]
        ex = P.extra_names(vals, 6)
        pg = t.step("def.parallelogram_from", [R_[a], O, R_[b], R_[c], p1, p2] + [R_[n] for n in ex],
                    f"{a}O{b}{c} has its opposite sides parallel: it is a parallelogram")
        I34[c] = t.step("I.34", [pg], f"the opposite sides and angles of the parallelogram {a}O{b}{c} are equal")
    # the angles of FGHK are right angles
    rights = []
    for c, (a, b) in corner.items():
        e = pick(I34[c], eq([ang(a, c, b)], [ang(a, "O", b)]))
        r1 = t.step("ax.trans", [rO[c], e], f"the angle {a}{c}{b} equals the right angle {a}O{b}")
        rights.append(_circ_right_at(t, R_, a, c, b, prv[c], nxt[c], r1) if c in ("F", "H") else
                      _circ_right_at(t, R_, b, c, a, nxt[c], prv[c], r1))
    # the radii, and each half side equal to OA
    rad = {"A": None}
    for X in "BCD":
        rad[X] = t.step("def.circle", [k, O, A, R_[X]], f"{X} is on the circle: O{X} equals OA")

    def to_OA(c, X, Y):
        """The half side cY (opposite OX in the parallelogram) equals OA."""
        e = pick(I34[c], eq([seg(c, Y)], [seg("O", X)]))
        return e if rad[X] is None else t.step("ax.trans", [e, rad[X]], f"{c}{Y} equals O{X}, a radius: so {c}{Y} equals OA")
    half = {}
    for c, (a, b) in corner.items():
        half[(c, b)] = to_OA(c, a, b)
        half[(c, a)] = to_OA(c, b, a)
    sides = []
    for c in "FGHK":
        d = nxt[c]
        T = corner[c][1]                        # the contact on the side c d
        s = t.step("fig.seg_sum", [R_[c], R_[T], R_[d]], f"{T} is on {c}{d}: {c}{d} is {c}{T} and {T}{d} together")
        s = t.step("ax.subst", [s, half[(c, T)]], f"{c}{T} equals OA", out=seg(c, T))
        s = t.step("ax.subst", [s, half[(d, T)]], f"and {T}{d} equals OA: so {c}{d} is twice OA", out=seg(T, d))
        sides.append(s)
    e1 = t.step("ax.trans", [sides[0], sides[1]], "FG and GH are each twice OA: they are equal")
    e2 = t.step("ax.trans", [sides[1], sides[2]], "GH and HK are each twice OA: they are equal")
    e3 = t.step("ax.trans", [sides[2], sides[3]], "HK and KF are each twice OA: they are equal")
    sq = t.step("def.square_from", [F, G, H, K, e1, e2, e3] + rights,
                "FGHK has its four sides equal and its four angles right angles: it is a square")
    # each side touches the circle at its contact
    touch = []
    for c, T, U, nm in (("F", "B", "G", "S"), ("G", "C", "H", "T"), ("H", "D", "K", "X"), ("K", "A", "F", "Y")):
        side = None
        touch.append(_circ_touches_at(t, R_, k, "O", "A", side, T, U, rt[(T, U)], 0.5, nm, rad[T]))
    ab = t.step("def.IV.4", [F, G, H, K, B, C, D, A] + touch,
                "each side of FGHK touches the circle: FGHK is described about it")
    t.step("g.state", [sq, ab], "so the square FGHK is described about the given circle")
    return g, [("tangents_at_the_ends_of_two_diameters", t)]


# ---------------------------------------------------------------- less_chord_farther (def.III.5)

@solver("less_chord_farther")
def less_chord_farther(params):
    r, ab, cd, turn = params["OA"], params["AB"], params["CD"], params["turn_deg"]
    O0 = (0, 0)
    tA = 2 * math.degrees(math.asin(ab / (2 * r)))
    tC = 2 * math.degrees(math.asin(cd / (2 * r)))
    g = place([("O", O0), ("A", _circ_polar(O0, r, 200)), ("B", _circ_polar(O0, r, 200 + tA)),
               ("C", _circ_polar(O0, r, 30)), ("D", _circ_polar(O0, r, 30 + tC))], turn)
    for x in "BCD":
        g[x] = dict(g[x], on=[_circ_circle_obj("O", "A")])
    g.update(segs("AB", "CD"))
    g.update(k=_circ_circle_obj("O", "A"), h1=gt([seg("A", "B")], [seg("C", "D")]))
    t, (O, A, B, C, D) = setup(g, "O", "A", "B", "C", "D")
    k = t.g("k")
    E = t.tool("c.I12", [O, A, B], "E", "from the centre O draw OE perpendicular to AB")
    F = t.tool("c.I12", [O, C, D], "F", "from the centre O draw OF perpendicular to CD")
    for x, y in ((O, E), (O, A), (O, B), (O, F), (O, C), (O, D)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    R_ = {"O": O, "A": A, "B": B, "C": C, "D": D, "E": E, "F": F}
    rE, rF = pick(E, eq([ang("O", "E", "A")], ["R"])), pick(F, eq([ang("O", "F", "C")], ["R"]))
    hE, q1 = _circ_half_chord(t, R_, k, "O", "A", "B", E, rE, "E")
    # OC is a radius: the half chord CF by the same steps, read from C
    rFD = _right_transfer(t, R_, "F", "C", "O", "D", "O", rF)
    q2 = t.step("I.47", [rF], "the triangle OFC is right-angled at F: the square on OC equals the squares on OF and FC")
    q3 = t.step("I.47", [rFD], "the triangle OFD is right-angled at F: the square on OD equals the squares on OF and FD")
    rC = t.step("def.circle", [k, O, A, C], "C is on the circle: OC equals OA")
    rD = t.step("def.circle", [k, O, A, D], "D is on the circle: OD equals OA")
    eCD = t.step("ax.trans", [rC, rD], "OC and OD both equal OA: they are equal")
    s = t.step("lem.sq_of_equal", [eCD], "so the squares on OC and OD are equal")
    s = t.step("ax.trans", [q2, s], "so the square on OD equals the squares on OF and FC")
    s = t.step("ax.trans", [s, q3], "and the squares on OF, FC together equal the squares on OF, FD together")
    s = t.step("ax.cancel", [s], "take the square on OF from both: the squares on FC and FD are equal")
    hF = t.step("lem.equal_squares", [s], "equal squares stand on equal straight lines: CF equals FD")
    # AE is greater than CF: halves of the unequal chords
    s1 = t.step("fig.seg_sum", [A, E, B], "E is on AB: AB is AE and EB together")
    s1 = t.step("ax.subst", [s1, hE], "EB equals AE: so AB is twice AE", out=seg("B", "E"))
    s2 = t.step("fig.seg_sum", [C, F, D], "F is on CD: CD is CF and FD together")
    s2 = t.step("ax.subst", [s2, hF], "FD equals CF: so CD is twice CF", out=seg("D", "F"))
    s3 = t.step("ax.subst", [t.g("h1"), s1], "AB is greater than CD: so twice AE is greater than CD", out=seg("A", "B"))
    s3 = t.step("ax.subst", [s3, s2], "and CD is twice CF", out=seg("C", "D"))
    gAC = t.step("ax.halves_unequal", [s3], "the halves of unequals are unequal in the same order: AE is greater than CF")
    # the squares
    sqA = t.step("lem.sq_greater", [gAC], "the greater straight line has the greater square: the square on AE is greater than the square on CF")
    sq1 = t.step("lem.sq_of_equal", [rC], "OC equals OA, so the squares on them are equal")
    s4 = t.step("ax.trans", [q1, sq1], "so the square on OC equals the squares on OE and EA")
    s4 = t.step("ax.trans", [s4, q2], "so the squares on OE, EA together equal the squares on OF, FC together")
    cO = t.step("ax.common", [O, E], "OE is common")
    sO = t.step("lem.sq_of_equal", [cO], "so the square on OE is the square on OE")
    s5 = t.step("ax.add_unequal", [sqA, sO], "add the square on OE to both: the squares on AE, OE together are greater than the squares on CF, OE together")
    s6 = t.step("ax.subst", [s5, s4], "the squares on OE, EA together equal the squares on OF, FC together: so the squares on OF, FC together are greater than the squares on CF, OE together",
                result=gt([P.sq("C", "F"), P.sq("F", "O")], [P.sq("C", "F"), P.sq("E", "O")]))
    s7 = t.step("ax.cancel", [s6], "take the square on CF from both: the square on OF is greater than the square on OE")
    s8 = t.step("lem.sq_greater", [s7], "the greater square stands on the greater straight line: OF is greater than OE")
    t.step("def.III.5", [s8, rE, rF, O, E, A, B, O, F, C, D],
           "the perpendicular OF from the centre on CD is greater than the perpendicular OE on AB: CD, the less, is farther from the centre (III Def. 5)")
    return g, [("perpendiculars_from_the_centre", t)]


# ---------------------------------------------------------------- greater_chord_greater_arc (I.25, def.III.1.arc)

@solver("greater_chord_greater_arc")
def greater_chord_greater_arc(params):
    r, bc, ef, turn = params["OA"], params["BC_deg"], params["EF_deg"], params["turn_deg"]
    O0 = (0, 0)
    pts = [("O", O0), ("A", _circ_polar(O0, r, 0)),
           ("B", _circ_polar(O0, r, 60)), ("X", _circ_polar(O0, r, 60 + bc / 2)), ("C", _circ_polar(O0, r, 60 + bc)),
           ("E", _circ_polar(O0, r, 220)), ("Y", _circ_polar(O0, r, 220 + ef / 2)), ("F", _circ_polar(O0, r, 220 + ef))]
    g = place(pts, turn)
    for x in "BXCEYF":
        g[x] = dict(g[x], on=[_circ_circle_obj("O", "A")])
    g.update(segs("BC", "EF"))
    g.update(k=_circ_circle_obj("O", "A"), h1=gt([seg("B", "C")], [seg("E", "F")]))
    t, (O, A, B, X, C, E, Y, F) = setup(g, "O", "A", "B", "X", "C", "E", "Y", "F")
    k = t.g("k")
    for p in (A, B, C, E, F):
        t.step("g.join", [O, p], f"join O{p.value['pt']}")
    rad = {p.value["pt"]: t.step("def.circle", [k, O, A, p], f"{p.value['pt']} is on the circle: O{p.value['pt']} equals OA") for p in (B, C, E, F)}
    e1 = t.step("ax.trans", [rad["B"], rad["E"]], "OB and OE both equal OA: they are equal")
    e2 = t.step("ax.trans", [rad["C"], rad["F"]], "OC and OF both equal OA: they are equal")
    a = t.step("I.25", [e1, e2, t.g("h1")],
               "the triangles BOC, EOF have OB, OC equal to OE, OF, and the base BC greater than the base EF: the angle BOC is greater than the angle EOF")
    t.step("def.III.1.arc", [k, O, k, O, a, B, X, C, E, Y, F],
           "apply the circle to itself so that the angle EOF falls on the angle BOC: the less angle falls within the greater, so the arc EYF falls on a part of the arc BXC: the arc BXC is greater than the arc EYF")
    return g, [("angles_at_the_centre", t)]


# ---------------------------------------------------------------- segment_and_sector_on_a_chord (def.III.10)

@solver("segment_and_sector_on_a_chord")
def segment_and_sector_on_a_chord(params):
    c_, r, turn = params["XY"], params["UV"], params["turn_deg"]
    X0, Y0 = (0, 0), (c_, 0)
    U0 = (0.1 * c_, -0.55 * c_)
    g = place([("X", X0), ("Y", Y0), ("U", U0), ("V", (U0[0] + r, U0[1]))], turn)
    g.update(segs("XY", "UV"))
    t, (X, Y, U, V) = setup(g, "X", "Y", "U", "V")
    m = t.coords
    M = t.tool("c.I10", [X, Y], "M", "bisect the given chord XY at M")
    h = math.sqrt(r * r - (c_ / 2) ** 2)
    k0 = P.WANT["c.I11"]([M.value, X.value, Y.value], "K")[0]
    Oat = P.add_at(m["M"], P.sub(k0, m["M"]), h)
    K = free_point(t, "c.I11", [M, X, Y], "K", "at M draw MK at right angles to XY", avoid=[Oat],
                   free="either side of XY: the same construction")
    Z = t.tool("c.I2", [X, U, V], "Z", "at the point X place XZ equal to the given radius UV")
    t.step("g.join", [X, Z], "draw XZ")
    kz = t.step("g.circle", [X, Z], "with centre X and distance XZ describe a circle")
    m = t.coords
    line = t.segs.get("".join(sorted("KM"))) or t.step("g.join", [M, K], "draw MK")
    if P.dist(m["M"], m["K"]) < h:
        line = t.produce(M, K, "produce MK beyond K")
    O = t.step("g.mark", [kz, line, X, Z, M, K], "mark O where the circle meets MK", result=pt("O", *Oat))
    R_ = {"X": X, "Y": Y, "M": M, "K": K, "O": O}
    for a, b in ((O, X), (O, Y)):
        t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
    e1 = t.step("def.circle", [kz, X, Z, O], "O is on the circle with centre X: XO equals XZ")
    eO = t.step("ax.trans", [e1, pick(Z, eq([seg("X", "Z")], [seg("U", "V")]))], "and XZ equals UV: so XO equals the given radius UV")
    rX = _right_transfer(t, R_, "M", "X", "K", "X", "O", pick(K, eq([ang("X", "M", "K")], ["R"])))
    rY = _right_transfer(t, R_, "M", "X", "O", "Y", "O", rX)
    ea = t.step("ax.trans", [rX, rY], "the angles XMO and YMO are right angles, so they are equal")
    cm = t.step("ax.common", [O, M], "OM is common to the triangles XMO and YMO")
    k4 = t.step("I.4", [pick(M, eq([seg("X", "M")], [seg("M", "Y")])), cm, ea],
                "XM, MO equal YM, MO and contain equal angles: OX equals OY")
    k = t.step("g.circle", [O, X], "with centre O and distance OX describe a circle")
    oY = t.step("def.circle", [k, O, X, Y, pick(k4, eq([seg("O", "X")], [seg("O", "Y")]))], "OY equals OX, the radius: Y is on the circle")
    m = t.coords
    wdir = P.sub(m["M"], m["O"])
    W = t.step("g.point", [k, O, X], "take any point W of the circle on the side of XY away from the centre", result=pt("W", *P.add_at(m["O"], (wdir[0] + 0.25 * (m["Y"][0] - m["X"][0]), wdir[1] + 0.25 * (m["Y"][1] - m["X"][1])), r)),
               free="any point of the arc XY on that side: the same segment and sector")
    s1 = t.step("def.III.6", [k, X, W, Y, oY], "the chord XY and the circumference XWY contain a segment of the circle")
    s2 = t.step("def.III.10", [k, O, X, W, Y, oY], "the radii OX, OY containing the angle XOY at the centre, and the circumference XWY cut off by them, contain a sector")
    t.step("g.state", [s1, s2, eO], "so the segment XWY and the sector OXWY have the given chord XY, and the circle the given radius UV")
    return g, [("centre_on_the_perpendicular_through_the_middle", t)]
