KIND = "relation"


def solve():
    # the circle with centre O through A; the diameter AD through A; the equal chords AB and AC
    O0, r = (0.5, 0.5), 0.33
    pol = lambda deg: (O0[0] + r * math.cos(math.radians(deg)), O0[1] + r * math.sin(math.radians(deg)))
    k = {"circle": ["O", "A"]}
    a, b = 200.0, 70.0          # A at 200 degrees, D opposite it; B and C b degrees round from D on either side
    g = {"O": pt("O", *O0), "A": pt("A", *pol(a)),
         "B": dict(pt("B", *pol(a + 180 - b)), on=[k]),
         "C": dict(pt("C", *pol(a + 180 + b)), on=[k]),
         "D": dict(pt("D", *pol(a + 180)), on=[k])}
    g.update(segs("AB", "AC", "AD"))
    g.update(k=k, l1=P.line_fact("A", "O", "D"), h1=eq([seg("A", "B")], [seg("A", "C")]),
             goal=eq([ang("B", "A", "D")], [ang("C", "A", "D")]))
    t, (O, A, B, C, D) = setup(g, *"OABCD")
    t.step("g.join", [O, B], "join OB")
    t.step("g.join", [O, C], "join OC")
    s1 = t.step("def.circle", [t.g("k"), O, A, B], "B is on the circle with centre O through A, so OB equals OA")
    s2 = t.step("def.circle", [t.g("k"), O, A, C], "C is on the circle with centre O through A, so OC equals OA")
    s3 = t.step("ax.trans", [s1, s2], "so OB equals OC")
    s4 = t.step("ax.common", [A, O], "AO is common to the triangles OAB and OAC")
    s5 = t.step("I.8", [t.g("h1"), s4, s3],
                "BA, AO equal CA, AO each to each, and the base OB equals the base OC: so the angle BAO equals the angle CAO")
    s6 = t.step("fig.same_angle", [O, A, B, D], "D is on AO produced through O, so the angle BAD is the angle BAO")
    s7 = t.step("fig.same_angle", [O, A, C, D], "D is on AO produced through O, so the angle CAD is the angle CAO")
    s8 = t.step("ax.trans", [s6, s5], "so the angle BAD equals the angle CAO")
    t.step("ax.trans", [s8, s7], "and so equals the angle CAD: the chords AB and AC make equal angles with the diameter AD")
    return g, [("equal_triangles", t)]
