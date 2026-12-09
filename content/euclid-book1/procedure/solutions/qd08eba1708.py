KIND = "relation"


def solve():
    # an equilateral triangle ABC; AD perpendicular to BC, D on BC
    g = place([("A", (0.5, 0.5 + 0.8 * 3 ** 0.5 / 2)), ("B", (0.1, 0.5)), ("C", (0.9, 0.5)), ("D", (0.5, 0.5))], 11.0)
    g.update(segs("AB", "BC", "CA", "AD"))
    S = P.sq
    g.update(l1=P.line_fact("B", "D", "C"),
             h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "A")]),
             h3=eq([ang("A", "D", "B")], ["R"]),
             goal=eq([S("A", "D")], [S("B", "D"), S("B", "D"), S("B", "D")]))
    t, (A, B, C, D) = setup(g, *"ABCD")
    # D bisects BC
    e = t.step("ax.trans", [t.g("h1"), t.g("h2")], "AB and CA both equal BC, so AB equals AC")
    s = t.step("I.13", [A, D, B, C], "AD stands on BC at D: the angles ADB, ADC together equal two right angles")
    s = t.step("ax.subst", [s, t.g("h3")], "the angle ADB is a right angle", out=ang("A", "D", "B"))
    rC = t.step("ax.cancel", [s], "take one right angle from both: the angle ADC is a right angle")
    r = t.step("ax.trans", [t.g("h3"), rC], "the angles ADB, ADC are right angles, so they are equal")
    b = t.step("I.5", [e], "AB equals AC, so the angles ABC, ACB at the base are equal")
    y1 = t.step("fig.same_angle", [C, B, A, D], "D is on BC, so the angle ABD is the angle ABC")
    y2 = t.step("fig.same_angle", [B, C, A, D], "D is on CB, so the angle ACD is the angle ACB")
    b = t.step("ax.subst", [b, y1], "so the angle ABD equals the angle ACB", out=ang("A", "B", "C"))
    b = t.step("ax.subst", [b, y2], "and so equals the angle ACD", out=ang("A", "C", "B"))
    c = t.step("ax.common", [A, D], "AD is common to the triangles ABD, ACD")
    k = t.step("I.26", [r, b, c, A, B, D, A, C, D],
               "the triangles ABD, ACD have the angles at D and at B, C equal, and the side AD opposite the equal angles at B, C common: so BD equals DC")
    eBD = pick(k, eq([seg("B", "D")], [seg("C", "D")]))
    # the square on BC is four times the square on BD
    f = square_on_line_four_times_square_on_half(t, B, C, D, eBD, "D bisects BC: the square on BC is four times the square on BD", away=A)
    q = t.step("I.47", [t.g("h3")], "ABD is right-angled at D: the square on AB equals the squares on AD, BD")
    e1 = t.step("lem.sq_of_equal", [t.g("h1")], "AB equals BC, so the squares on them are equal")
    q = t.step("ax.subst", [q, e1], "put the square on BC for the square on AB", out=S("A", "B"))
    q = t.step("ax.subst", [q, f], "the square on BC is four times the square on BD: so the squares on AD, BD together are four times the square on BD",
               out=S("B", "C"))
    t.step("ax.cancel", [q], "take the square on BD from both: the square on AD is three times the square on BD")
    return g, [("I.47", t)]
