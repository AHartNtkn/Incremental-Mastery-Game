KIND = "relation"


def solve():
    # a circle about O through A; equal chords AB and CD placed in it
    import math
    O0, r = (0.5, 0.5), 0.36
    th = 74.0
    at = lambda deg: (O0[0] + r * math.cos(math.radians(deg)), O0[1] + r * math.sin(math.radians(deg)))
    circle = {"circle": ["O", "A"]}
    g = {"O": pt("O", *O0), "A": pt("A", *at(203))}
    g["B"] = dict(pt("B", *at(203 + th)), on=[circle])
    g["C"] = dict(pt("C", *at(97)), on=[circle])
    g["D"] = dict(pt("D", *at(97 + th)), on=[circle])
    g.update(segs("AB", "CD"))
    g.update(k=circle, h1=eq([seg("A", "B")], [seg("C", "D")]))
    g["goal"] = [["touch", "OE", "EA"], ["touch", "OE", "FC"]]
    t, (O, A, B, C, D) = setup(g, *"OABCD")
    k = t.g("k")
    E = t.tool("c.I12", [O, A, B], "E", "from the centre O draw OE perpendicular to the chord AB")
    F = t.tool("c.I12", [O, C, D], "F", "from the centre O draw OF perpendicular to the chord CD")
    rE, rF = pick(E, eq([ang("O", "E", "A")], ["R"])), pick(F, eq([ang("O", "F", "C")], ["R"]))
    eOF = equal_chords_equally_distant(t, k, O, A, A, B, C, D, E, F, rE, rF, t.g("h1"))
    k2 = t.step("g.circle", [O, E], "with centre O and distance OE describe a circle")
    oF = t.step("def.circle", [k2, O, E, F, eOF], "OF equals OE, the radius: F is on the circle")
    t1 = line_at_right_angles_to_radius_at_its_end_touches(t, k2, O, E, E, A, t.g("sAB"), rE, "A", 0.5,
                                     reason="AB is at right angles to the radius OE at its end E: it touches the circle at E")
    t2 = line_at_right_angles_to_radius_at_its_end_touches(t, k2, O, E, F, C, t.g("sCD"), rF, "C", 0.5, eOF, oF,
                                     reason="CD is at right angles to the radius OF at its end F: it touches the circle at F")
    t.step("g.state", [t1, t2], "the circle about O through E touches each of the equal chords: they are all touched by it")
    return g, [("equally_distant_from_the_centre", t)]
