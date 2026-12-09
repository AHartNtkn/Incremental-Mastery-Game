KIND = "relation"


def solve():
    # the circle with centre O through A; the rectangles ABCD and EFGH inscribed in it (each given by its four right
    # angles, Def. 22), equal in area. Lettered so that EF is the side of EFGH that equals AB.
    o, r = (0.5, 0.5), 0.36
    at = lambda deg: (o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg)))
    places = {"A": 200, "B": 310, "C": 20, "D": 130, "E": 245, "F": 355, "G": 65, "H": 175}
    k = {"circle": ["O", "A"]}
    g = {"O": pt("O", *o)}
    for n, d in places.items():
        g[n] = pt(n, *at(d)) if n == "A" else dict(pt(n, *at(d)), on=[k])
    g.update(segs("AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE"))
    g.update(k=k,
             h1=eq([ang("D", "A", "B")], ["R"]), h2=eq([ang("A", "B", "C")], ["R"]),
             h3=eq([ang("B", "C", "D")], ["R"]), h4=eq([ang("C", "D", "A")], ["R"]),
             h5=eq([ang("H", "E", "F")], ["R"]), h6=eq([ang("E", "F", "G")], ["R"]),
             h7=eq([ang("F", "G", "H")], ["R"]), h8=eq([ang("G", "H", "E")], ["R"]),
             h9=eq([P.quad("A", "B", "C", "D")], [P.quad("E", "F", "G", "H")]))
    g["goal"] = [eq([seg("A", "B")], [seg("E", "F")]), eq([seg("B", "C")], [seg("F", "G")])]
    t = Trace(g)
    R_ = {n: t.g(n) for n in "OABCDEFGH"}
    O = R_["O"]
    radius = {}

    def rad(X):
        """OX equals OA, the radius."""
        if X not in radius:
            radius[X] = t.step("def.circle", [t.g("k"), O, R_["A"], R_[X]], f"{X} is on the circle: O{X} equals OA")
        return radius[X]

    def rectangle(V1, V2, V3, V4, rights):
        """The rectangle V1V2V3V4 inscribed in the circle: its diagonal V1V3 passes through the centre O (the angles
        V1OV2, V2OV3 together make two right angles, I.14), and the rectangle is double the triangle V1V2V3."""
        A, B, C, D = (R_[n] for n in (V1, V2, V3, V4))
        r1, r2, r3, r4 = (t.g(h) for h in rights)
        for X in (V1, V2, V3):
            t.step("g.join", [O, R_[X]], f"join O{X}")
        eA, eB, eC = (rad(X) if X != "A" else None for X in (V1, V2, V3))
        eAB = eB if eA is None else t.step("ax.trans", [eA, eB], f"O{V1} and O{V2} both equal OA, so they are equal")
        eBC = t.step("ax.trans", [eB, eC], f"O{V2} and O{V3} both equal OA, so they are equal")
        i1 = t.step("I.5", [eAB], f"O{V1} equals O{V2}: the angles O{V1}{V2} and O{V2}{V1} are equal")
        i2 = t.step("I.5", [eBC], f"O{V2} equals O{V3}: the angles O{V2}{V3} and O{V3}{V2} are equal")
        s1 = t.step("I.32.sum", [O, A, B], f"the three angles of the triangle O{V1}{V2} together equal two right angles")
        s1 = t.step("ax.subst", [s1, i1], f"so the angle {V1}O{V2} and twice the angle O{V2}{V1} make two right angles", out=ang("O", V1, V2))
        s2 = t.step("I.32.sum", [O, B, C], f"the three angles of the triangle O{V2}{V3} together equal two right angles")
        s2 = t.step("ax.subst", [s2, i2], f"so the angle {V2}O{V3} and twice the angle O{V2}{V3} make two right angles", out=ang("O", V3, V2))
        s = t.step("ax.add", [s1, s2], f"together: the angles {V1}O{V2}, {V2}O{V3} and twice the angles O{V2}{V1}, O{V2}{V3} make four right angles",
                   result=eq([ang(V1, "O", V2), ang(V2, "O", V3), ang("O", V2, V1), ang("O", V2, V1), ang("O", V2, V3), ang("O", V2, V3)],
                             ["R"] * 4))
        w = t.step("fig.ang_sum", [A, B, C, O], f"O lies within the angle {V1}{V2}{V3}: it is made up of the angles {V1}{V2}O, O{V2}{V3}")
        w = t.step("ax.trans", [w, r2], f"so the angles {V1}{V2}O, O{V2}{V3} together make a right angle")
        w = t.step("ax.doubles", [w], f"and twice the angles {V1}{V2}O, O{V2}{V3} make two right angles")
        s = t.step("ax.subst", [s, w], f"put two right angles for twice the angles O{V2}{V1}, O{V2}{V3}", out=ang("O", V2, V1))
        two = t.step("ax.cancel", [s], f"take two right angles from both: the angles {V1}O{V2}, {V2}O{V3} together make two right angles")
        line = t.step("I.14", [two, B, O, A, C],
                      f"O{V1} and O{V3}, on opposite sides of O{V2}, make with it angles together equal to two right angles: "
                      f"{V1}O and O{V3} are in one straight line, the diameter {V1}{V3}")
        # the rectangle is a parallelogram, bisected by its diameter V1V3
        a = t.step("ax.add", [r1, r2], f"the angles {V4}{V1}{V2}, {V1}{V2}{V3} together make two right angles",
                   result=eq([ang(V4, V1, V2), ang(V1, V2, V3)], ["R", "R"]))
        p1 = t.step("I.28.int", [a, A, D, B, C, A, B],
                    f"{V1}{V2} falls on {V1}{V4} and {V2}{V3} making the interior angles two right angles: {V1}{V4} is parallel to {V2}{V3}")
        a = t.step("ax.add", [r2, r3], f"the angles {V1}{V2}{V3}, {V2}{V3}{V4} together make two right angles",
                   result=eq([ang(V1, V2, V3), ang(V2, V3, V4)], ["R", "R"]))
        p2 = t.step("I.28.int", [a, B, A, C, D, B, C],
                    f"{V2}{V3} falls on {V2}{V1} and {V3}{V4} making the interior angles two right angles: {V1}{V2} is parallel to {V4}{V3}")
        pg = t.step("def.parallelogram_from", [A, B, C, D, p1, p2], f"the opposite sides of {V1}{V2}{V3}{V4} are parallel: it is a parallelogram")
        k34 = t.step("I.34", [pg], f"the diameter {V1}{V3} bisects the parallelogram {V1}{V2}{V3}{V4}: the triangles {V1}{V2}{V3}, {V1}{V3}{V4} are equal")
        bis = pick(k34, eq([tri(V1, V2, V3)], [tri(V1, V3, V4)]))
        sp = t.step("fig.area_split", [A, B, C, D, A, C],
                    f"the diameter {V1}{V3} divides {V1}{V2}{V3}{V4} into the triangles {V1}{V2}{V3} and {V1}{V3}{V4}")
        dbl = t.step("ax.subst", [sp, bis], f"so {V1}{V2}{V3}{V4} is double the triangle {V1}{V2}{V3}", out=tri(V1, V3, V4))
        return line, two, dbl

    lAC, sB, dABC = rectangle("A", "B", "C", "D", ("h1", "h2", "h3", "h4"))
    lEG, sF, dEFG = rectangle("E", "F", "G", "H", ("h5", "h6", "h7", "h8"))
    A, B, C, E, F, G_ = (R_[n] for n in "ABCEFG")
    s = t.step("ax.trans", [t.step("ax.trans", [dABC, t.g("h9")], "ABCD equals EFGH: so EFGH is double the triangle ABC"), dEFG],
               "and EFGH is double the triangle EFG: double the triangle ABC is double the triangle EFG")
    eT = t.step("ax.halves", [s], "halves of equals are equal: the triangles ABC and EFG are equal")
    # carry the triangle EOF to the radius OC: at O on OC, on the side of B, the angle COX equal to EOF, X on the circle
    m = t.coords
    u = math.atan2(m["C"][1] - 0.5, m["C"][0] - 0.5) - math.radians(110)
    X0 = (0.5 + 0.36 * math.cos(u), 0.5 + 0.36 * math.sin(u))
    (kn,) = trace_fresh(t, 1, prefer="K")
    Kr = free_point(t, "c.I23", [O, C, E, O, F], kn, f"at O on OC, on the side of B, make the angle CO{kn} equal to the angle EOF",
                    avoid=[X0], past=[X0])
    jK = t.step("g.join", [O, Kr], f"join O{kn}")
    X = t.step("g.mark", [t.g("k"), jK, O, R_["A"], O, Kr], f"mark X where O{kn} meets the circle", result=pt("X", *X0))
    eX = t.step("def.circle", [t.g("k"), O, R_["A"], X], "X is on the circle: OX equals OA")
    aCX = t.step("ax.trans", [t.step("fig.same_angle", [Kr, O, C, X], f"X is on O{kn}, so the angle COX is the angle CO{kn}"),
                              pick(Kr, Kr.value["facts"][0])], "so the angle COX equals the angle EOF")
    t.step("g.join", [C, X], "join CX")
    t.step("g.join", [A, X], "join AX")
    eOC_OE = t.step("ax.trans", [rad("C"), rad("E")], "OC and OE both equal OA, so they are equal")
    eOX_OF = t.step("ax.trans", [eX, rad("F")], "OX and OF both equal OA, so they are equal")
    k1 = t.step("I.4", [eOC_OE, eOX_OF, aCX],
                "OC, OX equal OE, OF and contain equal angles: the triangles COX and EOF are equal in every respect")
    # the angles at O next to them are equal too, being what is left of two right angles
    w1 = t.step("fig.ang_sum", [A, O, B, X], "OX lies within the angle AOB: it is made up of the angles AOX, XOB")
    w2 = t.step("fig.ang_sum", [X, O, C, B], "OB lies within the angle XOC: it is made up of the angles XOB, BOC")
    s = t.step("ax.subst", [sB, w1], "so the angles AOX, XOB, BOC together make two right angles", out=ang("A", "O", "B"))
    s = t.step("ax.subst", [s, w2], "that is, the angles AOX, XOC together", out=ang("X", "O", "B"))
    s = t.step("ax.trans", [s, sF], "so the angles XOA, XOC together equal the angles EOF, FOG together")
    s = t.step("ax.subst", [s, aCX], "and the angle XOC equals the angle EOF", out=ang("C", "O", "X"))
    aAX = t.step("ax.cancel", [s], "take the angle EOF from both: the angle XOA equals the angle FOG")
    eOA_OG = rad("G")
    k2 = t.step("I.4", [eOX_OF, eOA_OG, aAX],
                "OX, OA equal OF, OG and contain equal angles: the triangles XOA and FOG are equal in every respect")
    # so the triangle CXA equals the triangle EFG, and so the triangle ABC
    sp1 = t.step("fig.area_split_tri_on_line", [X, C, A, O, lAC], "O is on CA, so the triangle CXA is made up of the triangles XOC and XOA")
    sp2 = t.step("fig.area_split_tri_on_line", [F, E, G_, O, lEG], "O is on EG, so the triangle EFG is made up of the triangles FOE and FOG")
    s = t.step("ax.subst", [sp1, pick(k1, eq([tri("C", "O", "X")], [tri("E", "O", "F")]))], "the triangle XOC equals the triangle EOF",
               out=tri("C", "O", "X"))
    s = t.step("ax.subst", [s, pick(k2, eq([tri("A", "O", "X")], [tri("F", "O", "G")]))], "and the triangle XOA the triangle FOG: so the "
               "triangle CXA equals the triangles EOF, FOG together", out=tri("A", "O", "X"))
    s = t.step("ax.trans", [s, sp2], "that is, the triangle EFG")
    eq_ = t.step("ax.trans", [eT, s], "so the triangles ABC and CXA, equal to the triangle EFG, are equal")
    # equal triangles on the same base AC and on the same side of it are between the same parallels
    pBX = t.step("I.39", [eq_, eq_, A, C, A, C, B, X], "the triangles ABC and AXC are equal, on the same base AC and on the same side of it: "
                 "BX is parallel to AC")
    t.step("g.join", [B, X], "join BX")
    pBX = t.step("fig.par_on_line", [pBX, C, A, O, lAC], "O is on AC, so BX is parallel to OC")
    # the angles AOB and COX are equal
    eOB_OX = t.step("ax.trans", [rad("B"), eX], "OB and OX both equal OA, so they are equal")
    i5 = t.step("I.5", [eOB_OX], "OB equals OX: the angles OBX and OXB are equal")
    alt = t.step("I.29.alt", [pBX, X, B, O, C, B, O], "BO falls on the parallels BX, OC: the alternate angles XBO and BOC are equal")
    s = t.step("I.29.int", [pBX, X, B, O, C, X, O], "XO falls on the parallels BX, OC: the angles BXO, XOC together make two right angles")
    s = t.step("ax.subst", [s, i5], "the angle BXO equals the angle XBO", out=ang("B", "X", "O"))
    s = t.step("ax.subst", [s, alt], "which equals the angle BOC: so the angles BOC, XOC together make two right angles", out=ang("X", "B", "O"))
    s = t.step("ax.trans", [s, sB], "so they equal the angles AOB, BOC together")
    s = t.step("ax.cancel", [s], "take the angle BOC from both: the angle XOC equals the angle AOB")
    aAB = t.step("ax.trans", [s, aCX], "and the angle XOC equals the angle EOF: so the angles AOB and EOF are equal")
    eOA = rad("E")
    eOB_OF = t.step("ax.trans", [rad("B"), rad("F")], "OB and OF both equal OA, so they are equal")
    k3 = t.step("I.4", [eOA, eOB_OF, aAB],
                "OA, OB equal OE, OF and contain equal angles: AB equals EF")
    eAB = pick(k3, eq([seg("A", "B")], [seg("E", "F")]))
    # BC equals FG: the angles BOC and FOG are what is left of two right angles
    s = t.step("ax.trans", [sB, sF], "the angles AOB, BOC together equal the angles EOF, FOG together")
    s = t.step("ax.subst", [s, aAB], "and the angle AOB equals the angle EOF", out=ang("A", "O", "B"))
    aBC = t.step("ax.cancel", [s], "take the angle EOF from both: the angle BOC equals the angle FOG")
    k4 = t.step("I.4", [eOB_OF, t.step("ax.trans", [rad("C"), rad("G")], "OC and OG both equal OA, so they are equal"), aBC],
                "OB, OC equal OF, OG and contain equal angles: BC equals FG")
    return g, [("triangles_at_the_centre", t)]
