KIND = "construction"

# The circle with centre O drawn through K; the point P within it; the square on the straight line ST (the given
# square, taken by its side). AB is the diameter through P, A the end nearer P, and Z an end of the chord through P at
# right angles to AB, so that the square on PZ is the rectangle BP, PA (II.5, I.47). For a chord XY through P, the
# rectangle YX, XP is the rectangle YP, PX with the square on PX (II.3), and the rectangle YP, PX is the rectangle BP,
# PA (III.35): so the rectangle YX, XP is the squares on PX and PZ, and PX lies between PA and PB (I.20). The limits
# are the rectangles BA, AP and AB, BP, which the diameter itself gives (X at A, X at B).
#
# Each configuration is its own trace on its own figure. P not the centre: the square between the limits (the chord
# found by placing ZW equal to ST with W on AB produced beyond A, so that the square on PW is the given square less the square on PZ,
# and taking PX equal to PW); twice the rectangle BP, PA (the boundary where X falls on Z: the chord at right angles
# to AB); at either limit (the diameter); and below the lower limit and above the upper (no chord, every chord
# through P examined: the diameter, the chord at right angles to it, and any other). P the centre: every chord
# through P is a diameter and its rectangle is twice the square on the radius, so the limits close up; the square
# equal to it, less and greater.

O0, R0, D0 = (0.50, 0.52), 0.30, 0.12          # centre, radius, OP
S0 = (0.04, 0.07)
CENTRE = (["P is not the centre", "P is the centre"],
          "whether the given point P is the centre of the circle: through any other point within it one diameter "
          "passes, and through the centre every chord is a diameter")
WHERE = (["less than the rectangle BA, AP", "equal to the rectangle BA, AP",
          "between the rectangles BA, AP and AB, BP, and not twice the rectangle BP, PA", "twice the rectangle BP, PA",
          "equal to the rectangle AB, BP", "greater than the rectangle AB, BP"],
         "where the square on ST lies against the rectangles BA, AP and AB, BP, contained by the diameter AB through P "
         "and each of its segments (A the end nearer P), and against twice the rectangle BP, PA")
WHERE_C = (["less than twice the square on the radius", "twice the square on the radius",
            "greater than twice the square on the radius"],
           "whether the square on ST is less than, equal to or greater than twice the square on the radius")

R_ = P.rect
SQ = P.sq


def _pol(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))


def _figure(s2, centre=False, h2=None):
    """The given circle, point and square: the square on ST is s2. With `centre` the point P is the centre of the
    circle (the circle is drawn with centre P); `h2` is the trace's further given."""
    s = math.sqrt(s2)
    T0 = (S0[0] + s * math.cos(math.radians(7)), S0[1] + s * math.sin(math.radians(7)))
    if centre:
        g = {"P": pt("P", *O0), "K": pt("K", *_pol(O0, R0, 130.0)), "S": pt("S", *S0), "T": pt("T", *T0)}
        g["k"] = {"circle": ["P", "K"]}
        g["h1"] = ["in", "P", "PK"]
    else:
        g = {"O": pt("O", *O0), "K": pt("K", *_pol(O0, R0, 130.0)), "P": pt("P", *_pol(O0, D0, 20.0)),
             "S": pt("S", *S0), "T": pt("T", *T0)}
        g["k"] = {"circle": ["O", "K"]}
        g["h1"] = ["in", "P", "OK"]
    g.update(segs("ST"))
    if h2 is not None:
        g["h2"] = h2
    return g


# the given square at each place it can take, P not the centre: r the radius, d = OP, so that the rectangle BP, PA
# is r^2 - d^2, the lower limit 2r(r - d) and the upper 2r(r + d)
RECT = R0 * R0 - D0 * D0
LOWER, UPPER = 2 * R0 * (R0 - D0), 2 * R0 * (R0 + D0)


