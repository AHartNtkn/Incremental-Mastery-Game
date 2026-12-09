KIND = "relation"

# How the other straight line lies to AC decides the steps. A, B, C are on one side of it, so it is parallel to AC
# or meets AC produced beyond A or beyond C. Where it meets AC not at right angles, the steps are the same on
# either side (the lemma letters the nearer end itself); at right angles, the three feet fall at one point.
CASE = (["meets AC produced, not at right angles", "parallel to AC", "at right angles to AC produced beyond A",
         "at right angles to AC produced beyond C"],
        "how the other straight line lies to AC: parallel to it, or meeting it produced, at right angles or not")


def _figure(hA, hC, angle=9.0):
    """A, B, C at heights hA, hC above the straight line DF (turned by `angle` degrees), with 3AB = BC."""
    th = math.radians(angle)
    u, n = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    o = (0.08, 0.12)
    at = lambda s, h: (o[0] + s * u[0] + h * n[0], o[1] + s * u[1] + h * n[1])
    sA, sC = 0.12, 0.8
    sB, hB = sA + (sC - sA) / 4, hA + (hC - hA) / 4        # three times AB equal to BC
    g = {"A": pt("A", *at(sA, hA)), "B": pt("B", *at(sB, hB)), "C": pt("C", *at(sC, hC)),
         "D": pt("D", *at(sA, 0)), "E": pt("E", *at(sB, 0)), "F": pt("F", *at(sC, 0))}
    g.update(segs("AC", "AD", "BE", "CF", "DF"))
    g.update(l1=P.line_fact("A", "B", "C"), l2=P.line_fact("D", "E", "F"),
             h1=eq([seg("A", "B")] * 3, [seg("B", "C")]),
             h2=eq([ang("A", "D", "E")], ["R"]), h3=eq([ang("B", "E", "D")], ["R"]), h4=eq([ang("C", "F", "D")], ["R"]),
             goal=eq([seg("B", "E")] * 4, [seg("A", "D")] * 3 + [seg("C", "F")]))
    return g


def _meets():
    """The straight line meets AC produced (here beyond A), not at right angles."""
    g = _figure(0.13, 0.52)
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    t.plan(CASE[0], CASE[0][0], CASE[1], "AC is not parallel to DF: produced, they meet, here beyond A; D, E, F are apart, "
           "so not at right angles")
    # the middle point M of AC: BM equal to AB cut off from BC
    w = t.step("ax.whole_part_sum", [t.g("h1")], "BC is made up of three straight lines each equal to AB, so it is greater than AB")
    M = t.tool("c.I3.on", [C, B, A, B, pick(w, gt([seg("B", "C")], [seg("A", "B")]))], "M", "from BC cut off BM equal to AB")
    eBM = pick(M, P.facts_of(M.value)[0])
    s1 = t.step("fig.seg_sum", [B, M, C], "M is on BC: BC is BM, MC together")
    s2 = t.step("ax.trans", [t.g("h1"), s1], "so three times AB equals BM, MC together")
    s3 = t.step("ax.subst", [s2, eBM], "BM equals AB: so three times AB equals AB, MC together", out=seg("B", "M"))
    s4 = t.step("ax.cancel", [s3], "take AB from both: twice AB equals MC")
    s5 = t.step("fig.seg_sum", [A, B, M], "B is on AM: AM is AB, BM together")
    s6 = t.step("ax.subst", [s5, eBM], "BM equals AB: AM is twice AB", out=seg("B", "M"))
    eAM = t.step("ax.trans", [s6, s4], "so AM equals MC: M is the middle point of AC, and B the middle point of AM")
    K = t.tool("c.I12", [M, D, F], "K", "from M let fall MK perpendicular to DF")
    t.step("g.join", [M, K], "draw MK")
    rK = pick(K, P.facts_of(K.value)[0])
    one = perpendiculars_from_ends_together_twice_perpendicular_from_middle(
        t, A, M, B, D, K, E, t.g("h2"), rK, t.g("h3"), eBM,
        "B is the middle point of AM: the perpendiculars AD, MK together are double the perpendicular BE")
    two = perpendiculars_from_ends_together_twice_perpendicular_from_middle(
        t, A, C, M, D, F, K, t.g("h2"), t.g("h4"), rK, eAM,
        "M is the middle point of AC: the perpendiculars AD, CF together are double the perpendicular MK")
    d = t.step("ax.doubles", [one], "doubles of equals are equal: twice AD and twice MK together equal four times BE")
    t.step("ax.subst", [d, two], "twice MK equals AD, CF together: so four times BE equals three times AD and CF together",
           out=seg("K", "M"))
    return g, t


