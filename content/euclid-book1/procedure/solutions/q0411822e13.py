KIND = "relation"

# The regular pentagon ABCDE: its sides equal and its angles equal. Two of its diagonals, AC and BD, cut at H;
# every two diagonals that cut are so lettered, and the pentagon's figure is fixed by its data, so one figure
# serves. Each diagonal is cut at H as in II.11: the rectangle AC, CH equals the square on AH, and the rectangle
# BD, BH the square on DH. The diagonals from A trisect the angle there (each part equal to the angle BAC), so the
# angle ABC is three times BAC; hence HB equals HC, AH equals AB and DH equals DC (I.6). For each diagonal the
# perpendicular from the third vertex of its isosceles triangle bisects it (I.26), and II.5 and II.3 (each
# proved from Book I as a lemma) with I.47 twice give the rectangle.


def _pentagon():
    o, r, th = (0.5, 0.5), 0.36, math.radians(11)
    at = [(o[0] + r * math.cos(th - 2 * math.pi * k / 5), o[1] + r * math.sin(th - 2 * math.pi * k / 5)) for k in range(5)]
    g = {n: pt(n, *x) for n, x in zip("ABCDE", at)}
    g.update(segs("AB", "BC", "CD", "DE", "EA"))
    sides = ["AB", "BC", "CD", "DE", "EA"]
    for i in range(4):
        g[f"h{i + 1}"] = eq([seg(*sides[i])], [seg(*sides[i + 1])])
    angs = [("E", "A", "B"), ("A", "B", "C"), ("B", "C", "D"), ("C", "D", "E"), ("D", "E", "A")]
    for i in range(4):
        g[f"h{i + 5}"] = eq([ang(*angs[i])], [ang(*angs[i + 1])])
    g["goal"] = [eq([P.rect("A", "C", "C", "H")], [P.sq("A", "H")]), eq([P.rect("B", "D", "B", "H")], [P.sq("D", "H")])]
    return g


def _given(t, x, y):
    """The given equality of the sides or angles x and y of the pentagon, by the given chain AB = BC = CD = DE = EA
    and EAB = ABC = BCD = CDE = DEA (Axiom 1)."""
    chain = [t.g(f"h{i}") for i in (range(1, 5) if x.startswith("s:") else range(5, 9))]
    order = [seg(*x) for x in ("AB", "BC", "CD", "DE", "EA")] if x.startswith("s:") else \
        [ang(*x) for x in ("EAB", "ABC", "BCD", "CDE", "DEA")]
    i, j = sorted((order.index(x), order.index(y)))
    ref = chain[i]
    for k in range(i + 1, j):
        ref = t.step("ax.trans", [ref, chain[k]], f"so {_say(order[i])} equals {_say(order[k + 1])}")
    return ref


def _say(term):
    return ("the angle " if term.startswith("a:") else "") + term[2:]