class _Fig:
    """The points every trace with P not the centre draws: the diameter AB through P, and, when asked, the half
    chord PZ at right angles to it with the square on PZ found to be the rectangle BP, PA."""

    def __init__(self, t, where):
        self.t = t
        self.O, self.K, self.P = t.g("O"), t.g("K"), t.g("P")
        self.k = t.g("k")
        t.plan(CENTRE[0], CENTRE[0][0], CENTRE[1],
               "P is not the centre: the diameter through P is the one chord through it that passes through the centre")
        m = t.coords
        u = P.sub(m["P"], m["O"])
        nu = math.hypot(*u)
        self.u, self.d = (u[0] / nu, u[1] / nu), nu
        A0 = P.add_at(m["O"], u, R0)
        B0 = P.add_at(m["O"], u, -R0)
        O, K, Pp, k = self.O, self.K, self.P, self.k
        self.ray = t.produce(O, Pp, "produce OP beyond P")
        self.A = t.step("g.mark", [k, self.ray, O, K, Pp], "mark A where OP produced meets the circle", result=pt("A", *A0))
        self.ray2 = t.produce(Pp, O, "produce PO beyond O")
        self.B = t.step("g.mark", [k, self.ray2, O, K, Pp],
                        "mark B where PO produced meets the circle: AB is the diameter through P, A its end nearer P",
                        result=pt("B", *B0))
        t.plan(WHERE[0], WHERE[0][where], WHERE[1], {
            0: "the square on ST is less than the rectangle BA, AP (given): whether any chord through P serves is to be "
               "examined",
            1: "the square on ST equals the rectangle BA, AP (given): the diameter AB is the chord, the part being PA",
            2: "the square on ST lies between the rectangles BA, AP and AB, BP, and is not twice the rectangle BP, PA: "
               "the chord is found by the square on its part PX, the given square less the square on the half chord "
               "at right angles to AB at P",
            3: "the square on ST is twice the rectangle BP, PA (given): the chord is the one at right angles to AB at P",
            4: "the square on ST equals the rectangle AB, BP (given): the diameter AB is the chord, the part being PB",
            5: "the square on ST is greater than the rectangle AB, BP (given): whether any chord through P serves is to "
               "be examined"}[where])

    def radii(self):
        t = self.t
        self.rA = t.step("def.circle", [self.k, self.O, self.K, self.A], "A is on the circle, so OA equals OK")
        self.rB = t.step("def.circle", [self.k, self.O, self.K, self.B], "B is on the circle, so OB equals OK")

    def half_chord(self):
        """PZ at right angles to AB at P, Z on the circle; the square on PZ is the rectangle BP, PA."""
        t, O, K, Pp, A, B, k = self.t, self.O, self.K, self.P, self.A, self.B, self.k
        m = t.coords
        u = self.u
        hz = math.sqrt(R0 * R0 - self.d * self.d)
        Z0 = (m["P"][0] + hz * u[1], m["P"][1] - hz * u[0])     # on the side c.I11 draws (left of A to B)
        N = free_point(t, "c.I11", [Pp, A, B], "N", "at P draw PN at right angles to AB", avoid=[Z0], past=[Z0])
        jPN = t.step("g.join", [Pp, N], "join PN")
        self.jPN, self.N = jPN, N
        Z = t.step("g.mark", [k, jPN, O, K, Pp, N], "mark Z where PN meets the circle", result=pt("Z", *Z0))
        t.step("g.join", [O, Z], "join OZ")
        rN = pick(N, P.facts_of(N.value)[0])
        a = t.step("fig.same_angle", [N, Pp, A, Z], "Z is on PN: the angle APZ is the angle APN")
        self.rAPZ = t.step("ax.trans", [a, rN], "so the angle APZ is a right angle")
        a = t.step("I.13", [Z, Pp, A, O], "ZP stands on the straight line AO: the angles ZPA and ZPO together equal two right angles")
        a = t.step("ax.subst", [a, self.rAPZ], "the angle ZPA is a right angle", out=ang("A", "P", "Z"))
        self.rOPZ = t.step("ax.cancel", [a], "take a right angle from both: the angle ZPO is a right angle")
        eOA_OB = self.eAB = t.step("ax.trans", [self.rA, self.rB], "OA and OB both equal OK, so the diameter AB is bisected at O")
        ii5 = rectangle_unequal_parts_with_square_between(
            t, B, A, O, Pp, eOA_OB, "AB is bisected at O and cut unequally at P: the rectangle BP, PA with the square on OP "
            "equals the square on OA (II.5)", away=Z)
        q = t.step("I.47", [self.rOPZ], "the triangle OPZ is right-angled at P: the square on OZ equals the squares on OP and PZ")
        self.rZ = t.step("def.circle", [k, O, K, Z], "Z is on the circle, so OZ equals OK")
        e = t.step("ax.trans", [self.rZ, self.rA], "OZ and OA both equal OK")
        e = t.step("lem.sq_of_equal", [e], "so the squares on OZ and OA are equal")
        w = t.step("ax.trans", [q, e], "so the square on OA equals the squares on OP and PZ")
        w = t.step("ax.trans", [w, ii5], "and so the squares on OP, PZ together equal the rectangle BP, PA with the square on OP")
        self.ePZ = t.step("ax.cancel", [w], "take the square on OP from both: the square on PZ equals the rectangle BP, PA")
        self.Z = Z
        return Z

    def chord_at_right_angles(self, name):
        """ZP produced to meet the circle again at `name`: the chord through P at right angles to AB. Returns the end
        and the step concluding the rectangle (name)P, PZ equal to the square on PZ."""
        t, O, K, Pp, Z, k = self.t, self.O, self.K, self.P, self.Z, self.k
        m = t.coords
        Q0 = (2 * m["P"][0] - m["Z"][0], 2 * m["P"][1] - m["Z"][1])
        ray = t.step("g.produce", [self.jPN, self.N, Pp], "produce NP beyond P")
        Q = t.step("g.mark", [k, ray, O, K, self.N, Pp], f"mark {name} where NP produced meets the circle: Z{name} is the "
                   "chord through P at right angles to AB",
                   result=pt(name, *Q0))
        h = perpendicular_from_centre_bisects_chord(
            t, k, O, K, Z, Q, Pp, self.rOPZ,
            reason=f"OP is drawn from the centre at right angles to the chord Z{name}: it bisects it, so PZ equals P{name}")
        Qn = name
        r = rectangles_contained_by_equal_straight_lines_equal(
            t, Q, Pp, Pp, Z, h, None, f"{Qn}P equals PZ: the rectangle {Qn}P, PZ is the rectangle PZ, PZ")
        s = rectangle_contained_by_straight_line_and_itself_is_square_on_it(t, Pp, Z, "the rectangle PZ, PZ is the square on PZ")
        e = t.step("ax.trans", [r, s], f"so the rectangle {Qn}P, PZ is the square on PZ")
        return Q, e


