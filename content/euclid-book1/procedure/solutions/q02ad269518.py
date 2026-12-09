KIND = "relation"


def solve():
    # a rhombus ABCD (no angle right, so it is no square) and its diagonal BD
    g = {"A": pt("A", 0.18, 0.22), "B": pt("B", 0.68, 0.22)}
    import math
    th = math.radians(62)
    d = (0.5 * math.cos(th), 0.5 * math.sin(th))
    g["D"] = pt("D", 0.18 + d[0], 0.22 + d[1])
    g["C"] = pt("C", 0.68 + d[0], 0.22 + d[1])
    g.update(segs("AB", "BC", "CD", "DA", "BD"))
    g.update(h1=["rh", "ABCD"],
             goal=[eq([seg("A", "B")], [seg("A", "D")]), eq([seg("B", "C")], [seg("C", "D")])])
    t, (A, B, C, D) = setup(g, *"ABCD")
    h = t.g("h1")
    t.step("def.rhombus", [h], "a rhombus has all its sides equal: AB equals AD, two sides of the triangle ABD, so ABD is isosceles",
           result=eq([seg("A", "B")], [seg("A", "D")]))
    t.step("def.rhombus", [h], "CB equals CD, two sides of the triangle CBD, so CBD is isosceles",
           result=eq([seg("B", "C")], [seg("C", "D")]))
    return g, [("sides_of_rhombus", t)]