def _rectangle(t, R, a, b, c, h, ab_bc, base, hb_hc, ab_ah, away):
    """The diagonal ac of the pentagon, cut at h, is the base of the isosceles triangle abc (ab_bc: ab equals bc;
    base: the angles bac, bca at its base equal); hb equals hc (hb_hc) and ab equals ah (ab_ah). Concludes that the
    rectangle ac, ch equals the square on ah, and returns that step."""
    A, B, C, H = (R[k] for k in (a, b, c, h))
    sq = P.sq
    # the perpendicular from b on ac bisects it
    nn = fresh_names(t, 1)[0]
    N = t.tool("c.I12", [B, A, C], nn, f"from {b} draw {b}{nn} perpendicular to {a}{c}")
    R[nn] = N
    rN = pick(N, P.facts_of(N.value)[0])
    g1 = t.step("fig.same_angle", [C, A, B, N], f"{nn} is on {a}{c}: the angle {b}{a}{nn} is the angle {b}{a}{c}")
    g2 = t.step("fig.same_angle", [A, C, B, N], f"{nn} is on {c}{a}: the angle {b}{c}{nn} is the angle {b}{c}{a}")
    g3 = t.step("ax.trans", [t.step("ax.trans", [g1, base], f"so the angle {b}{a}{nn} equals the angle {b}{c}{a}"), g2],
                f"which is the angle {b}{c}{nn}")
    at_a = ang(b, nn, a) in P.facts_of(rN.value)[0][1] + P.facts_of(rN.value)[0][2]
    rN2 = t.step("I.13", [B, N, A, C], f"{b}{nn} stands on {a}{c}: the angles {b}{nn}{a}, {b}{nn}{c} together equal two right angles")
    rN2 = t.step("ax.subst", [rN2, rN], f"the angle {b}{nn}{a if at_a else c} is a right angle", out=ang(b, nn, a if at_a else c))
    rN2 = t.step("ax.cancel", [rN2], f"take a right angle from each: the angle {b}{nn}{c if at_a else a} is a right angle too")
    rBoth = t.step("ax.trans", [rN, rN2], f"the angles {b}{nn}{a}, {b}{nn}{c} are equal, each a right angle")
    k3 = t.step("I.26", [g3, rBoth, ab_bc, B, A, N, B, C, N],
                f"the triangles {b}{a}{nn}, {b}{c}{nn} have two angles equal and the sides {b}{a}, {b}{c} opposite the right angles equal: they are equal in every respect")
    half = pick(k3, eq([seg(a, nn)], [seg(c, nn)]))
    # II.5: the square on the half is the rectangle on the unequal parts with the square between
    w1 = rectangle_unequal_parts_with_square_between(
        t, A, C, N, H, half,
        f"{a}{c} is cut equally at {nn} and unequally at {h}: the rectangle {a}{h}, {h}{c} with the square on {nn}{h} equals the square on {nn}{c}")
    rC = rN2 if at_a else rN
    q1 = t.step("I.47", [rC], f"the triangle {b}{nn}{c} is right-angled at {nn}: the square on {b}{c} equals the squares on {b}{nn}, {nn}{c}")
    rH = t.step("ax.trans", [t.step("fig.same_angle", [C, N, B, H], f"{h} is on {nn}{c}: the angle {b}{nn}{h} is the angle {b}{nn}{c}"), rC],
                f"so the angle {b}{nn}{h} is a right angle")
    q2 = t.step("I.47", [rH], f"the triangle {b}{nn}{h} is right-angled at {nn}: the square on {b}{h} equals the squares on {b}{nn}, {nn}{h}")
    q3 = t.step("ax.subst", [q1, w1], f"put the rectangle {a}{h}, {h}{c} with the square on {nn}{h} for the square on {nn}{c}", out=sq(nn, c))
    q4 = t.step("ax.subst", [q3, q2], f"put the square on {b}{h} for the squares on {b}{nn}, {nn}{h}: the square on {b}{c} is the square on {b}{h} with the rectangle {a}{h}, {h}{c}",
                out=sq(b, nn))
    q5 = t.step("ax.subst", [q4, t.step("lem.sq_of_equal", [hb_hc], f"{h}{b} equals {h}{c}, so the squares on them are equal")],
                f"the square on {h}{b} equals the square on {h}{c}", out=sq(b, h))
    # II.3: the rectangle on the whole and the part is the rectangle on the parts with the square on the part
    w2 = rectangle_whole_and_part(t, A, H, C, f"{a}{c} is cut at {h}: the rectangle {a}{c}, {c}{h} equals the rectangle {a}{h}, {h}{c} with the square on {h}{c}",
                                  away=R[away])
    q6 = t.step("ax.trans", [q5, w2], f"so the square on {b}{c} equals the rectangle {a}{c}, {c}{h}")
    q7 = t.step("ax.trans", [t.step("lem.sq_of_equal", [ab_bc], f"{a}{b} equals {b}{c}, so the squares on them are equal"), q6],
                f"so the square on {a}{b} equals the rectangle {a}{c}, {c}{h}")
    return t.step("ax.subst", [q7, t.step("lem.sq_of_equal", [ab_ah], f"{a}{b} equals {a}{h}, so the squares on them are equal")],
                  f"and {a}{h} equals {a}{b}: the rectangle {a}{c}, {c}{h} equals the square on {a}{h}; {a}{c} is cut at {h} as in II.11",
                  out=sq(a, b))