def _sufficient_between():
    """The square between the limits, not twice the rectangle BP, PA: the chord XY found and proved."""
    g = _figure(0.17)
    g["goal"] = [eq([R_("X", "Y", "X", "P")], [SQ("S", "T")])]
    t = Trace(g)
    f = _Fig(t, 2)
    f.radii()
    Z = f.half_chord()
    O, K, Pp, A, B, k = f.O, f.K, f.P, f.A, f.B, f.k
    S, T = t.g("S"), t.g("T")
    m = t.coords
    u = f.u
    s = math.dist(m["S"], m["T"])
    hz = math.dist(m["P"], m["Z"])
    x = math.sqrt(s * s - hz * hz)          # PW: the square on it is the given square less the square on PZ
    # ZW equal to ST, W on OP produced beyond A
    J = t.tool("c.I2", [Z, S, T], "J", "at Z place ZJ equal to ST")
    eZJ = pick(J, P.facts_of(J.value)[0])
    cZ = t.step("g.circle", [Z, J], "with centre Z and distance ZJ describe a circle")
    W0 = P.add_at(m["P"], u, x)
    W = t.step("g.mark", [cZ, f.ray, Z, J, O, Pp], "mark W where the circle meets OP produced beyond A", result=pt("W", *W0),
               free="the circle meets the straight line AB on each side of P: the point on the side of A is taken, and the "
                    "one on the side of B serves the same way")
    eZW = t.step("def.circle", [cZ, Z, J, W], "W is on the circle with centre Z through J, so ZW equals ZJ")
    eZW = t.step("ax.trans", [eZW, eZJ], "and ZJ equals ST: ZW equals ST")
    t.step("g.join", [Z, W], "join ZW")
    a = t.step("fig.same_angle", [A, Pp, Z, W], "W is on PA produced: the angle ZPW is the angle ZPA")
    rZPW = t.step("ax.trans", [a, f.rAPZ], "so the angle ZPW is a right angle")
    # PX equal to PW, X on the circle
    cP = t.step("g.circle", [Pp, W], "with centre P and distance PW describe a circle")
    d_ = f.d
    aa = (R0 * R0 - x * x - d_ * d_) / (2 * d_)          # along OP produced from P
    hX = math.sqrt(x * x - aa * aa)
    X0 = (m["P"][0] + aa * u[0] - hX * u[1], m["P"][1] + aa * u[1] + hX * u[0])
    X = t.step("g.mark", [cP, k, Pp, W, O, K], "mark X where the two circles meet", result=pt("X", *X0),
               free="either of the two points where the circles meet, one on each side of AB: the same argument")
    eX = t.step("def.circle", [cP, Pp, W, X], "X is on the circle with centre P through W, so PX equals PW")
    rayX = t.produce(X, Pp, "join XP and produce it beyond P")
    v = P.sub(m["P"], m["X"])
    nv = math.hypot(*v)
    v = (v[0] / nv, v[1] / nv)
    w0 = P.sub(m["P"], m["O"])
    bb = P.dot(w0, v)
    tt = -bb + math.sqrt(bb * bb - (P.dot(w0, w0) - R0 * R0))
    Y = t.step("g.mark", [k, rayX, O, K, X, Pp], "mark Y where XP produced meets the circle: XY is the chord",
               result=pt("Y", *P.add_at(m["P"], v, tt)))
    eR = chords_cutting_within_circle_contain_equal_rectangles(
        t, k, O, K, X, Y, A, B, Pp, "the chords XY and AB cut one another at P within the circle: the rectangle XP, PY "
        "equals the rectangle AP, PB (III.35)", diameter=1)
    m3 = rectangle_whole_and_part(t, Y, Pp, X, "XY is cut at P: the rectangle YX, XP equals the rectangle YP, PX with "
                                  "the square on PX (II.3)", away=O)
    w = t.step("ax.subst", [m3, eR], "the rectangle YP, PX is the rectangle AP, PB", out=R_("X", "P", "P", "Y"))
    w = t.step("ax.subst", [w, f.ePZ], "and the rectangle AP, PB is the square on PZ", out=R_("A", "P", "P", "B"))
    e = t.step("lem.sq_of_equal", [eX], "PX equals PW, so the squares on them are equal")
    w = t.step("ax.subst", [w, e], "put the square on PW for the square on PX", out=SQ("P", "X"))
    qZ = t.step("I.47", [rZPW], "the triangle ZPW is right-angled at P: the square on ZW equals the squares on ZP and PW")
    w = t.step("ax.subst", [w, qZ], "the squares on PZ, PW together are the square on ZW",
               result=eq([R_("X", "Y", "X", "P")], [SQ("Z", "W")]))
    e = t.step("lem.sq_of_equal", [eZW], "ZW equals ST, so the squares on them are equal")
    t.step("ax.subst", [w, e], "so the rectangle YX, XP equals the square on ST: XY is the chord sought", out=SQ("Z", "W"))
    return g, t


