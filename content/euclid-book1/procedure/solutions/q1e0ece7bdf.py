KIND = "relation"

# The quadrilateral ABCD has the angles at B and D equal. AB and DC meet beyond B and C where the angles at B
# and C together are greater than two right angles (and then AD and BC meet beyond D and C, the angle at D
# being the angle at B); where they are less, AB and DC meet beyond A and D, and AD and BC beyond A and B. (Where
# they are two right angles, AB is parallel to DC and AD to BC, and the lines do not meet.) Two figures, two
# traces.


def _figure(a_deg, b_deg):
    def turn(v, a):
        return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))

    def meet(p, u, q, w):
        k = P.cross(P.sub(q, p), w) / P.cross(u, w)
        return (p[0] + k * u[0], p[1] + k * u[1])
    A0, B0 = ((0.12, 0.14), (0.5, 0.12)) if a_deg < 90 else ((0.5, 0.5), (0.86, 0.47))
    ab = P.sub(B0, A0)
    u = turn(ab, math.radians(a_deg))
    D0 = (A0[0] + 0.3 * u[0] / math.hypot(*u), A0[1] + 0.3 * u[1] / math.hypot(*u))
    C0 = meet(B0, turn(P.sub(A0, B0), math.radians(-b_deg)), D0, turn(P.sub(A0, D0), math.radians(b_deg)))
    E0 = meet(A0, ab, D0, P.sub(C0, D0))
    F0 = meet(A0, P.sub(D0, A0), B0, P.sub(C0, B0))
    g = {k: pt(k, *v) for k, v in zip("ABCDEF", (A0, B0, C0, D0, E0, F0))}
    g.update(segs("AB", "BC", "CD", "DA"))
    if P.dot(P.sub(E0, A0), ab) > 0:
        # AB, DC produced beyond B, C to E; AD, BC beyond D, C to F
        g.update(segs("BE", "CE", "DF", "CF"))
        g.update(l1=P.line_fact("A", "B", "E"), l2=P.line_fact("D", "C", "E"),
                 l3=P.line_fact("A", "D", "F"), l4=P.line_fact("B", "C", "F"))
    else:
        # BA, CD produced beyond A, D to E; DA, CB beyond A, B to F
        g.update(segs("AE", "DE", "AF", "BF"))
        g.update(l1=P.line_fact("B", "A", "E"), l2=P.line_fact("C", "D", "E"),
                 l3=P.line_fact("D", "A", "F"), l4=P.line_fact("C", "B", "F"))
    g.update(h1=eq([ang("A", "B", "C")], [ang("A", "D", "C")]),
             goal=eq([ang("A", "E", "D")], [ang("A", "F", "B")]))
    return g


def _trace(a_deg, b_deg):
    g = _figure(a_deg, b_deg)
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    beyond_b = P.dot(P.sub(t.coords["E"], t.coords["A"]), P.sub(t.coords["B"], t.coords["A"])) > 0
    t.step("rec.ray", [A, B, E], "E lies on AB produced beyond B (and F on AD produced beyond D)" if beyond_b else
           "E lies on BA produced beyond A (and F on DA produced beyond A)",
           decision=(["same", "opposite"], "whether AB and DC meet beyond B and C or beyond A and D"))
    # the triangles ADE and ABF: the angles at D and B equal, the angles at A equal
    if beyond_b:
        s1 = t.step("fig.same_angle", [C, D, A, E], "E is on DC produced, so the angle ADE is the angle ADC")
        s2 = t.step("fig.same_angle", [C, B, A, F], "F is on BC produced, so the angle ABF is the angle ABC")
        s3 = t.step("ax.trans", [s1, t.g("h1")], "the angle ADC equals the angle ABC: so the angle ADE equals the angle ABC")
        s4 = t.step("ax.trans", [s3, s2], "and so equals the angle ABF")
        s5 = t.step("fig.same_angle", [B, A, D, E], "E is on AB produced, so the angle DAE is the angle DAB")
        s6 = t.step("fig.same_angle", [D, A, B, F], "F is on AD produced, so the angle BAF is the angle BAD")
        s7 = t.step("ax.trans", [s5, s6], "so the angle DAE of the triangle ADE equals the angle BAF of the triangle ABF")
    else:
        s1 = t.step("I.13", [A, D, C, E], "AD stands on the straight line CE: the angles ADC, ADE together equal two right angles")
        s2 = t.step("I.13", [A, B, C, F], "AB stands on the straight line CF: the angles ABC, ABF together equal two right angles")
        s3 = t.step("ax.trans", [s1, s2], "so the angles ADC, ADE together equal the angles ABC, ABF together")
        s4 = t.step("ax.subtract", [s3, t.g("h1")], "take the equal angles ADC and ABC from both: the angle ADE equals the angle ABF",
                    result=eq([ang("A", "D", "E")], [ang("A", "B", "F")]))
        s7 = t.step("I.15", [D, F, E, B, A], "the straight lines DF and EB cut one another at A: the vertical angles DAE and FAB are equal")
    s8 = t.step("ax.add", [s4, s7], "add the equal angles at A: the angles ADE, DAE together equal the angles ABF, BAF together",
                result=eq([ang("A", "D", "E"), ang("D", "A", "E")], [ang("A", "B", "F"), ang("B", "A", "F")]))
    s9 = t.step("I.32.sum", [A, D, E], "the three angles of the triangle ADE together equal two right angles")
    s10 = t.step("I.32.sum", [A, B, F], "the three angles of the triangle ABF together equal two right angles")
    s11 = t.step("ax.trans", [s9, s10], "both equal two right angles: the three angles of ADE together equal the three angles of ABF together")
    t.step("ax.subtract", [s11, s8],
           "take the equal angles at A and D, and at A and B, from both: the remaining angles AED and AFB are equal",
           result=eq([ang("A", "E", "D")], [ang("A", "F", "B")]))
    return g, t


def solve():
    # 73 degrees at A and 81 at B and D (125 at C: B and C together greater than two right angles); and 136 at
    # A, 71 at B and D (82 at C: B and C together less)
    g, t1 = _trace(73, 81)
    _, t2 = _trace(136, 71)
    return g, [("angle_sum", t1), ("angle_sum", t2)]