def _parallel():
    """The straight line is parallel to AC (stated: the boundary): the three perpendiculars are equal."""
    g = _figure(0.3, 0.3)
    g["h5"] = P.par("AC", "DF")
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    t.plan(CASE[0], CASE[0][1], CASE[1], "AC is parallel to DF")
    # AD, BE are parallel, and so are BE, CF
    a1 = t.step("ax.add", [t.g("h2"), t.g("h3")], "the interior angles ADE, DEB together make two right angles", side=["R", "R"])
    p1 = t.step("I.28", [a1, D, A, E, B, D, E], "so AD is parallel to BE")
    b1 = t.step("I.13", [B, E, D, F], "BE stands on DF: the angles BED, BEF together equal two right angles")
    b2 = t.step("ax.subst", [b1, t.g("h3")], "the angle BED is a right angle", out=ang("B", "E", "D"))
    b3 = t.step("ax.cancel", [b2], "take one right angle from both: the angle BEF is a right angle")
    b4 = t.step("fig.same_angle", [D, F, C, E], "E is on FD, on the same side of F as D: the angle CFE is the angle CFD")
    b5 = t.step("ax.trans", [b4, t.g("h4")], "so the angle CFE is a right angle")
    b6 = t.step("ax.add", [b3, b5], "the interior angles BEF, EFC together make two right angles", side=["R", "R"])
    p2 = t.step("I.28", [b6, E, B, F, C, E, F], "so BE is parallel to CF")
    # ADEB and BEFC are parallelograms
    q1 = t.step("fig.par_on_line", [t.g("h5"), A, C, B], "B is on AC, so AB is parallel to DF")
    q2 = t.step("fig.par_on_line", [q1, D, F, E], "E is on DF, so DE is parallel to AB")
    g1 = t.step("def.parallelogram_from", [A, D, E, B, p1, q2], "AD is parallel to BE and AB to DE: ADEB is a parallelogram")
    h1 = t.step("I.34", [g1], "the opposite sides AD, BE of the parallelogram ADEB are equal")
    q3 = t.step("fig.par_on_line", [t.g("h5"), C, A, B], "B is on CA, so CB is parallel to DF")
    q4 = t.step("fig.par_on_line", [q3, F, D, E], "E is on FD, so FE is parallel to CB")
    g2 = t.step("def.parallelogram_from", [B, E, F, C, p2, q4], "BE is parallel to CF and BC to EF: BEFC is a parallelogram")
    h2 = t.step("I.34", [g2], "the opposite sides BE, CF of the parallelogram BEFC are equal")
    eA = pick(h1, eq([seg("A", "D")], [seg("B", "E")]))
    eC = pick(h2, eq([seg("B", "E")], [seg("C", "F")]))
    s1 = t.step("ax.add", [eA, eA], "AD equals BE, so twice AD equals twice BE",
                result=eq([seg("A", "D")] * 2, [seg("B", "E")] * 2))
    s2 = t.step("ax.add", [s1, eA], "and three times AD equals three times BE",
                result=eq([seg("A", "D")] * 3, [seg("B", "E")] * 3))
    t.step("ax.add", [s2, eC], "CF equals BE: so three times AD and CF together equal four times BE",
           result=eq([seg("B", "E")] * 4, [seg("A", "D")] * 3 + [seg("C", "F")]))
    return t


