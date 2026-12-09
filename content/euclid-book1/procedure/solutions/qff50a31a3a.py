KIND = "relation"


def solve():
    import math
    # the regular pentagon ABCDE in the circle with centre O; M the middle of the arc BC
    O0, r0 = (0.5, 0.5), 0.3
    at = lambda deg: (O0[0] + r0 * math.cos(math.radians(deg)), O0[1] + r0 * math.sin(math.radians(deg)))
    g = {"O": pt("O", *O0)}
    for nm, deg in zip("ABCDEM", (100, 172, 244, 316, 28, 208)):
        g[nm] = pt(nm, *at(deg))
    g.update(segs("AB", "BC", "CD", "DE", "AE", "AM", "BM"))
    g["k"] = {"circle": ["O", "A"]}
    for nm in "BCDEM":
        g["o" + nm] = ["on", nm, "OA"]
    s = seg
    g.update(e1=eq([s("A", "B")], [s("B", "C")]), e2=eq([s("B", "C")], [s("C", "D")]),
             e3=eq([s("C", "D")], [s("D", "E")]), e4=eq([s("D", "E")], [s("E", "A")]),
             a1=eq([ang("A", "B", "C")], [ang("B", "C", "D")]), a2=eq([ang("B", "C", "D")], [ang("C", "D", "E")]),
             a3=eq([ang("C", "D", "E")], [ang("D", "E", "A")]), a4=eq([ang("D", "E", "A")], [ang("E", "A", "B")]),
             # M the middle of the arc BC: the arcs BM, MC are equal, as the angles they stand on at the centre are
             hM=eq([ang("B", "O", "M")], [ang("M", "O", "C")]),
             # E, O, M are on one straight line in this figure (stated because the figure has it; not used)
             l1=P.norm(["line", "EOM"]))
    S, Q_ = P.sq, P.quad
    phi = ang("B", "O", "M")
    goal = [eq([s("A", "M")], [s("A", "O"), s("B", "M")]),
            eq([S("A", "M"), S("B", "M")], [S("A", "O")] * 3),
            eq([P.rect("A", "M", "B", "M")], [S("A", "O")])]
    t, (O, A, B, C, D, E, M) = setup(g, *"OABCDEM")
    k = t.g("k")
    ons = {nm: t.g("o" + nm) for nm in "BCDEM"}
    R = {"O": O, "A": A, "B": B, "C": C, "D": D, "E": E, "M": M}
    for x in "ABCDEM":
        t.step("g.join", [O, R[x]], f"join O{x}")
    rad = lambda X, Y: equal_radii(t, k, O, A, R[X], R[Y], ons)

    # the angles at the centre on the five sides are equal (I.8)
    c = []
    for (x, y, z), e in zip(("ABC", "BCD", "CDE", "DEA"), ("e1", "e2", "e3", "e4")):
        c.append(t.step("I.8", [rad(x, y), rad(y, z), t.g(e)],
                        f"in the triangles O{x}{y}, O{y}{z} the radii O{x}, O{y} equal O{y}, O{z}, and the sides {x}{y}, {y}{z} of the pentagon are equal: the angles {x}O{y}, {y}O{z} are equal"))
    for i in range(1, 4):
        c[i] = t.step("ax.trans", [c[i - 1], c[i]], f"so the angle AOB equals the angle {'BCDEA'[i]}O{'CDEAB'[i]}")
    # the five angles at the centre make four right angles: produce AO
    ray = t.produce(A, O, "produce AO beyond O")
    qn = trace_fresh(t, 1)[0]
    at_q = (O0[0] + 0.5 * (O0[0] - g["A"]["at"][0]), O0[1] + 0.5 * (O0[1] - g["A"]["at"][1]))
    Qp = t.step("g.point", [ray, A, O], f"take a point {qn} on AO produced", result=pt(qn, *at_q),
                free="any point of AO produced beyond O: the same argument")
    s1 = t.step("I.13", [C, O, A, Qp], f"CO stands on the straight line A{qn}: the angles COA, CO{qn} together are two right angles")
    x = t.step("fig.ang_sum", [A, O, C, B], "OB lies within the angle AOC: it is the angles AOB, BOC together")
    s1 = t.step("ax.subst", [s1, x], f"so the angles AOB, BOC, CO{qn} together are two right angles", out=ang("A", "O", "C"))
    s2 = t.step("I.13", [D, O, A, Qp], f"DO stands on the straight line A{qn}: the angles DOA, DO{qn} together are two right angles")
    x = t.step("fig.ang_sum", [A, O, D, E], "OE lies within the angle AOD: it is the angles AOE, EOD together")
    s2 = t.step("ax.subst", [s2, x], f"so the angles AOE, EOD, DO{qn} together are two right angles", out=ang("A", "O", "D"))
    six = [ang("A", "O", "B"), ang("B", "O", "C"), ang("C", "O", qn), ang("A", "O", "E"), ang("D", "O", "E"), ang("D", "O", qn)]
    w = t.step("ax.add", [s1, s2], f"add them: the six angles about O together are four right angles", result=eq(six, ["R"] * 4))
    x = t.step("fig.ang_sum", [C, O, D, Qp], f"O{qn} lies within the angle COD: it is the angles CO{qn}, {qn}OD together")
    five = [ang("A", "O", "B"), ang("B", "O", "C"), ang("C", "O", "D"), ang("A", "O", "E"), ang("D", "O", "E")]
    w = t.step("ax.subst", [w, x], "so the five angles AOB, BOC, COD, DOE, EOA together are four right angles", result=eq(five, ["R"] * 4))
    for cc, (y, z) in zip(c, ("BC", "CD", "DE", "EA")):
        w = t.step("ax.subst", [w, cc], f"put the angle AOB for its equal {y}O{z}", out=ang(y, "O", z))
    x = t.step("fig.ang_sum", [B, O, C, M], "OM lies within the angle BOC: it is the angles BOM, MOC together")
    x = t.step("ax.subst", [x, t.g("hM")], "and the angle MOC equals the angle BOM: the angle BOC is twice the angle BOM", out=ang("M", "O", "C"))
    aob = t.step("ax.trans", [c[0], x], "so the angle AOB is twice the angle BOM")
    for i in range(5):
        w = t.step("ax.subst", [w, aob], "put twice the angle BOM for the angle AOB" + (": ten times the angle BOM is four right angles" if i == 4 else ""),
                   out=ang("A", "O", "B"))
    two_r = t.step("ax.halves", [w], "halves of equals: five times the angle BOM is two right angles")

    def third(tri, known, unknown, why):
        """The triangle's angles are two right angles; with `known` (each the angle BOM taken some times) and
        five times the angle BOM for two right angles, the remaining angle is what is left."""
        v = t.step("I.32.sum", [R[p] for p in tri], f"the three angles of the triangle {tri} together are two right angles")
        for ref, term, rs in known:
            v = t.step("ax.subst", [v, ref], rs, out=term)
        lhs = P.one_fact(v.value)[1] if "R" in P.one_fact(v.value)[2] else P.one_fact(v.value)[2]
        v = t.step("ax.subst", [v, two_r], "and two right angles are five times the angle BOM", result=eq(lhs, [phi] * 5))
        return t.step("ax.cancel", [v], why)

    # the triangle OAM: the angle AOM is three times the angle BOM, so the angles at A and M are each the angle BOM
    x = t.step("fig.ang_sum", [A, O, M, B], "OB lies within the angle AOM: it is the angles AOB, BOM together")
    aom = t.step("ax.subst", [x, aob], "so the angle AOM is three times the angle BOM", out=ang("A", "O", "B"))
    i5 = t.step("I.5", [rad("A", "M")], "OA equals OM, so the angles OAM, OMA at the base are equal")
    v = third("OAM", [(i5, ang("A", "M", "O"), "put the angle OAM for its equal OMA"),
                      (aom, ang("A", "O", "M"), "put three times the angle BOM for the angle AOM")],
              None, "take three times the angle BOM from both: twice the angle OAM is twice the angle BOM")
    oam = t.step("ax.halves", [v], "halves of equals: the angle OAM equals the angle BOM")
    oma = t.step("ax.trans", [i5, oam], "and so does the angle OMA")
    # the triangle OBM: the angle at B is twice the angle BOM
    i5b = t.step("I.5", [rad("B", "M")], "OB equals OM, so the angles OBM, OMB at the base are equal")
    v = third("OBM", [(i5b, ang("B", "M", "O"), "put the angle OBM for its equal OMB")],
              None, "take the angle BOM from both: twice the angle OBM is four times the angle BOM")
    obm = t.step("ax.halves", [v], "halves of equals: the angle OBM is twice the angle BOM")
    # K, where AM cuts OB
    kn = trace_fresh(t, 1)[0]
    K = line_meet(t, A, M, O, B, kn)
    R[kn] = K
    # the triangle AOK: AK equals AO
    x = t.step("fig.same_angle", [M, A, O, K], f"{kn} is on AM, so the angle {kn}AO is the angle MAO")
    oak = t.step("ax.trans", [x, oam], f"so the angle OA{kn} equals the angle BOM")
    x = t.step("fig.same_angle", [B, O, A, K], f"{kn} is on OB, so the angle AO{kn} is the angle AOB")
    aok = t.step("ax.trans", [x, aob], f"so the angle AO{kn} is twice the angle BOM")
    v = third("AO" + kn, [(oak, ang("O", "A", kn), f"the angle OA{kn} is the angle BOM"),
                          (aok, ang("A", "O", kn), f"the angle AO{kn} is twice the angle BOM")],
              None, f"take three times the angle BOM from both: the angle A{kn}O is twice the angle BOM")
    ako = v
    x = t.step("ax.trans", [ako, aok], f"so the angles A{kn}O, AO{kn} are equal")
    eAK = t.step("I.6", [x], f"so A{kn} equals AO")
    # the triangle BKM: MB equals MK
    x = t.step("I.15", [A, M, O, B, K], f"AM and OB cut at {kn}: the vertical angles A{kn}O, M{kn}B are equal")
    mkb = t.step("ax.trans", [x, ako], f"so the angle M{kn}B is twice the angle BOM")
    x = t.step("fig.same_angle", [O, B, M, K], f"{kn} is on BO, so the angle {kn}BM is the angle OBM")
    kbm = t.step("ax.trans", [x, obm], f"so the angle {kn}BM is twice the angle BOM")
    x = t.step("ax.trans", [mkb, kbm], f"so the angles M{kn}B, {kn}BM are equal")
    eMB = t.step("I.6", [x], f"so MB equals M{kn}")
    # the triangle OKM: KO equals KM
    x = t.step("fig.same_angle", [B, O, M, K], f"{kn} is on OB, so the angle {kn}OM is the angle BOM")
    y = t.step("fig.same_angle", [A, M, O, K], f"{kn} is on MA, so the angle {kn}MO is the angle AMO")
    y = t.step("ax.trans", [y, oma], f"so the angle {kn}MO equals the angle BOM")
    x = t.step("ax.trans", [x, y], f"so the angles {kn}OM, {kn}MO are equal")
    eKO = t.step("I.6", [x], f"so {kn}O equals {kn}M")
    # the first: AM is AO and MB together
    x = t.step("fig.seg_sum", [A, K, M], f"{kn} is on AM: AM is A{kn} and {kn}M together")
    x = t.step("ax.subst", [x, eAK], f"put AO for its equal A{kn}", out=s("A", kn))
    g1 = t.step("ax.subst", [x, eMB], f"and MB for its equal M{kn}: AM is AO and MB together, so AM exceeds MB by AO, the radius",
                out=s(kn, "M"))
    # N, the foot of the perpendicular from O on AM: AN equals NM
    nn = trace_fresh(t, 1)[0]
    N = t.tool("c.I12", [O, A, M], nn, f"from O let fall O{nn} perpendicular to AM")
    R[nn] = N
    rN = pick(N, P.facts_of(N.value)[0])
    half = perpendicular_from_centre_bisects_chord(t, k, O, A, A, M, N, rN, ons,
                                                     f"O{nn} is perpendicular from the centre on the chord AM: it bisects it, A{nn} equals {nn}M")
    t.step("g.join", [O, N], f"join O{nn}")
    p1 = t.step("I.47", [rN], f"the angle O{nn}A is right: the square on OA equals the squares on O{nn}, {nn}A")
    x = t.step("I.13", [O, N, A, K], f"O{nn} stands on the straight line A{kn}: the angles O{nn}A, O{nn}{kn} together are two right angles")
    x = t.step("ax.subst", [x, rN], f"the angle O{nn}A is a right angle", out=ang("A", nn, "O"))
    rK = t.step("ax.cancel", [x], f"take a right angle from both: the angle O{nn}{kn} is a right angle")
    p2 = t.step("I.47", [rK], f"the angle O{nn}{kn} is right: the square on O{kn} equals the squares on O{nn}, {nn}{kn}")
    # Z, where BO produced meets the circle again: ZK is AO and OK together, equal to AM, and is cut at O into
    # straight lines equal to AK, KM; the rectangles and squares are taken on it
    zn = trace_fresh(t, 1)[0]
    rayZ = t.produce(B, O, "produce BO beyond O")
    Z = t.step("g.mark", [rayZ, k, B, O, O, A], f"mark {zn}, where BO produced meets the circle again",
               result=pt(zn, O0[0] - (g["B"]["at"][0] - O0[0]), O0[1] - (g["B"]["at"][1] - O0[1])))
    R[zn] = Z
    eZO = t.step("def.circle", [k, O, A, Z], f"{zn} is on the circle with centre O through A: O{zn} equals OA")
    eAZ = t.step("ax.trans", [eAK, eZO], f"A{kn} and {zn}O both equal AO: A{kn} equals {zn}O")
    x = t.step("fig.seg_sum", [Z, O, K], f"O is on {zn}{kn}: {zn}{kn} is {zn}O and O{kn} together")
    zk = t.step("ax.subst", [x, eZO], f"put AO for its equal {zn}O", out=s(zn, "O"))
    eMBKO = t.step("ax.trans", [eMB, eKO], f"MB and {kn}O both equal M{kn}: MB equals {kn}O")
    x = t.step("ax.subst", [g1, eMBKO], f"AM is AO and MB together, and MB equals O{kn}: AM is AO and O{kn} together", out=s("B", "M"))
    eAM = t.step("ax.trans", [x, zk], f"so AM equals {zn}{kn}")
    rc = P.rect(zn, "O", "O", kn)
    # the square on NM is the rectangle AK, KM, that is ZO, OK, with the square on NK (Book II.5)
    ii5 = rectangle_unequal_parts_with_square_between(t, A, M, N, K, half, f"AM is cut equally at {nn} and unequally at {kn}: the rectangle A{kn}, {kn}M with the square on {nn}{kn} equals the square on {nn}M; and A{kn}, {kn}M equal {zn}O, O{kn}",
                 as_rect=(eAZ, eKO))
    y = t.step("lem.sq_of_equal", [half], f"A{nn} equals {nn}M, so the squares on them are equal")
    x = t.step("ax.trans", [y, ii5], f"so the square on A{nn} is the rectangle {zn}O, O{kn} with the square on {nn}{kn}")
    x = t.step("ax.subst", [p1, x], f"so the square on OA is the square on O{nn}, the rectangle {zn}O, O{kn} and the square on {nn}{kn}", out=S("A", nn))
    star = t.step("ax.subst", [x, p2], f"and the squares on O{nn}, {nn}{kn} are the square on O{kn}: the square on OA is the square on O{kn} with the rectangle {zn}O, O{kn}",
                  result=eq([S("A", "O")], [S("O", kn), rc]))
    # the third: the rectangle AM, MB is the square on the radius (Book II.3 on ZK)
    w3 = rectangle_whole_and_part(t, Z, O, K, f"{zn}{kn} is cut at O, {zn}{kn} equals AM and O{kn} equals MB: the rectangle AM, MB is the rectangle {zn}O, O{kn} with the square on O{kn}",
                                  away=M, side=eMBKO, whole=eAM)
    g3 = t.step("ax.trans", [w3, star], "so the rectangle AM, MB equals the square on OA, the radius")
    # the second: the squares on AM, MB are three times the square on the radius (Book II.4 on ZK)
    w4 = square_on_line_cut(t, Z, O, K, f"{zn}{kn} is cut at O: the square on {zn}{kn} is the squares on {zn}O, O{kn} with twice the rectangle {zn}O, O{kn}")
    y = t.step("lem.sq_of_equal", [eAM], f"AM equals {zn}{kn}, so the squares on them are equal")
    x = t.step("ax.trans", [y, w4], f"so the square on AM is the squares on {zn}O, O{kn} with twice the rectangle {zn}O, O{kn}")
    y = t.step("lem.sq_of_equal", [eMBKO], f"MB equals O{kn}, so the squares on them are equal")
    x = t.step("ax.add", [x, y], f"add: the squares on AM, MB are the square on {zn}O, twice the square on O{kn} and twice the rectangle {zn}O, O{kn}",
               result=eq([S("A", "M"), S("B", "M")], [S(zn, "O"), S("O", kn), S("O", kn), rc, rc]))
    y = t.step("ax.add", [star, star], f"twice the square on OA is twice the square on O{kn} with twice the rectangle {zn}O, O{kn}",
               result=eq([S("A", "O")] * 2, [S("O", kn)] * 2 + [rc] * 2))
    x = t.step("ax.subst", [x, y], "put twice the square on OA for them",
               result=eq([S("A", "M"), S("B", "M")], [S(zn, "O"), S("A", "O"), S("A", "O")]))
    y = t.step("lem.sq_of_equal", [eZO], f"O{zn} equals OA, so the squares on them are equal")
    g2 = t.step("ax.subst", [x, y], "so the squares on AM, MB are three times the square on OA, the radius", out=S(zn, "O"))
    t.step("g.state", [g1, g2, g3], "AM exceeds MB by the radius, the squares on AM, MB are three times the square on the radius, and the rectangle AM, MB equals the square on the radius")
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, [("isosceles_triangles_at_the_centre", t)]
