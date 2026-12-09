KIND = "construction"


def _cc(c1, r1, c2, r2, left=True):
    """Where the circles (c1, r1) and (c2, r2) meet: the meeting on the left of the direction c1 to c2."""
    d = math.dist(c1, c2)
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    h = math.sqrt(r1 * r1 - x * x) * (1 if left else -1)
    e = ((c2[0] - c1[0]) / d, (c2[1] - c1[1]) / d)
    return (c1[0] + x * e[0] - h * e[1], c1[1] + x * e[1] + h * e[0])


def solve():
    # the given side AB and the given distance EF of the centre from each vertex
    g = {"A": pt("A", 0.28, 0.42), "B": pt("B", 0.71, 0.33), "E": pt("E", 0.16, 0.86), "F": pt("F", 0.47, 0.95)}
    g.update(segs("AB", "EF"))
    goal = [["pg", "ABCD"], eq([ang("D", "A", "B")], ["R"]), eq([ang("A", "B", "C")], ["R"]),
                 eq([ang("B", "C", "D")], ["R"]), eq([ang("C", "D", "A")], ["R"]),
                 eq([seg("O", "A")], [seg("E", "F")]), eq([seg("O", "B")], [seg("E", "F")]),
                 eq([seg("O", "C")], [seg("E", "F")]), eq([seg("O", "D")], [seg("E", "F")])]
    t, (A, B, E, F) = setup(g, *"ABEF")
    m = t.coords
    # the centre: a point at the distance EF from both ends of AB
    G = t.tool("c.I2", [A, E, F], "G", "at the point A place a straight line AG equal to EF")
    k1 = t.step("g.circle", [A, G], "with centre A and distance AG describe a circle")
    H = t.tool("c.I2", [B, E, F], "H", "at the point B place a straight line BH equal to EF")
    k2 = t.step("g.circle", [B, H], "with centre B and distance BH describe a circle")
    d = P.dist(m["E"], m["F"])
    O = t.step("g.mark", [k1, k2, A, G, B, H], "mark O, where the circles cut one another", result=pt("O", *_cc(m["A"], d, m["B"], d)),
               free="either meeting of the circles: the same construction")
    oa = t.step("def.circle", [k1, A, G, O], "O is on the circle with centre A through G, so AO equals AG")
    oa = t.step("ax.trans", [oa, pick(G, eq([seg("A", "G")], [seg("E", "F")]))], "AG equals EF, so OA equals EF")
    ob = t.step("def.circle", [k2, B, H, O], "O is on the circle with centre B through H, so BO equals BH")
    ob = t.step("ax.trans", [ob, pick(H, eq([seg("B", "H")], [seg("E", "F")]))], "BH equals EF, so OB equals EF")
    # the diagonals through O, each bisected at O
    C = t.tool("c.I3", [t.produce(A, O, "produce AO beyond O"), A, O, O, A], "C", "from AO produced cut off OC equal to OA")
    D = t.tool("c.I3", [t.produce(B, O, "produce BO beyond O"), B, O, O, B], "D", "from BO produced cut off OD equal to OB")
    oc = pick(C, eq([seg("O", "C")], [seg("O", "A")]))
    od = pick(D, eq([seg("O", "D")], [seg("O", "B")]))
    for x, y in ((B, C), (C, D), (D, A)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    # AB parallel to CD
    v1 = t.step("I.15", [A, C, B, D, O], "AC and BD cut one another at O: the vertical angles AOB, COD are equal")
    t1 = t.step("I.4", [oc, od, v1], "AO, OB equal CO, OD and contain equal angles: the triangles AOB and COD are equal in every respect")
    a1 = pick(t1, eq([ang("O", "A", "B")], [ang("O", "C", "D")]))
    s1 = t.step("fig.same_angle", [O, A, B, C], "O is on AC, so the angle OAB is the angle CAB")
    s2 = t.step("fig.same_angle", [O, C, D, A], "O is on CA, so the angle OCD is the angle ACD")
    s3 = t.step("ax.trans", [s1, a1], "so the angle CAB equals the angle OCD")
    s4 = t.step("ax.trans", [s3, s2], "and so equals the angle ACD")
    p1 = t.step("I.27", [s4, B, A, C, D, A, C], "AC falls on AB and CD making the alternate angles BAC, ACD equal: AB is parallel to CD")
    # AD parallel to BC
    v2 = t.step("I.15", [A, C, D, B, O], "AC and DB cut one another at O: the vertical angles AOD, COB are equal")
    t2 = t.step("I.4", [oc, od, v2], "AO, OD equal CO, OB and contain equal angles: the triangles AOD and COB are equal in every respect")
    a2 = pick(t2, eq([ang("O", "A", "D")], [ang("O", "C", "B")]))
    s5 = t.step("fig.same_angle", [O, A, D, C], "O is on AC, so the angle OAD is the angle CAD")
    s6 = t.step("fig.same_angle", [O, C, B, A], "O is on CA, so the angle OCB is the angle ACB")
    s7 = t.step("ax.trans", [s5, a2], "so the angle CAD equals the angle OCB")
    s8 = t.step("ax.trans", [s7, s6], "and so equals the angle ACB")
    p2 = t.step("I.27", [s8, D, A, C, B, A, C], "AC falls on AD and CB making the alternate angles DAC, ACB equal: AD is parallel to BC")
    pg = t.step("def.parallelogram_from", [A, B, C, D, p1, p2], "ABCD has its opposite sides parallel: it is a parallelogram")
    # the angle at A is right
    e1 = t.step("ax.trans", [oa, ob], "OA and OB each equal EF, so they are equal")
    e2 = t.step("ax.trans", [od, e1], "OD equals OB, which equals OA")
    i1 = t.step("I.5", [e1], "OA equals OB, so the angles OAB, OBA are equal")
    i2 = t.step("I.5", [e2], "OD equals OA, so the angles OAD, ODA are equal")
    w = t.step("I.32.sum", [A, B, D], "the three angles of the triangle ABD together are two right angles")
    f1 = t.step("fig.same_angle", [D, B, A, O], "O is on BD, so the angle ABO is the angle ABD")
    f2 = t.step("fig.same_angle", [B, D, A, O], "O is on DB, so the angle ADO is the angle ADB")
    w = t.step("ax.subst", [w, f1], "so the angles BAD, ABO, ADB together are two right angles", out=ang("A", "B", "D"))
    w = t.step("ax.subst", [w, f2], "so the angles BAD, ABO, ADO together are two right angles", out=ang("A", "D", "B"))
    w = t.step("ax.subst", [w, i1], "the angle ABO equals the angle BAO", out=ang("A", "B", "O"))
    w = t.step("ax.subst", [w, i2], "the angle ADO equals the angle DAO", out=ang("A", "D", "O"))
    f3 = t.step("fig.ang_sum", [B, A, D, O], "AO is within the angle BAD: the angle BAD is the angles BAO, OAD together")
    w = t.step("ax.subst", [w, f3], "so twice the angle BAD is two right angles", out=ang("B", "A", "O"))
    ra = t.step("ax.halves", [w], "halves of equals: the angle BAD is a right angle")
    # the other angles
    q = t.step("I.34", [pg], "the opposite angles of the parallelogram ABCD are equal")
    rc = t.step("ax.trans", [pick(q, eq([ang("D", "A", "B")], [ang("B", "C", "D")])), ra], "the angle BCD equals the angle DAB, a right angle")
    i3 = t.step("I.29.int", [p2, A, D, B, C, A, B], "AB falls on the parallels AD, BC: the interior angles DAB, ABC on one side together are two right angles")
    i3 = t.step("ax.subst", [i3, ra], "the angle DAB is a right angle", out=ang("D", "A", "B"))
    rb = t.step("ax.cancel", [i3], "take away the right angle: the angle ABC is a right angle")
    rd = t.step("ax.trans", [pick(q, eq([ang("A", "B", "C")], [ang("C", "D", "A")])), rb], "the angle CDA equals the angle ABC, a right angle")
    oc2 = t.step("ax.trans", [oc, oa], "OC equals OA, which equals EF")
    od2 = t.step("ax.trans", [od, ob], "OD equals OB, which equals EF")
    t.step("g.state", [pg, ra, rb, rc, rd, oa, ob, oc2, od2],
           "ABCD is a parallelogram with its angles right, on the given side AB, and its centre O is at the distance EF from each vertex: it is the rectangle required")
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, [("diagonals_bisect", t)]
