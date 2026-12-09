KIND = "relation"


def solve():
    # the triangle ABC with the angle BAC right (the hypothesis holds only then), D the middle point of BC;
    # PQ, beside the figure, is the straight line twice AD that the hypothesis speaks of
    B0, C0 = (0.18, 0.30), (0.86, 0.58)
    # A on the circle on BC as diameter: put A where the right angle falls
    D0 = ((B0[0] + C0[0]) / 2, (B0[1] + C0[1]) / 2)
    r = math.dist(B0, C0) / 2
    th = math.radians(118.0)
    A0 = (D0[0] + r * math.cos(th), D0[1] + r * math.sin(th))
    ad = math.dist(A0, D0)
    P0 = (0.12, 0.06)
    Q0 = (P0[0] + 2 * ad * math.cos(math.radians(8)), P0[1] + 2 * ad * math.sin(math.radians(8)))
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0),
         "P": pt("P", *P0), "Q": pt("Q", *Q0)}
    g.update(segs("AB", "AC", "BC", "AD", "PQ"))
    g.update(l1=P.line_fact("B", "D", "C"), h1=eq([seg("B", "D")], [seg("D", "C")]),
             h2=eq([seg("P", "Q")], [seg("A", "D"), seg("A", "D")]),
             h3=eq([P.sq("B", "A"), P.sq("A", "C")], [P.sq("P", "Q")]),
             goal=eq([ang("B", "A", "C")], ["R"]))
    t, (A, B, C, D, Pp, Q) = setup(g, *"ABCDPQ")
    ray = t.produce(A, D, "produce AD beyond D")
    E = t.tool("c.I3", [ray, A, D, A, D], "E", "from AD produced cut off DE equal to AD, so that AE is twice AD")
    t.step("g.join", [C, E], "join CE")
    eDE = pick(E, eq([seg("D", "E")], [seg("A", "D")]))
    v = t.step("I.15", [A, E, B, C, D], "AE and BC cut one another at D: the vertical angles ADB and EDC are equal")
    k = t.step("I.4", [eDE, t.g("h1"), v],
               "AD, DB equal ED, DC each to each and contain equal angles: the triangles ADB and EDC are equal in every respect")
    sAB = pick(k, eq([seg("A", "B")], [seg("C", "E")]))
    aB = pick(k, eq([ang("A", "B", "D")], [ang("D", "C", "E")]))
    x1 = t.step("fig.same_angle", [D, B, A, C], "C is on BD produced, so the angle ABC is the angle ABD")
    x2 = t.step("fig.same_angle", [D, C, E, B], "B is on CD produced, so the angle ECB is the angle ECD")
    x3 = t.step("ax.trans", [x1, aB], "so the angle ABC equals the angle DCE")
    x4 = t.step("ax.trans", [x3, x2], "and so equals the angle BCE")
    p1 = t.step("I.27", [x4, A, B, C, E, B, C], "BC falls on AB and CE making the alternate angles ABC and BCE equal: AB is parallel to CE")
    i1 = t.step("I.29.int", [p1, A, B, C, E, A, C],
                "AC falls on the parallels AB and EC: the interior angles BAC and ACE on the same side together equal two right angles")
    # AE is twice AD, so its square is the square on twice AD
    s1 = t.step("fig.seg_sum", [A, D, E], "D is on AE: AE is AD and DE together")
    s2 = t.step("ax.subst", [s1, eDE], "DE equals AD: so AE is twice AD", out=seg("D", "E"))
    s3 = t.step("ax.trans", [s2, t.g("h2")], "PQ is twice AD too: so AE equals PQ")
    s4 = t.step("lem.sq_of_equal", [s3], "AE equals PQ, so the squares on them are equal")
    s5 = t.step("ax.trans", [t.g("h3"), s4], "so the squares on BA, AC together equal the square on AE")
    s6 = t.step("lem.sq_of_equal", [sAB], "AB equals CE, so the squares on them are equal")
    s7 = t.step("ax.subst", [s5, s6], "put the square on CE for the equal square on AB: the squares on AC, CE together equal the square on AE",
                out=P.sq("A", "B"))
    r1 = t.step("I.48", [s7], "the square on AE equals the squares on AC and CE: so the angle ACE is a right angle")
    s8 = t.step("ax.subst", [i1, r1], "the angle ACE is a right angle: so the angle BAC and a right angle together equal two right angles",
                out=ang("A", "C", "E"))
    t.step("ax.cancel", [s8], "take one right angle from both: the angle BAC is a right angle")
    return g, [("parallelogram_and_I48", t)]