def _sufficient_twice():
    """The square twice the rectangle BP, PA (given): the chord at right angles to AB at P."""
    h2 = eq([SQ("S", "T")], [R_("B", "P", "P", "A"), R_("B", "P", "P", "A")])
    g = _figure(2 * RECT, h2=h2)
    t = Trace(g)
    t.goal = [eq([R_("Q", "Z", "Z", "P")], [SQ("S", "T")])]
    f = _Fig(t, 3)
    f.radii()
    f.half_chord()
    Q, eQ = f.chord_at_right_angles("Q")
    Pp, Z, O = f.P, f.Z, f.O
    m3 = rectangle_whole_and_part(t, Q, Pp, Z, "QZ is cut at P: the rectangle QZ, ZP equals the rectangle QP, PZ with "
                                  "the square on PZ (II.3)", away=O)
    w = t.step("ax.subst", [m3, eQ], "the rectangle QP, PZ is the square on PZ: the rectangle QZ, ZP is twice the "
               "square on PZ", out=R_("Q", "P", "P", "Z"))
    d = t.step("ax.doubles", [f.ePZ], "the square on PZ equals the rectangle BP, PA: so twice the one equals twice the other")
    w = t.step("ax.trans", [w, d], "so the rectangle QZ, ZP is twice the rectangle BP, PA")
    t.step("ax.trans", [w, t.g("h2")], "which is the square on ST: QZ is the chord sought, the part being PZ")
    return g, t


