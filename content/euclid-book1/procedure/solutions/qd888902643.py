KIND = "relation"


def solve():
    # two parallelograms ABCD and AECF with the opposite corners A, C in common; their centre O is not named:
    # the solution finds it
    g = {"A": pt("A", 0.1, 0.5), "C": pt("C", 0.9, 0.5),
         "B": pt("B", 0.38, 0.2), "D": pt("D", 0.62, 0.8),
         "E": pt("E", 0.71, 0.27), "F": pt("F", 0.29, 0.73)}
    g.update(segs("AB", "BC", "CD", "DA", "AE", "EC", "CF", "FA"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=["pg", P.fig_name("pg", "AECF")],
             goal=["pg", P.fig_name("pg", "BEDF")])
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    t.step("g.join", [A, C], "join AC, the diagonal the two parallelograms share")
    bd = t.step("g.join", [B, D], "join BD, the other diagonal of ABCD")
    ac = t.segs["AC"]
    O = t.step("g.mark", [ac, bd, A, C, B, D], "mark O, where the diagonals AC and BD cut", result={"pt": "O", "at": [0.5, 0.5]})
    eAO, eBO = parallelogram_diagonals_bisect_one_another(t, t.g("h1"), A, B, C, D, O, "the diagonals of the parallelogram ABCD bisect one another")
    t.step("g.join", [E, O], "join EO")
    t.step("g.join", [O, F], "join OF")
    t.step("g.join", [B, E], "join BE")
    t.step("g.join", [E, D], "join ED")
    t.step("g.join", [D, F], "join DF")
    t.step("g.join", [F, B], "join FB: the four remaining corners make the figure BEDF")
    s1 = t.step("I.34", [t.g("h2")], "the opposite sides of the parallelogram AECF are equal: AE equals CF")
    p1 = t.step("def.parallelogram", [t.g("h2")], "AECF is a parallelogram, so AE is parallel to CF", result=P.par("AE", "CF"))
    s2 = t.step("I.29.alt", [p1, E, A, C, F, A, C], "AC falls on the parallels AE, CF: the alternate angles EAC, ACF are equal")
    x1 = t.step("fig.same_angle", [C, A, E, O], "O is on AC, so the angle EAC is the angle EAO")
    x2 = t.step("fig.same_angle", [A, C, F, O], "O is on CA, so the angle ACF is the angle OCF")
    y1 = t.step("ax.trans", [x1, s2], "so the angle EAO equals the angle ACF")
    y2 = t.step("ax.trans", [y1, x2], "and so the angle EAO equals the angle OCF")
    k = t.step("I.4", [eAO, pick(s1, eq([seg("A", "E")], [seg("C", "F")])), y2],
               "AO, AE equal CO, CF and contain equal angles: the triangles AOE and COF are equal in every respect")
    eEO = pick(k, eq([seg("E", "O")], [seg("F", "O")]))
    s3 = t.step("def.parallelogram", [t.g("h2")], "AECF is a parallelogram, so AF is parallel to EC", result=P.par("AF", "CE"))
    s4 = t.step("I.29.alt", [s3, F, A, C, E, A, C], "AC falls on the parallels AF, EC: the alternate angles FAC, ACE are equal")
    x3 = t.step("fig.same_angle", [C, A, F, O], "O is on AC, so the angle FAC is the angle FAO")
    x4 = t.step("fig.same_angle", [A, C, E, O], "O is on CA, so the angle ACE is the angle OCE")
    y3 = t.step("ax.trans", [x3, s4], "so the angle FAO equals the angle ACE")
    y4 = t.step("ax.trans", [y3, x4], "and so the angle FAO equals the angle OCE")
    k0 = t.step("I.4", [eAO, pick(s1, eq([seg("A", "F")], [seg("C", "E")])), y4],
                "AO, AF equal CO, CE and contain equal angles: the triangles AOF and COE are equal in every respect")
    # the angles at O: BOE equals DOF, and BOF equals DOE
    v1 = t.step("I.15", [A, C, B, D, O], "AC and BD cut at O: the vertical angles AOB, COD are equal")
    u1 = t.step("fig.ang_sum", [A, O, E, B], "OB is within the angle AOE: the angle AOE is the angles AOB, BOE together")
    u2 = t.step("fig.ang_sum", [C, O, F, D], "OD is within the angle COF: the angle COF is the angles COD, DOF together")
    u3 = t.step("ax.subst", [u1, pick(k, eq([ang("A", "O", "E")], [ang("C", "O", "F")]))],
                "the angle AOE equals the angle COF, so the angle COF is the angles AOB, BOE together",
                result=eq([ang("C", "O", "F")], [ang("A", "O", "B"), ang("B", "O", "E")]))
    u4 = t.step("ax.trans", [u3, u2], "so the angles AOB, BOE together equal the angles COD, DOF together")
    u5 = t.step("ax.subtract", [u4, v1], "take away the equal angles AOB, COD: the angle BOE equals the angle DOF",
                result=eq([ang("B", "O", "E")], [ang("D", "O", "F")]))
    u6 = t.step("fig.ang_sum", [B, O, F, A], "OA is within the angle BOF: the angle BOF is the angles BOA, AOF together")
    u7 = t.step("fig.ang_sum", [D, O, E, C], "OC is within the angle DOE: the angle DOE is the angles DOC, COE together")
    u8 = t.step("ax.add", [v1, pick(k0, eq([ang("A", "O", "F")], [ang("C", "O", "E")]))],
                "add the equal angles AOF, COE to the equal angles AOB, COD: the angles AOB, AOF together equal the angles COD, COE together",
                result=eq([ang("A", "O", "B"), ang("A", "O", "F")], [ang("C", "O", "D"), ang("C", "O", "E")]))
    u9 = t.step("ax.trans", [u6, u8], "so the angle BOF equals the angles COD, COE together")
    u10 = t.step("ax.trans", [u9, u7], "and so the angle BOF equals the angle DOE")
    # BEDF: the triangles on BD
    k1 = t.step("I.4", [eBO, eEO, u5], "BO, OE equal DO, OF and contain equal angles: the triangles BOE and DOF are equal in every respect")
    z1 = t.step("fig.same_angle", [D, B, E, O], "O is on BD, so the angle OBE is the angle DBE")
    z2 = t.step("fig.same_angle", [B, D, F, O], "O is on DB, so the angle ODF is the angle BDF")
    w1 = t.step("ax.trans", [z1, pick(k1, eq([ang("O", "B", "E")], [ang("O", "D", "F")]))], "so the angle DBE equals the angle ODF")
    w2 = t.step("ax.trans", [w1, z2], "and so the alternate angles DBE, BDF are equal")
    q1 = t.step("I.27", [w2, E, B, D, F, B, D], "BD falls on BE and DF making the alternate angles equal: BE is parallel to DF")
    k2 = t.step("I.4", [eBO, pick(k0, eq([seg("F", "O")], [seg("E", "O")])), u10],
                "BO, OF equal DO, OE and contain equal angles: the triangles BOF and DOE are equal in every respect")
    z3 = t.step("fig.same_angle", [D, B, F, O], "O is on BD, so the angle OBF is the angle DBF")
    z4 = t.step("fig.same_angle", [B, D, E, O], "O is on DB, so the angle ODE is the angle BDE")
    w3 = t.step("ax.trans", [z3, pick(k2, eq([ang("O", "B", "F")], [ang("O", "D", "E")]))], "so the angle DBF equals the angle ODE")
    w4 = t.step("ax.trans", [w3, z4], "and so the alternate angles DBF, BDE are equal")
    q2 = t.step("I.27", [w4, F, B, D, E, B, D], "BD falls on BF and DE making the alternate angles equal: BF is parallel to DE")
    t.step("def.parallelogram_from", [B, E, D, F, q1, q2], "both pairs of opposite sides of BEDF are parallel: BEDF is a parallelogram")
    return g, [("diagonals", t)]
