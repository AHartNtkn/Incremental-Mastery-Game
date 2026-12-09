KIND = "relation"


def _tangent_meet(c, r, a1, a2):
    """Where the tangents at the angles a1, a2 (degrees) of the circle (centre c, radius r) meet."""
    h = math.radians((a2 - a1) / 2)
    m = math.radians((a1 + a2) / 2)
    d = r / math.cos(h)
    return (c[0] + d * math.cos(m), c[1] + d * math.sin(m))


def _necessary():
    # the four-sided figure ABCD with the circle (centre O, drawn through K) inscribed in it, touching AB, BC, CD,
    # DA at P, Q, T, S
    O0, r = (0.50, 0.50), 0.24
    ap, aq, ar, as_ = 250.0, 342.0, 92.0, 172.0
    pol = lambda d: (O0[0] + r * math.cos(math.radians(d)), O0[1] + r * math.sin(math.radians(d)))
    k = {"circle": ["O", "K"]}
    g = {"O": pt("O", *O0), "K": pt("K", *pol(30.0)),
         "A": pt("A", *_tangent_meet(O0, r, as_, ap)), "B": pt("B", *_tangent_meet(O0, r, ap, aq + 0.0)),
         "C": pt("C", *_tangent_meet(O0, r, aq, ar + 360.0)), "D": pt("D", *_tangent_meet(O0, r, ar, as_)),
         "P": dict(pt("P", *pol(ap)), on=[k]), "Q": dict(pt("Q", *pol(aq)), on=[k]),
         "T": dict(pt("T", *pol(ar)), on=[k]), "S": dict(pt("S", *pol(as_)), on=[k])}
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(k=k, l1=P.line_fact("A", "P", "B"), l2=P.line_fact("B", "Q", "C"), l3=P.line_fact("C", "T", "D"),
             l4=P.line_fact("D", "S", "A"),
             h1=["touch", "OK", "PA"], h2=["touch", "OK", "QB"], h3=["touch", "OK", "TC"], h4=["touch", "OK", "SD"],
             goal=eq([seg("A", "B"), seg("C", "D")], [seg("B", "C"), seg("D", "A")]))
    t, (O, K, A, B, C, D, Pp, Q, Rr, S) = setup(g, *"OKABCDPQTS")
    R_ = {"O": O, "K": K, "A": A, "B": B, "C": C, "D": D, "P": Pp, "Q": Q, "T": Rr, "S": S}
    kk = t.g("k")
    rad = {}
    for x in "PQTS":
        rad[x] = t.step("def.circle", [kk, O, K, R_[x]], f"{x} is on the circle with centre O through K, so O{x} equals OK")
    # the radius to each point of contact is at right angles to the side there
    right = {}
    for x, u, v in (("P", "A", "B"), ("Q", "B", "C"), ("T", "C", "D"), ("S", "D", "A")):
        right[(x, u)] = tangent_at_right_angles_to_radius(t, kk, O, K, R_[x], R_[u], R_[u], t.g({"P": "h1", "Q": "h2", "T": "h3", "S": "h4"}[x]),
                                         f"{u}{v} touches the circle at {x}: O{x} is at right angles to {u}{v}", radius=rad[x])
        right[(x, v)] = _right_transfer(t, R_, x, u, "O", v, "O", right[(x, u)])
    # the two tangents from each corner are equal
    tang = {}
    for c_, x, y in (("A", "P", "S"), ("B", "P", "Q"), ("C", "Q", "T"), ("D", "T", "S")):
        t.step("g.join", [O, R_[c_]], f"join O{c_}")
        e = t.step("ax.trans", [rad[x], rad[y]], f"O{x} and O{y} both equal OK, so they are equal")
        tang[c_] = right_triangles_hypotenuse_and_side(t, right[(x, c_)], right[(y, c_)], None, e,
                                      f"the triangles O{x}{c_}, O{y}{c_} are right-angled at {x} and {y}, with the hypotenuse O{c_} common and O{x} equal to O{y}: so {c_}{x} equals {c_}{y}, the two tangents from {c_}")
    # add up the sides
    s1 = t.step("fig.seg_sum", [A, Pp, B], "P is on AB: AB is AP and PB together")
    s2 = t.step("fig.seg_sum", [C, Rr, D], "T is on CD: CD is CT and TD together")
    s3 = t.step("ax.add", [s1, s2], "so AB and CD together are AP, PB, CT, TD together",
                result=eq([seg("A", "B"), seg("C", "D")], [seg("A", "P"), seg("P", "B"), seg("C", "T"), seg("T", "D")]))
    s4 = t.step("ax.subst", [s3, tang["A"]], "AP equals AS", out=seg("A", "P"))
    s5 = t.step("ax.subst", [s4, tang["B"]], "BP equals BQ", out=seg("B", "P"))
    s6 = t.step("ax.subst", [s5, tang["C"]], "CT equals CQ", out=seg("C", "T"))
    s7 = t.step("ax.subst", [s6, tang["D"]], "DT equals DS: so AB and CD together are AS, BQ, CQ, DS together", out=seg("D", "T"))
    s8 = t.step("fig.seg_sum", [B, Q, C], "Q is on BC: BC is BQ and QC together")
    s9 = t.step("ax.subst", [s7, s8], "BQ and QC together are BC", result=eq([seg("A", "B"), seg("C", "D")], [seg("A", "S"), seg("B", "C"), seg("D", "S")]))
    s10 = t.step("fig.seg_sum", [D, S, A], "S is on DA: DA is DS and SA together")
    t.step("ax.subst", [s9, s10], "and DS and SA together are DA: so AB and CD together equal BC and DA together", result=eq([seg("A", "B"), seg("C", "D")], [seg("B", "C"), seg("D", "A")]))
    return g, t


