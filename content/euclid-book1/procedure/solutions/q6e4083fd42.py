KIND = "relation"


def solve():
    A0, B0, C0 = (0.75, 0.7), (0.1, 0.2), (0.8, 0.2)
    ab, ac = math.dist(A0, B0), math.dist(A0, C0)
    k = ab / (ab + ac)        # the bisector of the angle A meets BC at E
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0),
         "D": pt("D", (B0[0] + C0[0]) / 2, (B0[1] + C0[1]) / 2),
         "E": pt("E", B0[0] + k * (C0[0] - B0[0]), B0[1] + k * (C0[1] - B0[1]))}
    g.update(segs("AB", "BC", "CA", "AE"))
    g.update(l1=P.line_fact("B", "D", "C"), l2=P.line_fact("B", "E", "C"),
             h1=gt([seg("A", "B")], [seg("A", "C")]), h2=eq([seg("B", "D")], [seg("D", "C")]),
             h3=eq([ang("B", "A", "E")], [ang("E", "A", "C")]),
             goal=P.norm(["line", "DEC"]))
    t, (A, B, C, D, E) = setup(g, *"ABCDE")
    # BE is greater than EC
    F = t.tool("c.I3.on", [B, A, A, C, t.g("h1")], "F", "AB is the greater: from AB cut off AF equal to AC")
    t.step("g.join", [E, F], "join EF")
    s1 = t.step("ax.common", [A, E], "AE is common to the triangles AFE and ACE")
    s2 = t.step("fig.same_angle", [B, A, E, F], "F is on AB, so the angle BAE is the angle FAE")
    s3 = t.step("ax.trans", [s2, t.g("h3")], "the angle BAE equals the angle EAC, so the angle FAE equals the angle EAC")
    k1 = t.step("I.4", [pick(F, eq([seg("A", "F")], [seg("A", "C")])), s1, s3],
                "AF, AE equal AC, AE and contain equal angles: the triangles AFE and ACE are equal in every respect")
    s4 = t.step("I.17", [A, B, C], "the angles ABC, ACB of the triangle ABC are together less than two right angles")
    s5 = t.step("I.13", [E, F, A, B], "EF stands on the straight line AB: the angles EFA, EFB together equal two right angles")
    s6 = t.step("fig.same_angle", [B, C, A, E], "E is on CB, so the angle ACB is the angle ACE")
    s7 = t.step("ax.trans", [s6, pick(k1, eq([ang("A", "F", "E")], [ang("A", "C", "E")]))],
                "the angle ACE equals the angle AFE, so the angle ACB equals the angle AFE")
    s8 = t.step("ax.subst", [s4, s5], "two right angles are the angles EFA, EFB together: so the angles ABC, ACB together are less than the angles EFA, EFB",
                result=gt([ang("E", "F", "A"), ang("E", "F", "B")], [ang("A", "B", "C"), ang("A", "C", "B")]))
    s9 = t.step("ax.subst", [s8, s7], "put the angle AFE for its equal ACB",
                result=gt([ang("E", "F", "A"), ang("E", "F", "B")], [ang("A", "B", "C"), ang("A", "F", "E")]))
    s10 = t.step("ax.cancel", [s9], "take the angle AFE from both: the angle EFB is greater than the angle ABC")
    s11 = t.step("fig.same_angle", [A, B, C, F], "F is on BA, so the angle ABC is the angle FBC")
    s12 = t.step("fig.same_angle", [C, B, F, E], "E is on BC, so the angle FBC is the angle FBE")
    s13 = t.step("ax.trans", [s11, s12], "so the angle ABC is the angle FBE")
    s14 = t.step("ax.subst", [s10, s13], "so the angle EFB is greater than the angle FBE",
                 result=gt([ang("E", "F", "B")], [ang("F", "B", "E")]))
    s15 = t.step("I.19", [s14], "in the triangle BFE the greater angle EFB has the greater side BE opposite it: BE is greater than FE")
    s16 = t.step("ax.subst", [s15, pick(k1, eq([seg("E", "F")], [seg("C", "E")]))], "FE equals EC, so BE is greater than EC",
                 result=gt([seg("B", "E")], [seg("C", "E")]))
    # so EC is less than half BC, which DC is
    s17 = t.step("ax.common", [E, C], "EC equals itself")
    s18 = t.step("ax.add_unequal", [s16, s17], "add EC to each: BE, EC together are greater than EC, EC together")
    s19 = t.step("fig.seg_sum", [B, E, C], "E is on BC: BC is BE, EC together")
    s20 = t.step("ax.subst", [s18, s19], "so BC is greater than EC twice", result=gt([seg("B", "C")], [seg("C", "E"), seg("C", "E")]))
    s21 = t.step("fig.seg_sum", [B, D, C], "D is on BC: BC is BD, DC together")
    s22 = t.step("ax.subst", [s20, s21], "so BD, DC together are greater than EC twice",
                 result=gt([seg("B", "D"), seg("C", "D")], [seg("C", "E"), seg("C", "E")]))
    s23 = t.step("ax.subst", [s22, t.g("h2")], "BD equals DC, so DC twice is greater than EC twice",
                 result=gt([seg("C", "D"), seg("C", "D")], [seg("C", "E"), seg("C", "E")]))
    s24 = t.step("ax.halves_unequal", [s23], "the halves are unequal in the same order: CD is greater than CE")
    t.step("ord.beyond", [C, E, D, s24, t.g("l2"), t.g("l1")],
           "E and D are both on CB, and CE is less than CD: E lies between C and D")
    return g, [("cut_off_the_less_side", t)]
