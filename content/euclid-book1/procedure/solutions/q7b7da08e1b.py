KIND = "relation"


def solve():
    # the parallelogram ABCD described about the circle with centre O: its sides AB, BC, CD, DA touch the circle at
    # E, F, G, H (IV Def. 4: each side touches the circle). Drawn as the rhombus it must be, at a general angle.
    s, th, turn = 0.5, math.radians(63), 11
    A0, B0 = (0.0, 0.0), (s, 0.0)
    D0 = (s * math.cos(th), s * math.sin(th))
    C0 = (B0[0] + D0[0], D0[1])
    O0 = ((A0[0] + C0[0]) / 2, (A0[1] + C0[1]) / 2)
    ft = lambda p, a, b: P._foot(p, a, b)
    pts = [("A", A0), ("B", B0), ("C", C0), ("D", D0), ("O", O0),
           ("E", ft(O0, A0, B0)), ("F", ft(O0, B0, C0)), ("G", ft(O0, C0, D0)), ("H", ft(O0, D0, A0))]
    g = place(pts, turn)
    k = {"circle": ["O", "E"]}
    for n in "FGH":
        g[n] = dict(g[n], on=[k])
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(k=k, l1=P.line_fact("A", "E", "B"), l2=P.line_fact("B", "F", "C"), l3=P.line_fact("C", "G", "D"),
             l4=P.line_fact("D", "H", "A"), h1=["pg", "ABCD"],
             h2=["touch", "OE", "EA"], h3=["touch", "OE", "FB"], h4=["touch", "OE", "GC"], h5=["touch", "OE", "HD"],
             goal=[["rh", "ABCD"], P.norm(["line", "AOC"]), P.norm(["line", "BOD"])])
    t, refs = setup(g, *"ABCDOEFGH")
    R = dict(zip("ABCDOEFGH", refs))
    kk = t.g("k")
    for n in "EFGH":
        t.step("g.join", [R["O"], R[n]], f"join O{n}")
    rad = {n: t.step("def.circle", [kk, R["O"], R["E"], R[n]], f"{n} is on the circle with centre O through E, so O{n} equals OE")
           for n in "FGH"}
    # each side is at right angles to the radius to its point of contact
    right = {}
    for T, U, h in (("E", "A", "h2"), ("F", "B", "h3"), ("G", "C", "h4"), ("H", "D", "h5")):
        right[T + U] = tangent_at_right_angles_to_radius(
            t, kk, R["O"], R["E"], R[T], R[U], R[U], t.g(h),
            f"{T}{U} touches the circle at {T}: the radius O{T} is at right angles to it", radius=rad.get(T))
    for T, U, W, h in (("E", "A", "B", "h2"), ("F", "B", "C", "h3"), ("G", "C", "D", "h4"), ("H", "D", "A", "h5")):
        right[T + W] = tangent_at_right_angles_to_radius(
            t, kk, R["O"], R["E"], R[T], R[U], R[W], t.g(h),
            f"{T}{W} is part of the same touching side: O{T} is at right angles to it", radius=rad.get(T))
    # the two tangents from each corner are equal, and equally inclined to the straight line to the centre
    eFG = t.step("ax.trans", [rad["F"], rad["G"]], "OF and OG both equal OE, so OF equals OG")
    eGH = t.step("ax.trans", [rad["G"], rad["H"]], "OG and OH both equal OE, so OG equals OH")
    tan, bis = {}, {}
    for V, T1, T2, e12 in (("A", "E", "H", rad["H"]), ("B", "E", "F", rad["F"]), ("C", "F", "G", eFG), ("D", "G", "H", eGH)):
        tan[V], bis[V] = right_triangles_on_common_hypotenuse_make_equal_angles_with_it(
            t, R["O"], R[V], R[T1], R[T2], right[T1 + V], right[T2 + V], e12,
            f"{V}{T1}, {V}{T2} touch the circle at {T1}, {T2}: they are equal and make equal angles with {V}O")
    # ---- a rhombus: the opposite sides together are equal
    w = {}
    for X, T, Y in (("A", "E", "B"), ("B", "F", "C"), ("C", "G", "D"), ("D", "H", "A")):
        w[X + Y] = t.step("fig.seg_sum", [R[X], R[T], R[Y]], f"{T} is on {X}{Y}: {X}{Y} is {X}{T} and {T}{Y} together")
    q1 = t.step("ax.add", [w["AB"], w["CD"]], "AB and CD together are AE, EB, CG, GD together",
                result=eq([seg("A", "B"), seg("C", "D")], [seg("A", "E"), seg("E", "B"), seg("C", "G"), seg("G", "D")]))
    q1 = t.step("ax.subst", [q1, tan["A"]], "put AH for its equal AE", out=seg("A", "E"))
    q1 = t.step("ax.subst", [q1, tan["B"]], "BF for its equal BE", out=seg("B", "E"))
    q1 = t.step("ax.subst", [q1, tan["C"]], "CF for its equal CG", out=seg("C", "G"))
    q1 = t.step("ax.subst", [q1, tan["D"]], "and DH for its equal DG: AB, CD together are AH, BF, CF, DH together", out=seg("D", "G"))
    q2 = t.step("ax.add", [w["DA"], w["BC"]], "AD and BC together are DH, HA, BF, FC together",
                result=eq([seg("A", "D"), seg("B", "C")], [seg("D", "H"), seg("H", "A"), seg("B", "F"), seg("F", "C")]))
    q = t.step("ax.trans", [q1, q2], "so AB, CD together equal AD, BC together")
    o = t.step("I.34", [t.g("h1")], "the opposite sides and angles of the parallelogram ABCD are equal")
    oAB, oAD = pick(o, eq([seg("A", "B")], [seg("C", "D")])), pick(o, eq([seg("A", "D")], [seg("B", "C")]))
    q = t.step("ax.subst", [q, oAB], "put AB for its equal CD", out=seg("C", "D"))
    q = t.step("ax.subst", [q, oAD], "and AD for its equal BC: twice AB equals twice AD", out=seg("B", "C"))
    eAD = t.step("ax.halves", [q], "halves of equals are equal: AB equals AD")
    t.step("def.rhombus_from", [R["A"], R["B"], R["C"], R["D"], eAD, oAB, oAD],
           "AB equals AD, and the opposite sides CD, BC equal them: all four sides are equal, so ABCD is a rhombus")
    # ---- the diagonals pass through the centre: each corner's angle is bisected by the straight line to O
    half = {}
    for V, X, T1, Y, T2 in (("A", "B", "E", "D", "H"), ("B", "A", "E", "C", "F"), ("C", "B", "F", "D", "G"), ("D", "C", "G", "A", "H")):
        a1 = t.step("fig.same_angle", [R[X], R[V], R["O"], R[T1]], f"{T1} is on {V}{X}: the angle O{V}{T1} is the angle O{V}{X}")
        a2 = t.step("fig.same_angle", [R[Y], R[V], R["O"], R[T2]], f"{T2} is on {V}{Y}: the angle O{V}{T2} is the angle O{V}{Y}")
        a3 = t.step("ax.trans", [a1, bis[V]], f"so the angle O{V}{X} equals the angle O{V}{T2}")
        half[V] = t.step("ax.trans", [a3, a2], f"which is the angle O{V}{Y}: {V}O bisects the angle {X}{V}{Y}")
    whole = {}
    for X, V, Y in (("D", "A", "B"), ("A", "B", "C"), ("B", "C", "D"), ("C", "D", "A")):
        whole[V] = t.step("fig.ang_sum", [R[X], R[V], R[Y], R["O"]], f"O is within the angle {X}{V}{Y}: it is the angles {X}{V}O, O{V}{Y} together")
    dbl = {}
    for V, X in (("A", "B"), ("B", "A"), ("C", "B"), ("D", "A")):
        # the whole angle at V is twice its part O V X
        other = [n for n in "ABCD" if n not in (V, X) and n != {"A": "C", "B": "D", "C": "A", "D": "B"}[V]][0]
        dbl[V] = t.step("ax.subst", [whole[V], half[V]], f"put the angle O{V}{X} for its equal O{V}{other}: the angle at {V} is twice the angle O{V}{X}",
                        out=ang("O", V, other))
    pDA = pick(o, eq([ang("D", "A", "B")], [ang("B", "C", "D")]))
    pAB = pick(o, eq([ang("A", "B", "C")], [ang("C", "D", "A")]))
    hAC = t.step("ax.halves", [t.step("ax.subst", [t.step("ax.trans", [dbl["A"], pDA], "the angles DAB and BCD of the parallelogram are equal: so twice OAB equals the angle BCD"),
                                                   dbl["C"]], "and the angle BCD is twice OCB", out=ang("B", "C", "D"))],
                 "halves of equals: the angles OAB and OCB are equal")
    hBD = t.step("ax.halves", [t.step("ax.subst", [t.step("ax.trans", [dbl["B"], pAB], "the angles ABC and CDA are equal: so twice OBA equals the angle CDA"),
                                                   dbl["D"]], "and the angle CDA is twice ODA", out=ang("A", "D", "C"))],
                 "halves of equals: the angles OBA and ODA are equal")
    pg_par = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AD and BC of the parallelogram are parallel", result=P.par("AD", "BC"))
    co = t.step("I.29.int", [pg_par, R["H"], R["D"], R["F"], R["C"], R["A"], R["B"]],
                "AB falls on the parallels AD and BC: the interior angles DAB and ABC on one side are together two right angles")
    c1 = t.step("ax.subst", [co, dbl["A"]], "the angle DAB is twice OAB", out=ang("D", "A", "B"))
    c1 = t.step("ax.subst", [c1, dbl["B"]], "and the angle ABC is twice OBA: twice the angles OAB, OBA together are two right angles",
                out=ang("A", "B", "C"))
    c1 = t.step("ax.halves", [c1], "halves of equals: the angles OAB, OBA together are a right angle")
    tAB = t.step("I.32.sum", [R["O"], R["A"], R["B"]], "the three angles of the triangle AOB are two right angles")
    rAOB = t.step("ax.subtract", [tAB, c1], "take away the angles OAB, OBA, a right angle: the angle AOB is a right angle",
                  result=eq([ang("A", "O", "B")], ["R"]))
    # A, O, C in one straight line
    cB = t.step("ax.common", [R["O"], R["B"]], "OB is common to the triangles AOB and COB")
    kC = t.step("I.26", [half["B"], hAC, cB, R["A"], R["O"], R["B"], R["C"], R["O"], R["B"]],
                "the triangles AOB, COB have the angles OBA, OBC equal, the angles OAB, OCB equal, and the side OB, opposite "
                "the equal angles at A and C, common: they are equal in all respects")
    eC = pick(kC, eq([ang("A", "O", "B")], [ang("B", "O", "C")]))
    rBOC = t.step("ax.trans", [eC, rAOB], "so the angle BOC, equal to AOB, is a right angle")
    s1 = t.step("ax.add", [rAOB, rBOC], "the angles AOB, BOC together are two right angles",
                result=eq([ang("A", "O", "B"), ang("B", "O", "C")], ["R", "R"]))
    t.step("I.14", [s1, R["B"], R["O"], R["A"], R["C"]],
           "with OB, at its point O, OA and OC on opposite sides of it make the adjacent angles together two right angles: AO and OC are in one straight line")
    # B, O, D in one straight line
    cA = t.step("ax.common", [R["O"], R["A"]], "OA is common to the triangles BOA and DOA")
    kD = t.step("I.26", [half["A"], hBD, cA, R["B"], R["O"], R["A"], R["D"], R["O"], R["A"]],
                "the triangles BOA, DOA have the angles OAB, OAD equal, the angles OBA, ODA equal, and the side OA, opposite "
                "the equal angles at B and D, common: they are equal in all respects")
    eD = pick(kD, eq([ang("A", "O", "B")], [ang("A", "O", "D")]))
    rAOD = t.step("ax.trans", [eD, rAOB], "so the angle AOD, equal to AOB, is a right angle")
    s2 = t.step("ax.add", [rAOB, rAOD], "the angles AOB, AOD together are two right angles",
                result=eq([ang("A", "O", "B"), ang("A", "O", "D")], ["R", "R"]))
    t.step("I.14", [s2, R["A"], R["O"], R["B"], R["D"]],
           "with OA, at its point O, OB and OD on opposite sides of it make the adjacent angles together two right angles: BO and OD are in one "
           "straight line: the diagonals AC and BD both pass through the centre O, so they meet there")
    return g, [("equal_tangents", t)]
