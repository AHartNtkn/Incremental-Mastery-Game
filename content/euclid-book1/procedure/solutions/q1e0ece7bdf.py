KIND = "relation"


def solve():
    # ABCD with the angle 73 degrees at A and 81 degrees at B and at D (so 125 at C): AB and DC meet beyond
    # B and C at E, AD and BC beyond D and C at F
    def turn(v, a):
        return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))

    def meet(p, u, q, w):
        k = P.cross(P.sub(q, p), w) / P.cross(u, w)
        return (p[0] + k * u[0], p[1] + k * u[1])
    A0, B0 = (0.12, 0.14), (0.5, 0.12)
    ab = P.sub(B0, A0)
    u = turn(ab, math.radians(73))
    D0 = (A0[0] + 0.3 * u[0] / math.hypot(*u), A0[1] + 0.3 * u[1] / math.hypot(*u))
    C0 = meet(B0, turn(P.sub(A0, B0), math.radians(-81)), D0, turn(P.sub(A0, D0), math.radians(81)))
    E0 = meet(A0, ab, D0, P.sub(C0, D0))
    F0 = meet(A0, P.sub(D0, A0), B0, P.sub(C0, B0))
    g = {k: pt(k, *v) for k, v in zip("ABCDEF", (A0, B0, C0, D0, E0, F0))}
    g.update(segs("AE", "DE", "AF", "BF"))
    g.update(l1=P.line_fact("A", "B", "E"), l2=P.line_fact("D", "C", "E"),
             l3=P.line_fact("A", "D", "F"), l4=P.line_fact("B", "C", "F"),
             h1=eq([ang("A", "B", "C")], [ang("A", "D", "C")]),
             goal=eq([ang("A", "E", "D")], [ang("A", "F", "B")]))
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    # the triangles ADE and ABF: the angle at A common, the angles at D and B equal
    s1 = t.step("fig.same_angle", [C, D, A, E], "E is on DC produced, so the angle ADE is the angle ADC")
    s2 = t.step("fig.same_angle", [C, B, A, F], "F is on BC produced, so the angle ABF is the angle ABC")
    s3 = t.step("ax.trans", [s1, t.g("h1")], "the angle ADC equals the angle ABC: so the angle ADE equals the angle ABC")
    s4 = t.step("ax.trans", [s3, s2], "and so equals the angle ABF")
    s5 = t.step("fig.same_angle", [B, A, D, E], "E is on AB produced, so the angle DAE is the angle DAB")
    s6 = t.step("fig.same_angle", [D, A, B, F], "F is on AD produced, so the angle BAF is the angle BAD")
    s7 = t.step("ax.trans", [s5, s6], "so the angle DAE of the triangle ADE equals the angle BAF of the triangle ABF")
    s8 = t.step("ax.add", [s4, s7], "add the equal angles at A: the angles ADE, DAE together equal the angles ABF, BAF together",
                result=eq([ang("A", "D", "E"), ang("D", "A", "E")], [ang("A", "B", "F"), ang("B", "A", "F")]))
    s9 = t.step("I.32.sum", [A, D, E], "the three angles of the triangle ADE together equal two right angles")
    s10 = t.step("I.32.sum", [A, B, F], "the three angles of the triangle ABF together equal two right angles")
    s11 = t.step("ax.trans", [s9, s10], "both equal two right angles: the three angles of ADE together equal the three angles of ABF together")
    t.step("ax.subtract", [s11, s8],
           "take the equal angles at A and D, and at A and B, from both: the remaining angles AED and AFB are equal",
           result=eq([ang("A", "E", "D")], [ang("A", "F", "B")]))
    return g, [("angle_sum", t)]
