KIND = "construction"


def solve():
    # two circles about one centre O, the one through A within the one through B; a point P between them
    import math
    O0 = (0.5, 0.5)
    at = lambda r, deg: (O0[0] + r * math.cos(math.radians(deg)), O0[1] + r * math.sin(math.radians(deg)))
    g = {"O": pt("O", *O0), "A": pt("A", *at(0.17, 250)), "B": pt("B", *at(0.33, 140)), "P": pt("P", *at(0.205, 28))}
    g.update(k1={"circle": ["O", "A"]}, k2={"circle": ["O", "B"]})
    t, (O, A, B, Pp) = setup(g, *"OABP")
    k1, k2 = t.g("k1"), t.g("k2")
    ray = t.produce(O, Pp, "produce OP beyond P")
    Q = t.tool("c.I3", [ray, O, Pp, O, Pp], "Q", "from OP produced cut off PQ equal to OP, so that P bisects OQ")
    S = t.tool("c.I2", [Q, O, B], "S", "at Q place QS equal to OB, the radius of the circle through B")
    kQ = t.step("g.circle", [Q, S], "with centre Q and distance QS describe a circle")
    X = t.step("g.mark", [kQ, k1, Q, S, O, A], "mark X, where it cuts the circle through A",
               result=pt("X", *_s0_circles_meet(t.coords, "Q", "S", "O", "A", 1)),
               free="either point where the circles cut: the same construction")
    ray2 = t.produce(X, Pp, "produce XP beyond P")
    Y = t.tool("c.I3", [ray2, X, Pp, X, Pp], "Y", "from XP produced cut off PY equal to XP")
    t.step("g.join", [Q, X], "join QX")
    t.step("g.join", [O, Y], "join OY")
    v = t.step("I.15", [X, Y, Q, O, Pp], "XY and QO cut at P: the vertical angles XPQ and YPO are equal")
    eX = pick(Y, P.facts_of(Y.value)[0])
    eQ = pick(Q, P.facts_of(Q.value)[0])
    k = t.step("I.4", [eX, eQ, v], "XP, PQ equal YP, PO and contain equal angles: the triangles XPQ and YPO are equal in every respect, so QX equals OY")
    eQX_OY = pick(k, eq([seg("Q", "X")], [seg("O", "Y")]))
    rX = t.step("def.circle", [kQ, Q, S, X], "X is on the circle about Q: QX equals QS")
    e1 = t.step("ax.trans", [rX, pick(S, P.facts_of(S.value)[0])], "QX equals QS, and QS equals OB: so QX equals OB")
    e2 = t.step("ax.trans", [eQX_OY, e1], "OY equals QX, which equals OB: so OY equals OB")
    oY = t.step("def.circle", [k2, O, B, Y, e2], "OY equals OB, the radius: Y is on the circle through B")
    g["goal"] = [["on", "Y", "OB"], eq([seg("P", "X")], [seg("P", "Y")])]
    t.step("g.state", [oY, eX], "XY has its end X on the circle through A and its end Y on the circle through B, and is bisected at P")
    return g, [("double_OP", t)]


def _s0_circles_meet(m, c1, p1, c2, p2, which):
    """A meeting point of the circle about c1 through p1 and the circle about c2 through p2."""
    import math
    a, b = m[c1], m[c2]
    r1, r2 = math.dist(a, m[p1]), math.dist(b, m[p2])
    d = math.dist(a, b)
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    h = math.sqrt(r1 * r1 - x * x)
    e = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
    s = 1 if which else -1
    return (a[0] + x * e[0] - s * h * e[1], a[1] + x * e[1] + s * h * e[0])
