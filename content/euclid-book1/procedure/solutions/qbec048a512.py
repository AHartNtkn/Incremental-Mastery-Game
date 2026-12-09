KIND = "relation"


def solve():
    # the circle with centre A; B within it; CD through B at right angles to AB, its ends on the circumference
    A0, r = (0.5, 0.5), 0.34
    B0 = (0.58, 0.41)
    u = (B0[0] - A0[0], B0[1] - A0[1])
    d = math.hypot(*u)
    w = (-u[1] / d, u[0] / d)
    h = math.sqrt(r * r - d * d)
    g = {"A": pt("A", *A0), "B": pt("B", *B0),
         "C": pt("C", B0[0] + h * w[0], B0[1] + h * w[1]),
         "D": dict(pt("D", B0[0] - h * w[0], B0[1] - h * w[1]), on=[{"circle": ["A", "C"]}])}
    g.update(segs("AB", "CD"))
    g.update(k={"circle": ["A", "C"]}, l1=P.line_fact("C", "B", "D"),
             h1=["in", "B", "AC"], h2=eq([ang("A", "B", "C")], ["R"]),
             goal=eq([seg("C", "B")], [seg("D", "B")]))
    t, (A, B, C, D) = setup(g, *"ABCD")
    t.step("g.join", [A, C], "join AC")
    t.step("g.join", [A, D], "join AD")
    s1 = t.step("def.circle", [t.g("k"), A, C, D], "D is on the circle with centre A through C, so AD equals AC")
    s2 = t.step("I.5", [s1], "AC equals AD, so the angles ACD and ADC at the base of the triangle ACD are equal")
    s3 = t.step("fig.same_angle", [D, C, A, B], "B is on CD, so the angle ACB is the angle ACD")
    s4 = t.step("fig.same_angle", [C, D, A, B], "B is on DC, so the angle ADB is the angle ADC")
    s5 = t.step("ax.trans", [s3, s2], "so the angle ACB equals the angle ADC")
    s6 = t.step("ax.trans", [s5, s4], "and so equals the angle ADB")
    s7 = t.step("I.13", [A, B, C, D], "AB stands on the straight line CD: the angles ABC and ABD together equal two right angles")
    s8 = t.step("ax.subst", [s7, t.g("h2")], "the angle ABC is a right angle", out=ang("A", "B", "C"))
    s9 = t.step("ax.cancel", [s8], "take one right angle from both: the angle ABD is a right angle")
    s10 = t.step("ax.trans", [t.g("h2"), s9], "so the angles ABC and ABD are equal, each a right angle")
    t.step("I.26.aas", [s10, s6, s1, A, B, C, A, B, D],
           "in the triangles ABC and ABD the angles at B are equal, the angles at C and D are equal, and the sides AC, AD opposite the equal angles at B are equal: so the triangles are equal in all respects, and CB equals DB")
    return g, [("equal_triangles", t)]
