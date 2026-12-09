KIND = "relation"

# Given: the equilateral triangle ABC (AB equal to BC and to CA), and BC produced beyond C to D.
# Asked: the square on AD equals the squares on BC, CD with the rectangle BC, CD.
# The perpendicular AE from A bisects BC; the square on AD is the squares on AE, ED (I.47), the square on ED is
# the squares on EC, CD with twice the rectangle EC, CD (Book II.4, proved from Book I as a lemma), the squares
# on AE, EC are the square on AC, which is the square on BC, and twice the rectangle EC, CD is the rectangle
# BC, CD (the rectangle on BC of height CD is cut by AE into two rectangles each contained by EC, CD).


def solve():
    sq, rect = P.sq, P.rect
    s = 0.4
    pts = [("B", (0.0, 0.0)), ("C", (s, 0.0)), ("A", (s / 2, s * 3 ** 0.5 / 2)), ("D", (s + 0.14, 0.0))]
    g = place([(k, (x + 0.12, y + 0.36)) for k, (x, y) in pts], 7)
    g.update(segs("AB", "AC", "BD"))
    g.update(l1=P.line_fact("B", "C", "D"),
             h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "A")]),
             goal=eq([sq("A", "D")], [sq("B", "C"), sq("C", "D"), rect("B", "C", "C", "D")]))
    t, (A, B, C, D) = setup(g, *"ABCD")
    R = {"A": A, "B": B, "C": C, "D": D}
    # the perpendicular AE bisects BC
    E = t.tool("c.I12", [A, B, C], "E", "from A draw AE perpendicular to BC")
    R["E"] = E
    t.step("g.join", [A, E], "join AE")
    t.step("g.join", [A, D], "join AD")
    rB = pick(E, E.value["facts"][0])
    x = t.step("I.13", [A, E, B, C], "AE stands on the straight line BC: the angles AEB, AEC together equal two right angles")
    x = t.step("ax.subst", [x, rB], "the angle AEB is a right angle", out=ang("A", "E", "B"))
    rC = t.step("ax.cancel", [x], "take a right angle from both: the angle AEC is a right angle")
    qB = t.step("I.47", [rB], "AEB is right-angled at E: the square on AB equals the squares on AE, EB")
    qC = t.step("I.47", [rC], "AEC is right-angled at E: the square on AC equals the squares on AE, EC")
    eAC = t.step("ax.trans", [t.g("h1"), t.g("h2")], "AB and CA both equal BC: AB equals AC")
    x = t.step("lem.sq_of_equal", [eAC], "so the squares on AB and AC are equal")
    x = t.step("ax.trans", [qB, x], "so the squares on AE, EB together equal the square on AC")
    x = t.step("ax.trans", [x, qC], "and so equal the squares on AE, EC together")
    x = t.step("ax.cancel", [x], "take the square on AE from both: the squares on EB and EC are equal")
    eBE = t.step("lem.equal_squares", [x], "equal squares stand on equal straight lines: BE equals EC")
    # the square on AD
    x = t.step("fig.same_angle", [C, E, A, D], "D is on EC produced, so the angle AED is the angle AEC")
    rD = t.step("ax.trans", [rC, x], "so the angle AED is a right angle")
    qD = t.step("I.47", [rD], "AED is right-angled at E: the square on AD equals the squares on AE, ED")
    ii4 = s7_square_on_line_cut(t, D, C, E, "ED is cut at C: the square on ED equals the squares on EC, CD with twice the rectangle EC, CD")
    x = t.step("ax.subst", [qD, ii4], "put the squares on EC, CD and twice the rectangle EC, CD for the square on ED", out=sq("D", "E"))
    x = t.step("ax.subst", [x, qC], "put the square on AC for the squares on AE, EC", out=sq("A", "E"))
    e2 = t.step("lem.sq_of_equal", [t.g("h2")], "CA equals BC, so the squares on them are equal")
    sAD = t.step("ax.subst", [x, e2], "put the square on BC for the square on AC", out=sq("A", "C"))
    # twice the rectangle EC, CD is the rectangle BC, CD: the rectangle on BC of height CD, cut by AE
    m = t.coords
    S = free_point(t, "c.I11", [C, B, C], "S", "at C draw CS at right angles to BC, on the side of A",
                   past=[P.add_at(m["C"], P.sub(m["A"], m["E"]), math.dist(m["C"], m["D"]))])
    jCS = t.step("g.join", [C, S], "draw CS")
    k = t.step("g.circle", [C, D], "with centre C and distance CD describe a circle")
    m = t.coords
    X0 = P.add_at(m["C"], P.sub(m["S"], m["C"]), math.dist(m["C"], m["D"]))
    X = t.step("g.mark", [k, jCS, C, D, C, S], "mark X, where the circle cuts CS", result=pt("X", *X0))
    R.update(S=S, X=X)
    eCX = t.step("def.circle", [k, C, D, X], "X is on the circle with centre C: CX equals CD")
    x = t.step("fig.same_angle", [S, C, B, X], "X is on CS, so the angle BCX is the angle BCS")
    rCX = t.step("ax.trans", [pick(S, S.value["facts"][0]), x], "so the angle BCX is a right angle")
    lineX = _s7_parallel(t, X, B, C, "U", "through X draw a straight line parallel to BC", [(A, E)])
    Z, pXZ, _ = parallel_meet(t, X, B, C, A, E, "Z", None, line=lineX)
    lineB = _s7_parallel(t, B, C, X, "V", "through B draw a straight line parallel to CX", [(X, Z)])
    Y, pBY, _ = parallel_meet(t, B, C, X, X, Z, "Y", None, line=lineB)
    R.update(Y=Y, Z=Z)
    # EZ is parallel to CX: the interior angles at E and C are two right angles
    x = t.step("fig.same_angle", [B, C, X, E], "E is on CB, so the angle ECX is the angle BCX")
    rECX = t.step("ax.trans", [rCX, x], "so the angle ECX is a right angle")
    x = t.step("ax.add", [rC, rECX], "the angles AEC and ECX are right angles: together two right angles",
               result=eq(["R", "R"], [ang("A", "E", "C"), ang("E", "C", "X")]))
    pEZ = t.step("I.28", [x, Z, A, C, X, E, C], "EC falls on EA and CX making the interior angles on one side two right angles: EA is parallel to CX")
    pBZ = t.step("I.30", i30(t, pBY, pEZ), "BY and EA are both parallel to CX, so they are parallel to one another")
    pgB = t.step("def.parallelogram_from", [B, C, X, Y, pXZ, pBY], "BC is parallel to XY and CX to BY: BCXY is a parallelogram")
    pgE = t.step("def.parallelogram_from", [E, C, X, Z, pXZ, pEZ], "EC is parallel to XZ and CX to EZ: ECXZ is a parallelogram")
    pgY = t.step("def.parallelogram_from", [B, E, Z, Y, pXZ, pBZ], "BE is parallel to ZY and EZ to BY: BEZY is a parallelogram")
    r1 = t.step("def.II.1", [pgB, rCX, eCX], "BCXY is right-angled at C: it is contained by BC, CX, and CX equals CD, so it is the rectangle BC, CD")
    r2 = t.step("def.II.1", [pgE, rECX, eCX], "ECXZ is right-angled at C: it is contained by EC, CX, and CX equals CD, so it is the rectangle EC, CD")
    i34 = t.step("I.34", [pgE], "the opposite sides of the parallelogram ECXZ are equal")
    eEZ = t.step("ax.trans", [pick(i34, eq([seg("E", "Z")], [seg("C", "X")])), eCX], "EZ equals CX, which equals CD")
    x = t.step("fig.same_angle", [A, E, B, Z], "Z is on EA, so the angle BEZ is the angle BEA")
    rEZ = t.step("ax.trans", [rB, x], "so the angle BEZ is a right angle")
    r3 = t.step("def.II.1", [pgY, rEZ, eBE, eEZ],
                "BEZY is right-angled at E: it is contained by BE, EZ, which equal EC, CD, so it is the rectangle EC, CD")
    x = t.step("fig.area_split", [B, C, X, Y, E, Z], "EZ cuts BCXY into BEZY and ECXZ")
    x = t.step("ax.subst", [x, r1], "BCXY is the rectangle BC, CD", out=P.quad(*"BCXY"))
    x = t.step("ax.subst", [x, r2], "ECXZ is the rectangle EC, CD", out=P.quad(*"ECXZ"))
    x = t.step("ax.subst", [x, r3], "and so is BEZY: the rectangle BC, CD is twice the rectangle EC, CD", out=P.quad(*"BEZY"))
    t.step("ax.subst", [sAD, x], "put the rectangle BC, CD for twice the rectangle EC, CD: the square on AD equals the squares on BC, CD with the rectangle BC, CD",
           out=rect("E", "C", "C", "D"))
    return g, [("perpendicular_bisects_the_base", t)]
    return g, [("perpendicular_bisects_the_base", t)]
