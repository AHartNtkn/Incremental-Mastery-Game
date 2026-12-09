KIND = "relation"


def solve():
    # equilateral triangles CAB and CDB on opposite sides of CB, and the triangle CAD
    import math
    C0, B0 = (0.22, 0.55), (0.70, 0.40)
    mx, my = (C0[0] + B0[0]) / 2, (C0[1] + B0[1]) / 2
    dx, dy = B0[0] - C0[0], B0[1] - C0[1]
    h = math.sqrt(3) / 2
    g = {"C": pt("C", *C0), "B": pt("B", *B0),
         "A": pt("A", mx - h * dy, my + h * dx), "D": pt("D", mx + h * dy, my - h * dx)}
    g.update(segs("CA", "AB", "BC", "CD", "DB", "AD"))
    g.update(h1=eq([seg("C", "A")], [seg("A", "B")]), h2=eq([seg("A", "B")], [seg("B", "C")]),
             h3=eq([seg("C", "A")], [seg("B", "C")]),
             h4=eq([seg("C", "D")], [seg("D", "B")]), h5=eq([seg("D", "B")], [seg("B", "C")]),
             h6=eq([seg("C", "D")], [seg("B", "C")]),
             goal=eq([seg("C", "A")], [seg("C", "D")]))
    t, _ = setup(g)
    t.step("ax.trans", [t.g("h3"), t.g("h6")],
           "CA and CD each equal CB, a side of both equilateral triangles: so CA equals CD, and the triangle CAD is isosceles")
    return g, [("common_side", t)]