def solve():
    g = _pentagon()
    t, pts_ = setup(g, *"ABCDE")
    R = dict(zip("ABCDE", pts_))
    A, B, C, D, E = pts_
    jAC = t.step("g.join", [A, C], "join the diagonal AC")
    jBD = t.step("g.join", [B, D], "join the diagonal BD")
    m = t.coords
    at = _line_meet(m["A"], m["C"], m["B"], m["D"])[0]
    H = R["H"] = t.step("g.mark", [jAC, jBD, A, C, B, D], "mark H where the diagonals AC, BD cut", result=pt("H", *at))
    x = ang("B", "A", "C")
    # the angles at the base of the isosceles triangle ABC
    e1 = t.step("I.5", [t.g("h1")], "AB equals BC, so the angles BAC, BCA at the base are equal")
    # the triangles ABC, BCD and ABC, AED are equal (I.4)
    eABC_BCD = _given(t, ang("A", "B", "C"), ang("B", "C", "D"))
    k1 = t.step("I.4", [t.g("h1"), t.g("h2"), eABC_BCD],
                "AB, BC equal BC, CD and contain equal angles: the triangles ABC, BCD are equal in every respect")
    eCBD = pick(k1, eq([x], [ang("C", "B", "D")]))
    k2 = t.step("I.4", [_given(t, seg("A", "B"), seg("E", "A")), _given(t, seg("B", "C"), seg("D", "E")), _given(t, ang("A", "B", "C"), ang("D", "E", "A"))],
                "AB, BC equal AE, ED and contain equal angles: the triangles ABC, AED are equal in every respect")
    eAC_AD = pick(k2, eq([seg("A", "C")], [seg("A", "D")]))
    eDAE = pick(k2, eq([x], [ang("D", "A", "E")]))
    # the angle CAD is the angle BAC: the angles of the triangles ABC and ACD, and the angles at C and at A
    t.step("g.join", [A, D], "join AD")
    e2 = t.step("I.5", [eAC_AD], "AC equals AD, so the angles ACD, ADC are equal")
    s1 = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together equal two right angles")
    s1 = t.step("ax.subst", [s1, e1], "the angle BCA equals the angle BAC", out=ang("B", "C", "A"))
    s2 = t.step("I.32.sum", [A, C, D], "the three angles of the triangle ACD together equal two right angles")
    s2 = t.step("ax.subst", [s2, e2], "the angle ADC equals the angle ACD", out=ang("A", "D", "C"))
    s3 = t.step("ax.trans", [s2, s1], "so the angles CAD, ACD, ACD together equal the angles BAC, BAC, ABC")
    s4 = t.step("fig.ang_sum", [B, C, D, A], "CA lies within the angle BCD: it is the angles BCA, ACD together")
    s4 = t.step("ax.subst", [s4, e1], "the angle BCA equals the angle BAC", out=ang("B", "C", "A"))
    s4 = t.step("ax.subst", [s4, eABC_BCD], "the angle BCD equals the angle ABC: the angle ABC is the angles BAC, ACD together",
                out=ang("B", "C", "D"))
    s5 = t.step("ax.doubles", [s4], "doubles of equals are equal: twice the angle ABC is twice the angles BAC, ACD")
    s6 = t.step("ax.add", [s3, t.step("ax.add", [t.step("ax.common", [B, A, C], "the angle BAC is common"),
                                                  t.step("ax.common", [B, A, C], "the angle BAC is common")],
                                                 "twice the angle BAC is common", result=eq([x, x], [x, x]))],
                "add twice the angle BAC to each", result=eq([ang("C", "A", "D"), ang("A", "C", "D"), ang("A", "C", "D"), x, x], [x, x, x, x, ang("A", "B", "C")]))
    s7 = t.step("ax.subst", [s6, s5], "put twice the angle ABC for twice the angles BAC, ACD", out=ang("A", "C", "D"))
    s8 = t.step("ax.cancel", [s7], "take the angle ABC from each: the angles CAD, ABC together are four times the angle BAC")
    s9 = t.step("fig.ang_sum", [E, A, B, C], "AC lies within the angle EAB: it is the angles EAC, CAB together")
    s10 = t.step("fig.ang_sum", [E, A, C, D], "AD lies within the angle EAC: it is the angles EAD, DAC together")
    s11 = t.step("ax.subst", [s9, s10], "so the angle EAB is the angles EAD, DAC, CAB together", out=ang("E", "A", "C"))
    s11 = t.step("ax.subst", [s11, eDAE], "the angle DAE equals the angle BAC", out=ang("D", "A", "E"))
    s11 = t.step("ax.subst", [s11, _given(t, ang("E", "A", "B"), ang("A", "B", "C"))],
                 "the angle EAB equals the angle ABC: the angle ABC is twice the angle BAC with the angle CAD", out=ang("E", "A", "B"))
    s12 = t.step("ax.subst", [s8, s11], "put twice the angle BAC with the angle CAD for the angle ABC", out=ang("A", "B", "C"))
    s13 = t.step("ax.cancel", [s12], "take twice the angle BAC from each: twice the angle CAD is twice the angle BAC")
    eCAD = t.step("ax.halves", [s13], "halves of equals are equal: the angle CAD equals the angle BAC")
    s14 = t.step("ax.subst", [s11, eCAD], "so the angle ABC is three times the angle BAC", out=ang("C", "A", "D"))
    # HB equals HC: the angles HBC, HCB are each the angle BAC
    f1 = t.step("fig.same_angle", [D, B, C, H], "H is on BD: the angle CBH is the angle CBD")
    f2 = t.step("fig.same_angle", [A, C, B, H], "H is on CA: the angle BCH is the angle BCA")
    eHBC_x = t.step("ax.trans", [f1, eCBD], "so the angle CBH equals the angle BAC")
    eHCB_x = t.step("ax.trans", [f2, e1], "and the angle BCH equals the angle BAC")
    eHBC = t.step("ax.trans", [eHBC_x, eHCB_x], "so the angles HBC, HCB are equal")
    eHB_HC = t.step("I.6", [eHBC], "so HB equals HC")
    # AH equals AB: the angles ABH, AHB are each twice the angle BAC
    y1 = t.step("fig.ang_sum", [A, B, C, H], "BH lies within the angle ABC: it is the angles ABH, HBC together")
    y1 = t.step("ax.subst", [y1, eHBC_x], "so the angle ABC is the angle ABH with the angle BAC", out=ang("H", "B", "C"))
    y3 = t.step("ax.trans", [y1, s14], "so the angle ABH with the angle BAC is three times the angle BAC")
    y3 = t.step("ax.cancel", [y3], "take the angle BAC from each: the angle ABH is twice the angle BAC")
    z1 = t.step("I.32.ext", [B, C, H, A], "CH of the triangle BCH is produced to A: the exterior angle BHA equals the angles HBC, BCH together")
    z1 = t.step("ax.subst", [z1, eHBC_x], "the angle HBC equals the angle BAC", out=ang("H", "B", "C"))
    z1 = t.step("ax.subst", [z1, eHCB_x], "and the angle BCH equals the angle BAC: the angle BHA is twice the angle BAC", out=ang("B", "C", "H"))
    z3 = t.step("ax.trans", [y3, z1], "so the angles ABH, AHB are equal")
    eAB_AH = t.step("I.6", [z3], "so AB equals AH")
    # DH equals DC: the angles DHC, DCH are each twice the angle BAC
    u1 = t.step("I.32.ext", [C, B, H, D], "BH of the triangle CBH is produced to D: the exterior angle CHD equals the angles HCB, CBH together")
    u1 = t.step("ax.subst", [u1, eHBC_x], "the angle CBH equals the angle BAC", out=ang("C", "B", "H"))
    u1 = t.step("ax.subst", [u1, eHCB_x], "and the angle HCB equals the angle BAC: the angle CHD is twice the angle BAC", out=ang("B", "C", "H"))
    v1 = t.step("fig.ang_sum", [D, C, B, H], "CH lies within the angle DCB: it is the angles DCH, HCB together")
    v1 = t.step("ax.subst", [v1, eHCB_x], "so the angle DCB is the angle DCH with the angle BAC", out=ang("B", "C", "H"))
    v1 = t.step("ax.subst", [v1, eABC_BCD], "the angle DCB equals the angle ABC", out=ang("B", "C", "D"))
    v2 = t.step("ax.trans", [v1, s14], "so the angle DCH with the angle BAC is three times the angle BAC")
    v2 = t.step("ax.cancel", [v2], "take the angle BAC from each: the angle DCH is twice the angle BAC")
    v3 = t.step("ax.trans", [v2, u1], "so the angles DCH, DHC are equal")
    eDC_DH = t.step("I.6", [v3], "so DC equals DH")
    # AC is cut at H as in II.11
    _rectangle(t, R, "A", "B", "C", "H", t.g("h1"), e1, eHB_HC, eAB_AH, "B")
    # BD likewise: CBD is the isosceles triangle on it
    e3 = t.step("I.5", [t.g("h2")], "BC equals CD, so the angles CBD, CDB at the base are equal")
    _rectangle(t, R, "D", "C", "B", "H", t.g("h2"), e3, eHB_HC, eDC_DH, "C")
    return g, [("isosceles_triangles_and_II5", t)]
