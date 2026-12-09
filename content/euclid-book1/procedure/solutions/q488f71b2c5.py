KIND = "relation"

# The given point A and the given straight line BC, A off it. From A two equal straight lines AE, AF are drawn to BC
# (the circle with centre A through any point E of BC cuts it again at F), and no third: a straight line AG to any
# other point G of BC equal to AE is impossible. Where G falls decides the argument, so each place is its own figure:
# G without EF (beyond F; beyond E is the same with E and F exchanged) and G within EF.


def _trace(u_g, within):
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
    G = t.step("g.point", [sBC, B, C], "take any other point G on BC", result={"pt": "G", "at": at(u_g)})
    t.step("g.join", [A, G], "join AG")
    t.plan(["without EF", "within EF"], "within EF" if within else "without EF", "where G lies on BC with respect to E and F",
           "G lies between E and F" if within else "G lies beyond F, so F is between E and G")
    sup = eq([seg("A", "G")], [seg("A", "E")])
    fig = {n: pt(n, *m[n]) for n in "ABCEFG"}
    fig.update(segs("BC", "AE", "AF", "AG"))

    def without(sub, s_, args):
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

    def inside(sub, s_, args):
        A_, E_, F_, G_ = (sub.g(x) for x in "AEFG")
        e1 = sub.step("ax.trans", [args[0], s_], "AF and AG would both equal AE, so AF would equal AG")
        a1 = sub.step("I.5", [s_], "AG equals AE, so the angles AGE and AEG at the base of the triangle AEG are equal")
        a2 = sub.step("I.5", [e1], "AG equals AF, so the angles AGF and AFG at the base of the triangle AGF are equal")
        r = sub.step("I.13", [A_, G_, E_, F_], "AG stands on the straight line EF at G: the angles AGE, AGF together equal two right angles")
        r1 = sub.step("ax.subst", [r, a1], "put the angle AEG for the angle AGE", out=ang("A", "G", "E"))
        r2 = sub.step("ax.subst", [r1, a2], "put the angle AFG for the angle AGF: the angles AEG, AFG together equal two right angles",
                      out=ang("A", "G", "F"))
        b1 = sub.step("fig.same_angle", [F_, E_, A_, G_], "G is on EF, so the angle AEG is the angle AEF")
        b2 = sub.step("fig.same_angle", [E_, F_, A_, G_], "G is on FE, so the angle AFG is the angle AFE")
        r3 = sub.step("ax.subst", [r2, b1], "so the angles AEF, AFG together equal two right angles", out=ang("A", "E", "G"))
        r4 = sub.step("ax.subst", [r3, b2], "and the angles AEF, AFE together equal two right angles", out=ang("A", "F", "G"))
        lt = sub.step("I.17", [A_, E_, F_], "but the angles AEF, AFE of the triangle AEF are together less than two right angles")
        sub.step("ax.absurd", [r4, lt], "the angles AEF, AFE cannot both equal and be less than two right angles: impossible")

    carried = [eF]
    t.suppose(sup, fig, carried, "suppose AG, a third straight line from A to BC, were also equal to AE", inside if within else without)
    return g, t


def solve():
    g, t1 = _trace(0.93, False)
    g["goal"] = [eq([seg("A", "F")], [seg("A", "E")]), ["not", eq([seg("A", "G")], [seg("A", "E")])]]
    _, t2 = _trace(0.5, True)
    t2.goal = g["goal"]
    return g, [("equal_base_angles", t1), ("equal_base_angles_within", t2)]
