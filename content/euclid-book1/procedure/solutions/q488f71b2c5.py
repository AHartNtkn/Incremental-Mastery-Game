KIND = "relation"


def solve():
    # the given point A and the given straight line BC, A off it
    g = place([("A", (0.43, 0.42)), ("B", (0.0, 0.0)), ("C", (1.0, 0.0))], -9.0)
    g.update(segs("BC"))
    t, (A, B, C) = setup(g, "A", "B", "C")
    sBC = t.g("sBC")
    m = t.coords
    at = lambda u: [m["B"][0] + u * (m["C"][0] - m["B"][0]), m["B"][1] + u * (m["C"][1] - m["B"][1])]
    E = t.step("g.point", [sBC, B, C], "take any point E on the straight line BC", result={"pt": "E", "at": at(0.18)})
    t.step("g.join", [A, E], "join AE, a straight line drawn from A to BC")
    k = t.step("g.circle", [A, E], "with centre A and distance AE describe a circle")
    # the second meeting of the circle with BC
    a_, e_ = m["A"], m["E"]
    b_, c_ = m["B"], m["C"]
    d = P.sub(c_, b_)
    u = -2 * P.dot(P.sub(e_, a_), d) / P.dot(d, d)
    F = t.step("g.mark", [k, sBC, A, E, B, C], "mark F, where the circle cuts BC again",
               result={"pt": "F", "at": [e_[0] + u * d[0], e_[1] + u * d[1]]})
    t.step("g.join", [A, F], "join AF")
    eF = t.step("def.circle", [k, A, E, F], "F is on the circle with centre A through E: AF equals AE, so two equal straight lines AE, AF are drawn from A to BC")
    G = t.step("g.point", [sBC, B, C], "take any other point G on BC", result={"pt": "G", "at": at(0.93)})
    t.step("g.join", [A, G], "join AG")
    sup = eq([seg("A", "G")], [seg("A", "E")])
    fig = {n: pt(n, *m[n]) for n in "ABCEFG"}
    fig.update(segs("BC", "AE", "AF", "AG"))

    def argue(sub, s_, args):
        A_, E_, F_, G_ = (sub.g(x) for x in "AEFG")
        e1 = sub.step("ax.trans", [args[0], s_], "AF and AG would both equal AE, so AF would equal AG")
        a1 = sub.step("I.5", [args[0]], "AF equals AE, so the angles AFE and AEF at the base of the triangle AEF are equal")
        a2 = sub.step("I.5", [e1], "AF equals AG, so the angles AFG and AGF at the base of the triangle AFG are equal")
        r = sub.step("I.13", [A_, F_, E_, G_], "AF stands on the straight line EG at F: the angles AFE, AFG together equal two right angles")
        r1 = sub.step("ax.subst", [r, a1], "put the angle AEF for the angle AFE", out=ang("A", "F", "E"))
        r2 = sub.step("ax.subst", [r1, a2], "put the angle AGF for the angle AFG: the angles AEF, AGF together equal two right angles",
                      out=ang("A", "F", "G"))
        b1 = sub.step("fig.same_angle", [G_, E_, A_, F_], "F is on EG, so the angle AEF is the angle AEG")
        b2 = sub.step("fig.same_angle", [E_, G_, A_, F_], "F is on GE, so the angle AGF is the angle AGE")
        r3 = sub.step("ax.subst", [r2, b1], "so the angles AEG, AGF together equal two right angles", out=ang("A", "E", "F"))
        r4 = sub.step("ax.subst", [r3, b2], "and the angles AEG, AGE together equal two right angles", out=ang("A", "G", "F"))
        lt = sub.step("I.17", [A_, E_, G_], "but the angles AEG, AGE of the triangle AEG are together less than two right angles")
        sub.step("ax.absurd", [r4, lt], "the angles AEG, AGE cannot both equal and be less than two right angles: impossible")
    t.suppose(sup, fig, [eF], "suppose AG, a third straight line from A to BC, were also equal to AE", argue)
    g["goal"] = [eq([seg("A", "F")], [seg("A", "E")]), ["not", sup]]
    return g, [("equal_base_angles", t)]