# ---------------------------------------------------------------- the condition suffices

def _quad(A0, B0, C0, D0, extra=None):
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0)}
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=eq([seg("A", "B"), seg("C", "D")], [seg("B", "C"), seg("D", "A")]))
    if extra:
        g.update(extra)
    return g


CASE = (["AB equals AD", "AB is greater than AD"],
        "whether the sides AB, AD about the angle A are equal; if they are not, the figure is lettered so that AB is the greater")


def _same_arms(t, e, V, M, old, new):
    """e states two angles at V with the arm VM equal; for each (old, new) pair, new is on the ray from V through
    old: the angle with the arm V-new for the one with V-old."""
    v, m_ = V.value["pt"], M.value["pt"]
    for o, n in zip(old, new):
        if o == n:
            continue
        x = t.step("fig.same_angle", [t.points[o], V, M, t.points[n]], f"{n} is on {v}{o}, so the angle {m_}{v}{o} is the angle {m_}{v}{n}")
        e = t.step("ax.subst", [e, x], f"put the angle {m_}{v}{n} for the angle {m_}{v}{o}", out=ang(o, v, m_))
    return e


def _right_at(t, F, M, v):
    """The foot F of the perpendicular from M (c.I12): the angle M F v, v on the side, is a right angle (written
    once for each foot and end)."""
    have = t.__dict__.setdefault("_s3_rights", {})
    key = (F.value["pt"], v)
    if key not in have:
        have[key] = _right_at_new(t, F, M, v)
    return have[key]


def _right_at_new(t, F, M, v):
    f = P.facts_of(F.value)[0]
    a = next(x for x in P.eq_sides_of(f) if x != ["R"])[0]
    x0, fn, z0 = P.letters(a)
    y0 = z0 if x0 == M.value["pt"] else x0
    return _right_transfer(t, t.points, fn, y0, M.value["pt"], v, M.value["pt"], pick(F, f))