def _right(beyond_a):
    """The straight line is at right angles to AC produced (stated: the boundary), meeting it at D, beyond A or
    beyond C: the perpendiculars from A, B, C all fall on AC produced, at D, and are AD, BD, CD."""
    th = math.radians(20)
    u, n = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    o = (0.15, 0.1)
    at = lambda s: (o[0] + s * u[0], o[1] + s * u[1])
    sA, sB = (0.2, 0.32) if beyond_a else (0.0, 0.12)
    sC = sA + 4 * (sB - sA)                                 # three times AB equal to BC
    sD = 0.0 if beyond_a else sC + 0.2
    D0 = at(sD)
    g = {"A": pt("A", *at(sA)), "B": pt("B", *at(sB)), "C": pt("C", *at(sC)), "D": pt("D", *D0),
         "G": pt("G", D0[0] + 0.3 * n[0], D0[1] + 0.3 * n[1])}
    order = ("D", "A", "B", "C") if beyond_a else ("A", "B", "C", "D")
    g.update(segs(order[0] + order[3], "DG"))
    g.update(l1=["line", "".join(order)],
             h1=eq([seg("A", "B")] * 3, [seg("B", "C")]),
             h2=eq([ang("A", "D", "G")], ["R"]), h3=eq([ang("B", "D", "G")], ["R"]), h4=eq([ang("C", "D", "G")], ["R"]),
             goal=eq([seg("B", "D")] * 4, [seg("A", "D")] * 3 + [seg("C", "D")]))
    t, (A, B, C, D, G) = setup(g, *"ABCDG")
    if beyond_a:
        t.plan(CASE[0], CASE[0][2], CASE[1], "DG is at right angles to AC produced beyond A, at D: the perpendiculars "
               "from A, B, C are AD, BD, CD")
        s1 = t.step("fig.seg_sum", [D, A, B], "A is on DB: DB is DA, AB together")
        s2 = t.step("fig.seg_sum", [D, B, C], "B is on DC: DC is DB, BC together")
        s3 = t.step("ax.subst", [s2, t.g("h1")], "BC is three times AB: so DC is DB and three times AB together",
                    out=seg("B", "C"))
        d2 = t.step("ax.add", [s1, s1], "twice DB is twice DA and twice AB together",
                    result=eq([seg("B", "D")] * 2, [seg("A", "D")] * 2 + [seg("A", "B")] * 2))
        d3 = t.step("ax.add", [d2, s1], "three times DB is three times DA and three times AB together",
                    result=eq([seg("B", "D")] * 3, [seg("A", "D")] * 3 + [seg("A", "B")] * 3))
        c = t.step("ax.common", [B, D], "DB is equal to itself")
        d4 = t.step("ax.add", [d3, c], "add DB to both: four times DB is three times DA, DB and three times AB together",
                    result=eq([seg("B", "D")] * 4, [seg("A", "D")] * 3 + [seg("A", "B")] * 3 + [seg("B", "D")]))
        t.step("ax.subst", [d4, s3], "DB and three times AB together are DC: so four times BD equals three times AD and CD "
               "together", result=g["goal"])
    else:
        t.plan(CASE[0], CASE[0][3], CASE[1], "DG is at right angles to AC produced beyond C, at D: the perpendiculars "
               "from A, B, C are AD, BD, CD")
        s1 = t.step("fig.seg_sum", [A, B, D], "B is on AD: AD is AB, BD together")
        s2 = t.step("fig.seg_sum", [B, C, D], "C is on BD: BD is BC, CD together")
        s3 = t.step("ax.subst", [s2, t.g("h1")], "BC is three times AB: so BD is three times AB and CD together",
                    out=seg("B", "C"))
        d2 = t.step("ax.add", [s1, s1], "twice AD is twice AB and twice BD together",
                    result=eq([seg("A", "D")] * 2, [seg("A", "B")] * 2 + [seg("B", "D")] * 2))
        d3 = t.step("ax.add", [d2, s1], "three times AD is three times AB and three times BD together",
                    result=eq([seg("A", "D")] * 3, [seg("A", "B")] * 3 + [seg("B", "D")] * 3))
        c = t.step("ax.common", [C, D], "CD is equal to itself")
        d4 = t.step("ax.add", [d3, c], "add CD to both: three times AD and CD together are three times AB, CD and three "
                    "times BD together",
                    result=eq([seg("A", "D")] * 3 + [seg("C", "D")],
                              [seg("A", "B")] * 3 + [seg("C", "D")] + [seg("B", "D")] * 3))
        t.step("ax.subst", [d4, s3], "three times AB and CD together are BD: so three times AD and CD together equal four "
               "times BD", result=g["goal"])
    t.goal = g["goal"]
    return t


def solve():
    g, meets = _meets()
    return g, [("middle_points", meets), ("parallel_line", _parallel()),
               ("right_angles_beyond_A", _right(True)), ("right_angles_beyond_C", _right(False))]
