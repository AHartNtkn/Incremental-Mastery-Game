KIND = "construction"


def solve():
    # the triangle ABC right-angled at C, the angle CAB three times the angle ABC (so ABC is the smaller)
    C0, B0 = (0.10, 0.22), (0.90, 0.22)
    A0 = (C0[0], C0[1] + (B0[0] - C0[0]) * math.tan(math.radians(22.5)))
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0)}
    g.update(segs("AB", "BC", "CA"))
    g.update(h1=eq([ang("A", "C", "B")], ["R"]),
             h2=eq([ang("C", "A", "B")], [ang("A", "B", "C"), ang("A", "B", "C"), ang("A", "B", "C")]))
    g["goal"] = [eq([ang("A", "B", "X")], [ang("X", "B", "Y")]), eq([ang("X", "B", "Y")], [ang("Y", "B", "C")])]
    t, (A, B, C) = setup(g, *"ABC")
    aB = ang("A", "B", "C")
    # the angle at A less two thirds of a right angle (the angle of an equilateral triangle) is a third of the angle B
    E = t.tool("c.I1", [A, C], "E", "on AC describe the equilateral triangle ACE, on the side of AC towards B")
    t.step("g.join", [A, E], "join AE")
    t.step("g.join", [C, E], "join CE")
    eAE, eCE = pick(E, eq([seg("A", "E")], [seg("A", "C")])), pick(E, eq([seg("C", "E")], [seg("A", "C")]))
    q1 = t.step("I.5", [eAE], "AE equals AC, so the angles ACE and AEC at the base of the triangle ACE are equal")
    q2 = t.step("I.5", [eCE], "CE equals CA, so the angles CAE and CEA at the base of the triangle ACE are equal")
    q3 = t.step("I.32.sum", [A, C, E], "the three angles of the triangle ACE together equal two right angles")
    q4 = t.step("ax.subst", [q3, q1], "put the angle AEC for the equal angle ACE", out=ang("A", "C", "E"))
    q5 = t.step("ax.subst", [q4, q2], "put the angle CAE for one of the equal angles AEC", out=ang("A", "E", "C"))
    q5 = t.step("ax.subst", [q5, q2], "and for the other: three times the angle CAE equals two right angles", out=ang("A", "E", "C"))
    # a right angle is four times the angle B
    r1 = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together equal two right angles")
    r2 = t.step("ax.subst", [r1, t.g("h1")], "the angle ACB is a right angle", out=ang("A", "C", "B"))
    r3 = t.step("ax.cancel", [r2], "take one right angle from both: the angles CAB and ABC together equal a right angle")
    r4 = t.step("ax.subst", [r3, t.g("h2")], "the angle CAB is three times the angle ABC: so a right angle is four times the angle ABC",
                out=ang("C", "A", "B"))
    r5 = t.step("ax.doubles", [r4], "doubles of equals are equal: two right angles are eight times the angle ABC")
    # three times the angle EAB is the angle B
    w = t.step("fig.ang_sum", [C, A, B, E], "AE falls within the angle CAB: the angle CAB is the angles CAE and EAB together")
    w2 = t.step("ax.add", [w, w], "add equals to equals: twice the angle CAB is twice the angles CAE, EAB",
                result=eq([ang("C", "A", "B")] * 2, [ang("C", "A", "E"), ang("E", "A", "B")] * 2))
    w3 = t.step("ax.add", [w2, w], "and again: three times the angle CAB is three times the angles CAE, EAB",
                result=eq([ang("C", "A", "B")] * 3, [ang("C", "A", "E"), ang("E", "A", "B")] * 3))
    w4 = t.step("ax.subst", [w3, q5], "three times the angle CAE is two right angles: so three times CAB is two right angles and three times EAB",
                out=ang("C", "A", "E"))
    h2 = t.g("h2")
    h3 = t.step("ax.add", [h2, h2], "add equals to equals: twice the angle CAB is six times the angle ABC",
                result=eq([ang("C", "A", "B")] * 2, [aB] * 6))
    h4 = t.step("ax.add", [h3, h2], "and again: three times the angle CAB is nine times the angle ABC",
                result=eq([ang("C", "A", "B")] * 3, [aB] * 9))
    w5 = t.step("ax.trans", [h4, w4], "so nine times the angle ABC equals two right angles and three times the angle EAB")
    w6 = t.step("ax.subst", [w5, r5], "two right angles are eight times the angle ABC: so nine times ABC is eight times ABC and three times EAB",
                out="R")
    w7 = t.step("ax.cancel", [w6], "take eight times the angle ABC from both: the angle ABC is three times the angle EAB")
    # set off the angle EAB at B three times
    X = free_point(t, "c.I23", [B, A, B, A, E], "X",
                   "at B on BA make the angle ABX equal to the angle EAB, within the angle ABC")
    t.step("g.join", [B, X], "join BX")
    Y = free_point(t, "c.I23", [B, X, B, A, E], "Y", "at B on BX make the angle XBY equal to the angle EAB, within the angle XBC")
    t.step("g.join", [B, Y], "join BY")
    fX = pick(X, P.one_fact(X.value))
    fY = pick(Y, P.one_fact(Y.value))
    a1 = t.step("ax.trans", [fX, fY], "the angles ABX and XBY each equal the angle EAB, so they are equal")
    v1 = t.step("fig.ang_sum", [A, B, C, X], "BX falls within the angle ABC: the angle ABC is the angles ABX and XBC together")
    v2 = t.step("fig.ang_sum", [X, B, C, Y], "BY falls within the angle XBC: the angle XBC is the angles XBY and YBC together")
    v3 = t.step("ax.subst", [v1, v2], "so the angle ABC is the angles ABX, XBY, YBC together", out=ang("X", "B", "C"))
    v4 = t.step("ax.subst", [v3, fX], "the angle ABX equals the angle EAB", out=ang("A", "B", "X"))
    v5 = t.step("ax.subst", [v4, fY], "and the angle XBY equals the angle EAB: so the angle ABC is twice EAB with the angle YBC",
                out=ang("X", "B", "Y"))
    v6 = t.step("ax.trans", [w7, v5], "and the angle ABC is three times EAB: so three times EAB is twice EAB with the angle YBC")
    v7 = t.step("ax.cancel", [v6], "take twice the angle EAB from both: the angle YBC equals the angle EAB")
    t.step("ax.trans", [fY, v7], "the angles XBY and YBC each equal the angle EAB, so they are equal: BX and BY trisect the angle ABC")
    return g, [("equilateral_triangle_on_the_leg", t)]