def _touching(t, M, at, names, pts):
    """M joined to A, B, C makes equal angles with the two sides at each of A, B, C (at: corner -> the step
    stating it, with the corner's two side-ends as the arms, in the order (end, other end) of `pts`). Draws the
    perpendiculars from M on AB, BC, CD, DA (feet named `names`), shows them equal (I.26), describes the circle
    with centre M through the first foot and shows that it touches each side at its foot."""
    m_ = M.value["pt"]
    R_ = t.points
    sides = (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"))
    feet = {}
    for (x, y), n in zip(sides, names):
        feet[(x, y)] = t.tool("c.I12", [M, R_[x], R_[y]], n, f"from {m_} draw {m_}{n} perpendicular to {x}{y}")
        t.step("g.join", [M, feet[(x, y)]], f"join {m_}{n}")
    P_, Q_, T_, S_ = names
    eqs = {}
    for v, (s1, f1), (s2, f2) in (("A", (("A", "B"), P_), (("D", "A"), S_)), ("B", (("A", "B"), P_), (("B", "C"), Q_)),
                                   ("C", (("B", "C"), Q_), (("C", "D"), T_))):
        o1, o2 = pts[v]
        a = _same_arms(t, at[v], R_[v], M, (o1, o2), (f1, f2))
        r1, r2 = _right_at(t, feet[s1], M, v), _right_at(t, feet[s2], M, v)
        r = t.step("ax.trans", [r1, r2], f"the angles {m_}{f1}{v} and {m_}{f2}{v} are right angles, so they are equal")
        c = t.step("ax.common", [M, R_[v]], f"{m_}{v} is common to the triangles {m_}{v}{f1} and {m_}{v}{f2}")
        k = t.step("I.26", [a, r, c, M, R_[v], R_[f1], M, R_[v], R_[f2]],
                   f"two angles of the triangle {m_}{v}{f1} equal two angles of {m_}{v}{f2} each to each, and the side {m_}{v}, opposite the right angles, is common: {m_}{f1} equals {m_}{f2}")
        eqs[v] = pick(k, eq([seg(m_, f1)], [seg(m_, f2)]))
    eT = t.step("ax.trans", [eqs["B"], eqs["C"]], f"{m_}{P_} equals {m_}{Q_}, which equals {m_}{T_}: so {m_}{P_} equals {m_}{T_}")
    k = t.step("g.circle", [M, R_[P_]], f"with centre {m_} and distance {m_}{P_} describe a circle")
    on, rad = {}, {}
    for f_, e in ((Q_, eqs["B"]), (T_, eT), (S_, eqs["A"])):
        rad[f_] = e
        on[f_] = t.step("def.circle", [k, M, R_[P_], R_[f_], e], f"{m_}{f_} equals {m_}{P_}, the radius: so {f_} is on the circle")
    goal = []
    last = None
    for ((x, y), f_), u in zip(zip(sides, names), "BCDA"):
        rT = _right_at(t, feet[(x, y)], M, u)
        last = line_at_right_angles_to_radius_at_its_end_touches(t, k, M, R_[P_], R_[f_], R_[u], t.segs[x + y] if (x + y) in t.segs else t.segs[y + x],
                                                                 rT, u, 0.5, to_radius=rad.get(f_), on_T=on.get(f_),
                                                                 reason=f"{x}{y} is at right angles to the radius {m_}{f_} at its end {f_}: it touches the circle at {f_}")
        goal.append(last.value)
    return goal


def _converse_unequal():
    O0, r = (0.50, 0.50), 0.20
    ap, aq, at_, as_ = 248.0, 356.0, 97.0, 163.0
    A0, B0 = _tangent_meet(O0, r, as_, ap), _tangent_meet(O0, r, ap, aq)
    C0, D0 = _tangent_meet(O0, r, aq, at_ + 360.0), _tangent_meet(O0, r, at_, as_)
    g = _quad(A0, B0, C0, D0, {"h2": gt([seg("A", "B")], [seg("A", "D")])})
    t, (A, B, C, D) = setup(g, *"ABCD")
    t.plan(CASE[0], CASE[0][1], CASE[1], "AB is greater than AD")
    E = t.tool("c.I3.on", [B, A, A, D, t.g("h2")], "E", "from AB cut off AE equal to AD")
    eE = pick(E, P.facts_of(E.value)[0])
    s = t.step("fig.seg_sum", [A, E, B], "E is on AB: AB is AE and EB together")
    s = t.step("ax.subst", [t.g("h1"), s], "so AE, EB and CD together equal BC and DA together", out=seg("A", "B"))
    s = t.step("ax.subst", [s, eE], "AE equals AD", out=seg("A", "E"))
    s = t.step("ax.cancel", [s], "take AD from both: EB and CD together equal BC")
    w = t.step("ax.whole_part_sum", [s], "so BC is greater than CD, the whole than its part")
    w = pick(w, gt([seg("B", "C")], [seg("C", "D")]))
    F = t.tool("c.I3.on", [B, C, C, D, w], "F", "from CB cut off CF equal to CD")
    eF = pick(F, P.facts_of(F.value)[0])
    s2 = t.step("fig.seg_sum", [C, F, B], "F is on CB: CB is CF and FB together")
    s2 = t.step("ax.trans", [s, s2], "so EB and CD together equal CF and FB together")
    s2 = t.step("ax.subst", [s2, eF], "CF equals CD", out=seg("C", "F"))
    eB = t.step("ax.cancel", [s2], "take CD from both: BE equals BF")
    for x, y in (("D", "E"), ("E", "F"), ("F", "D")):
        t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    k, M, about, on = circle_described_about_triangle(t, D, E, F, "describe a circle about the triangle DEF: its centre is equally distant from D, E and F")
    m_ = M.value["pt"]
    eDE = t.step("def.circle", [k, M, D, E, on["E"]], f"E is on the circle with centre {m_} through D: {m_}E equals {m_}D")
    eDF = t.step("def.circle", [k, M, D, F, on["F"]], f"F is on the circle with centre {m_} through D: {m_}F equals {m_}D")
    eEF = t.step("ax.trans", [eDE, eDF], f"so {m_}E equals {m_}F")
    for x in "ABC":
        t.step("g.join", [M, t.points[x]], f"join {m_}{x}")
    at = {}
    at["A"] = t.step("I.8", [eE, t.step("ax.common", [A, M], f"A{m_} is common to the triangles A{m_}E and A{m_}D"), eDE],
                     f"EA, A{m_} equal DA, A{m_} each to each, and the base E{m_} equals the base D{m_}: so the angle EA{m_} equals the angle DA{m_}")
    at["B"] = t.step("I.8", [eB, t.step("ax.common", [B, M], f"B{m_} is common to the triangles B{m_}E and B{m_}F"), eEF],
                     f"EB, B{m_} equal FB, B{m_} each to each, and the base E{m_} equals the base F{m_}: so the angle EB{m_} equals the angle FB{m_}")
    at["C"] = t.step("I.8", [eF, t.step("ax.common", [C, M], f"C{m_} is common to the triangles C{m_}F and C{m_}D"), eDF],
                     f"FC, C{m_} equal DC, C{m_} each to each, and the base F{m_} equals the base D{m_}: so the angle FC{m_} equals the angle DC{m_}")
    goal = _touching(t, M, at, list(trace_fresh(t, 4, prefer="PQTS")), {"A": ("E", "D"), "B": ("E", "F"), "C": ("F", "D")})
    t.goal = goal
    return t


def _converse_equal():
    A0, C0, B0 = (0.18, 0.50), (0.84, 0.57), (0.50, 0.21)
    u = P.sub(C0, A0)
    s_ = P.dot(P.sub(B0, A0), u) / P.dot(u, u)
    foot = (A0[0] + s_ * u[0], A0[1] + s_ * u[1])
    D0 = (2 * foot[0] - B0[0], 2 * foot[1] - B0[1])
    g = _quad(A0, B0, C0, D0, {"h2": eq([seg("A", "B")], [seg("A", "D")])})
    t, (A, B, C, D) = setup(g, *"ABCD")
    t.plan(CASE[0], CASE[0][0], CASE[1], "AB equals AD")
    s = t.step("ax.subst", [t.g("h1"), t.g("h2")], "AB equals AD: so AD and CD together equal BC and DA together", out=seg("A", "B"))
    eC = t.step("ax.cancel", [s], "take AD from both: CD equals CB")
    t.step("g.join", [A, C], "join AC")
    cAC = t.step("ax.common", [A, C], "AC is common to the triangles ABC and ADC")
    aA = t.step("I.8", [t.g("h2"), cAC, eC], "BA, AC equal DA, AC each to each, and the base BC equals the base DC: so the angle BAC equals the angle DAC")
    aC = t.step("I.8", [eC, cAC, t.g("h2")], "BC, CA equal DC, CA each to each, and the base AB equals the base AD: so the angle BCA equals the angle DCA")
    m = t.coords
    g0 = P.WANT["c.I9"]([A.value, B.value, C.value], "G")[0]
    hit = _line_meet(m["B"], g0, m["A"], m["C"])[0]
    G = free_point(t, "c.I9", [A, B, C], "G", "bisect the angle ABC by the straight line BG", avoid=[hit])
    M = line_meet(t, B, G, A, C, "M")
    at = {}
    xA = t.step("fig.same_angle", [C, A, B, M], "M is on AC, so the angle BAC is the angle BAM")
    xD = t.step("fig.same_angle", [C, A, D, M], "and the angle DAC is the angle DAM")
    e = t.step("ax.subst", [aA, xA], "so the angle BAM equals the angle DAC", out=ang("B", "A", "C"))
    at["A"] = t.step("ax.subst", [e, xD], "and so equals the angle DAM", out=ang("D", "A", "C"))
    xB = t.step("fig.same_angle", [A, C, B, M], "M is on CA, so the angle BCA is the angle BCM")
    xD2 = t.step("fig.same_angle", [A, C, D, M], "and the angle DCA is the angle DCM")
    e = t.step("ax.subst", [aC, xB], "so the angle BCM equals the angle DCA", out=ang("B", "C", "A"))
    at["C"] = t.step("ax.subst", [e, xD2], "and so equals the angle DCM", out=ang("D", "C", "A"))
    bG = pick(G, eq([ang("A", "B", "G")], [ang("G", "B", "C")]))
    x1 = t.step("fig.same_angle", [G, B, A, M], "M is on BG, so the angle ABG is the angle ABM")
    x2 = t.step("fig.same_angle", [G, B, C, M], "and the angle GBC is the angle MBC")
    e = t.step("ax.subst", [bG, x1], "so the angle ABM equals the angle GBC", out=ang("A", "B", "G"))
    at["B"] = t.step("ax.subst", [e, x2], "and so equals the angle MBC", out=ang("G", "B", "C"))
    t.goal = _touching(t, M, at, list(trace_fresh(t, 4, prefer="PQTS")), {"A": ("B", "D"), "B": ("A", "C"), "C": ("B", "D")})
    return t


def solve():
    g, t = _necessary()
    return g, [("tangents_from_the_corners", t), ("the_condition_suffices_unequal_sides", _converse_unequal()),
               ("the_condition_suffices_equal_sides", _converse_equal())]
