KIND = "construction"


def solve():
    # a rhombus ABCD: four equal sides, not right-angled
    s, th = 0.42, math.radians(63)
    d = (s * math.cos(th), s * math.sin(th))
    g = place([("A", (0, 0)), ("B", (s, 0)), ("C", (s + d[0], d[1])), ("D", d)], 8.0, cx=0.42)
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=["rh", P.fig_name("rh", "ABCD")])
    g["goal"] = eq([tri("A", "D", "E")], [P.quad("A", "B", "C", "D")])
    t, (A, B, C, D) = setup(g, *"ABCD")
    h = t.g("h1")
    # the diameter BD bisects the rhombus
    t.step("g.join", [B, D], "join the diameter BD")
    e1 = t.step("def.rhombus", [h], "ABCD is a rhombus, so its sides AB, CD are equal", result=eq([seg("A", "B")], [seg("C", "D")]))
    e2 = t.step("def.rhombus", [h], "and its sides AD, CB are equal", result=eq([seg("A", "D")], [seg("B", "C")]))
    c = t.step("ax.common", [B, D], "BD is common to the triangles ABD, CDB")
    a = t.step("I.8", [e1, e2, c], "AB, AD equal CD, CB, and the base BD is common: the angle BAD equals the angle DCB")
    k = t.step("I.4", [e1, e2, a], "AB, AD equal CD, CB and contain equal angles: the triangles ABD, CDB are equal in every respect")
    alt = pick(k, eq([ang("A", "B", "D")], [ang("C", "D", "B")]))
    halves = pick(k, eq([tri("A", "B", "D")], [tri("B", "C", "D")]))
    p = t.step("I.27", [alt, A, B, D, C, B, D], "BD falls on AB, DC and makes the alternate angles ABD, BDC equal: AB is parallel to DC")
    # the triangle on double the base
    E = t.tool("c.I3", [t.produce(A, B, "produce AB beyond B"), A, B, A, B], "E", "from AB produced cut off BE equal to AB")
    t.step("g.join", [D, E], "join DE: ADE is the triangle")
    tE = t.step("I.38", [pick(E, eq([seg("B", "E")], [seg("A", "B")])), p, A, B, B, E, D, D],
                "the triangles ABD, BED are on the equal bases AB, BE in the straight line AE, and between the parallels AE, DC: they are equal")
    w = t.step("fig.area_split_tri", [D, A, E, B], "B is on AE: the triangle ADE is the triangles ABD, BED together")
    q = t.step("fig.area_split", [A, B, C, D, B, D], "the diameter BD divides the rhombus ABCD into the triangles ABD, BCD")
    w = t.step("ax.subst", [w, tE], "put the triangle ABD for the equal triangle BED: the triangle ADE is double the triangle ABD",
               out=tri("B", "E", "D"))
    q = t.step("ax.subst", [q, halves], "put the triangle ABD for the equal triangle BCD: the rhombus ABCD is double the triangle ABD",
               out=tri("B", "C", "D"))
    t.step("ax.trans", [w, q], "the triangle ADE and the rhombus ABCD are each double the triangle ABD: so they are equal")
    return g, [("double_base", t)]