def _sufficient_limit(upper):
    """The square equal to a limit (given): the diameter AB, the part PA at the lower limit and PB at the upper."""
    lim = R_("A", "B", "B", "P") if upper else R_("A", "B", "A", "P")
    h2 = eq([SQ("S", "T")], [lim])
    g = _figure(UPPER if upper else LOWER, h2=h2)
    t = Trace(g)
    t.goal = [eq([lim], [SQ("S", "T")])]
    _Fig(t, 4 if upper else 1)
    t.step("g.state", [t.g("h2")],
           "the diameter AB passes through P, and the rectangle " + ("AB, BP" if upper else "BA, AP") + " is the square on ST "
           "(given): AB is the chord sought, the part being " + ("PB" if upper else "PA"))
    return g, t


def _impossible(upper):
    """The square below the lower limit, or above the upper (given): no chord through P serves. Every chord through
    P is examined: the diameter AB (its end A or B), the chord at right angles to AB at P (its end Z; its end Q is
    the same by the letters Z, Q swapped, the figure being symmetric about AB) and any other chord XY (its end X, any
    point of the circle but these four)."""
    lim = R_("A", "B", "B", "P") if upper else R_("A", "B", "A", "P")
    h2 = gt([SQ("S", "T")], [lim]) if upper else gt([lim], [SQ("S", "T")])
    g = _figure(0.30 if upper else 0.07, h2=h2)
    t = Trace(g)
    f = _Fig(t, 5 if upper else 0)
    f.radii()
    Z = f.half_chord()
    O, K, Pp, A, B, k = f.O, f.K, f.P, f.A, f.B, f.k
    h = t.g("h2")
    # the limits as squares: the rectangle BA, AP is the squares on PA, PZ; the rectangle AB, BP the squares on PB, PZ
    Lw = rectangle_whole_and_part(t, B, Pp, A, "BA is cut at P: the rectangle BA, AP equals the rectangle BP, PA with "
                                  "the square on PA (II.3)", away=Z)
    Lw = t.step("ax.subst", [Lw, f.ePZ], "and the rectangle BP, PA is the square on PZ", out=R_("A", "P", "P", "B"))
    Up = rectangle_whole_and_part(t, A, Pp, B, "AB is cut at P: the rectangle AB, BP equals the rectangle AP, PB with "
                                  "the square on PB (II.3)", away=Z)
    Up = t.step("ax.subst", [Up, f.ePZ], "and the rectangle AP, PB is the square on PZ", out=R_("A", "P", "P", "B"))
    c = t.step("ax.common", [Pp, Z], "PZ is PZ")
    cZ = t.step("lem.sq_of_equal", [c], "so the square on PZ is the square on PZ")
    m = t.coords
    if upper:
        sOB = t.step("fig.seg_sum", [Pp, O, B], "O is on PB: PB is PO and OB together")
    else:
        sOA = t.step("fig.seg_sum", [O, Pp, A], "P is on OA: OA is OP and PA together")

    def against_limit(E, ineq, F, name):
        """E an end of a chord through P, `ineq` PE greater than PA (or PB greater than PE), F the rectangle of the
        chord and the part PE as the squares on PE, PZ: that rectangle against the limit, and so against the square."""
        e = E.value["pt"]
        if upper:
            s = greater_line_has_greater_square(t, ineq, f"PB is greater than P{e}, so the square on PB is greater than the "
                                                f"square on P{e}")
            s = t.step("ax.add_unequal", [s, cZ], f"add the square on PZ to both: the squares on PB, PZ together are "
                       f"greater than the squares on P{e}, PZ together")
            s = t.step("ax.subst", [s, Up], "the squares on PB, PZ are the rectangle AB, BP",
                       result=gt([R_("A", "B", "B", "P")], [SQ("P", e), SQ("P", "Z")]))
            s = t.step("ax.subst", [s, F], f"and the squares on P{e}, PZ are the rectangle {name}",
                       result=gt([R_("A", "B", "B", "P")], [F_rect[e]]))
            return t.step("ax.trans_unequal", [h, s], f"the square on ST is greater than the rectangle AB, BP, which is "
                          f"greater than the rectangle {name}: the rectangle {name} is not the square")
        s = greater_line_has_greater_square(t, ineq, f"P{e} is greater than PA, so the square on P{e} is greater than the "
                                            f"square on PA")
        s = t.step("ax.add_unequal", [s, cZ], f"add the square on PZ to both: the squares on P{e}, PZ together are "
                   f"greater than the squares on PA, PZ together")
        s = t.step("ax.subst", [s, F], f"the squares on P{e}, PZ are the rectangle {name}",
                   result=gt([F_rect[e]], [SQ("A", "P"), SQ("P", "Z")]))
        s = t.step("ax.subst", [s, Lw], "and the squares on PA, PZ are the rectangle BA, AP",
                   result=gt([F_rect[e]], [R_("A", "B", "A", "P")]))
        return t.step("ax.trans_unequal", [s, h], f"the rectangle {name} is greater than the rectangle BA, AP, which is "
                      f"greater than the square on ST: the rectangle {name} is not the square")

    def by_I20(E):
        """PE greater than PA (or PB greater than PE), E a point of the circle off the straight line AB."""
        e = E.value["pt"]
        rE = t.step("def.circle", [k, O, K, E], f"{e} is on the circle, so O{e} equals OK")
        if upper:
            i = t.step("I.20", [Pp, O, E], f"in the triangle PO{e} the sides PO, O{e} together are greater than P{e}")
            x = t.step("ax.trans", [rE, f.rB], f"O{e} and OB both equal OK")
            i = t.step("ax.subst", [i, x], f"O{e} equals OB", out=seg("O", e))
            return t.step("ax.subst", [i, sOB], f"so PB is greater than P{e}", result=gt([seg("B", "P")], [seg("P", e)]))
        i = t.step("I.20", [O, Pp, E], f"in the triangle OP{e} the sides OP, P{e} together are greater than O{e}")
        x = t.step("ax.trans", [rE, f.rA], f"O{e} and OA both equal OK")
        i = t.step("ax.subst", [i, x], f"O{e} equals OA", out=seg("O", e))
        i = t.step("ax.subst", [i, sOA], f"so OP, P{e} together are greater than OP, PA together", out=seg("O", "A"))
        return t.step("ax.cancel", [i], f"take OP from both: P{e} is greater than PA")

    F_rect = {"A": R_("A", "B", "A", "P"), "B": R_("A", "B", "B", "P"), "Z": R_("Q", "Z", "Z", "P"),
              "X": R_("X", "Y", "X", "P")}
    out = []
    # the diameter: its end at the limit the square is beyond is the given; its other end
    w1 = t.step("ax.whole_part_seg", [B, O, Pp], "O is between B and P: BP is greater than BO")
    w1 = t.step("ax.subst", [w1, f.eAB], "BO equals AO: BP is greater than AO", out=seg("B", "O"))
    w2 = t.step("ax.whole_part_seg", [A, Pp, O], "P is between A and O: AO is greater than AP")
    iBA = t.step("ax.trans_unequal", [w1, w2], "so PB is greater than PA")
    if upper:
        out.append(against_limit(A, iBA, Lw, "BA, AP"))
    else:
        out.append(against_limit(B, iBA, Up, "AB, BP"))
    # the chord at right angles to AB at P
    Q, eQ = f.chord_at_right_angles("Q")
    sp = rectangle_whole_and_part(t, Q, Pp, Z, "QZ is cut at P: the rectangle QZ, ZP equals the rectangle QP, PZ with "
                                  "the square on PZ (II.3)", away=O)
    FZ = t.step("ax.subst", [sp, eQ], "the rectangle QP, PZ is the square on PZ: the rectangle QZ, ZP is the squares on "
                "PZ, PZ", out=R_("Q", "P", "P", "Z"))
    out.append(against_limit(Z, by_I20(Z), FZ, "QZ, ZP"))
    # any other chord XY through P
    th = math.degrees(math.atan2(f.u[1], f.u[0])) + 125.0
    X0 = _pol(m["O"], R0, th)
    X = t.step("g.point", [k, O, K], "take any point X of the circle other than A, B, Z and Q", result=pt("X", *X0),
               free="any point of the circle but the ends of the diameter through P and of the chord at right angles to "
                    "it at P: the same argument")
    rayX = t.produce(X, Pp, "join XP and produce it beyond P")
    m = t.coords
    v = P.sub(m["P"], m["X"])
    nv = math.hypot(*v)
    v = (v[0] / nv, v[1] / nv)
    w0 = P.sub(m["P"], m["O"])
    bb = P.dot(w0, v)
    tt = -bb + math.sqrt(bb * bb - (P.dot(w0, w0) - R0 * R0))
    Y = t.step("g.mark", [k, rayX, O, K, X, Pp], "mark Y where XP produced meets the circle: XY is a chord through P",
               result=pt("Y", *P.add_at(m["P"], v, tt)))
    eR = chords_cutting_within_circle_contain_equal_rectangles(
        t, k, O, K, X, Y, A, B, Pp, "the chords XY and AB cut one another at P within the circle: the rectangle XP, PY "
        "equals the rectangle AP, PB (III.35)", diameter=1)
    sp = rectangle_whole_and_part(t, Y, Pp, X, "XY is cut at P: the rectangle YX, XP equals the rectangle YP, PX with "
                                  "the square on PX (II.3)", away=O)
    FX = t.step("ax.subst", [sp, eR], "the rectangle YP, PX is the rectangle AP, PB", out=R_("X", "P", "P", "Y"))
    FX = t.step("ax.subst", [FX, f.ePZ], "and the rectangle AP, PB is the square on PZ: the rectangle YX, XP is the "
                "squares on PX, PZ", out=R_("A", "P", "P", "B"))
    out.append(against_limit(X, by_I20(X), FX, "YX, XP"))
    t.step("g.state", [h] + out,
           "so for every chord through P and either of its parts the rectangle of the chord and the part is "
           + ("less" if upper else "greater") + " than the square on ST (the rectangle ZQ, QP is the rectangle QZ, ZP, "
           "QP being equal to PZ, and X is any point of the circle but A, B, Z and Q): no chord through P serves")
    t.goal = [h.value] + [x.value for x in out]
    return g, t


def _centre(where):
    """P the centre (given): every chord through P is a diameter, and its rectangle with either part is twice the
    square on the radius. `where`: 0 the square less than that, 1 equal to it, 2 greater."""
    twice = [SQ("P", "K"), SQ("P", "K")]
    h2 = [gt(twice, [SQ("S", "T")]), eq([SQ("S", "T")], twice), gt([SQ("S", "T")], twice)][where]
    g = _figure([0.10, 2 * R0 * R0, 0.26][where], centre=True, h2=h2)
    t = Trace(g)
    Pp, K, k = t.g("P"), t.g("K"), t.g("k")
    t.plan(CENTRE[0], CENTRE[0][1], CENTRE[1],
           "P is the centre of the circle (given): every chord through P is a diameter")
    t.plan(WHERE_C[0], WHERE_C[0][where], WHERE_C[1], [
        "the square on ST is less than twice the square on the radius (given): whether any chord through P serves is "
        "to be examined",
        "the square on ST is twice the square on the radius (given): every chord through P is to be examined",
        "the square on ST is greater than twice the square on the radius (given): whether any chord through P serves is "
        "to be examined"][where])
    m = t.coords
    X0 = _pol(m["P"], R0, 35.0)
    X = t.step("g.point", [k, Pp, K], "take any point X of the circle", result=pt("X", *X0),
               free="any point of the circle: the same argument")
    rayX = t.produce(X, Pp, "join XP and produce it beyond P")
    Y = t.step("g.mark", [k, rayX, Pp, K, X, Pp], "mark Y where XP produced meets the circle: XY is a chord through P, "
               "a diameter", result=pt("Y", 2 * m["P"][0] - X0[0], 2 * m["P"][1] - X0[1]))
    rX = t.step("def.circle", [k, Pp, K, X], "X is on the circle, so PX equals PK")
    rY = t.step("def.circle", [k, Pp, K, Y], "Y is on the circle, so PY equals PK")
    eYX = t.step("ax.trans", [rY, rX], "PY and PX both equal PK")
    sp = rectangle_whole_and_part(t, Y, Pp, X, "XY is cut at P: the rectangle YX, XP equals the rectangle YP, PX with "
                                  "the square on PX (II.3)", away=K)
    r = rectangles_contained_by_equal_straight_lines_equal(t, Y, Pp, Pp, X, eYX, None,
                                                           "YP equals PX: the rectangle YP, PX is the rectangle PX, PX")
    s = rectangle_contained_by_straight_line_and_itself_is_square_on_it(t, Pp, X, "the rectangle PX, PX is the square on PX")
    e = t.step("ax.trans", [r, s], "so the rectangle YP, PX is the square on PX")
    w = t.step("ax.subst", [sp, e], "the rectangle YX, XP is twice the square on PX", out=R_("X", "P", "P", "Y"))
    e = t.step("lem.sq_of_equal", [rX], "PX equals PK, so the squares on them are equal")
    w = t.step("ax.subst", [w, e], "put the square on PK for the square on PX", out=SQ("P", "X"))
    w = t.step("ax.subst", [w, e], "and again: the rectangle YX, XP is twice the square on the radius PK", out=SQ("P", "X"))
    h = t.g("h2")
    rect = R_("X", "Y", "X", "P")
    if where == 1:
        last = t.step("ax.trans", [w, h], "which is the square on ST: XY is a chord sought, and so is every chord through P")
    elif where == 0:
        last = t.step("ax.subst", [h, w], "twice the square on PK is the rectangle YX, XP: the rectangle is greater than "
                      "the square on ST, for every chord through P, and no chord serves", result=gt([rect], [SQ("S", "T")]))
    else:
        last = t.step("ax.subst", [h, w], "twice the square on PK is the rectangle YX, XP: the rectangle is less than the "
                      "square on ST, for every chord through P, and no chord serves", result=gt([SQ("S", "T")], [rect]))
    t.goal = [last.value] if where != 1 else [eq([rect], [SQ("S", "T")])]
    return g, t


def solve():
    g, t1 = _sufficient_between()
    out = [("chord_by_the_square_on_its_part", t1)]
    out.append(("chord_at_right_angles_to_the_diameter", _sufficient_twice()[1]))
    out.append(("diameter_at_the_lower_limit", _sufficient_limit(False)[1]))
    out.append(("diameter_at_the_upper_limit", _sufficient_limit(True)[1]))
    out.append(("no_chord_below_the_lower_limit", _impossible(False)[1]))
    out.append(("no_chord_above_the_upper_limit", _impossible(True)[1]))
    out.append(("centre_square_twice_the_square_on_the_radius", _centre(1)[1]))
    out.append(("centre_square_less_no_chord", _centre(0)[1]))
    out.append(("centre_square_greater_no_chord", _centre(2)[1]))
    return g, out
