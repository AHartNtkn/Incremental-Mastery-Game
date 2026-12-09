KIND = "position"


def solve():
    g = {"A": pt("A", 0.3, 0.62), "B": pt("B", 0.2, 0.3), "C": pt("C", 0.9, 0.24)}
    g.update(segs("AB", "BC", "CA"))
    # the answer: D, where the bisector of the angle BAC meets BC, and E, where the bisector of the angle between
    # AB and CA produced meets CB produced; each is equidistant from AB and AC (the perpendiculars DM, DN and EP, EQ)
    g["goal"] = [eq([seg("D", "M")], [seg("D", "N")]), eq([seg("E", "P")], [seg("E", "Q")])]
    t, (A, B, C) = setup(g, *"ABC")
    m = t.coords
    ab, ac = math.dist(m["A"], m["B"]), math.dist(m["A"], m["C"])
    E0 = tuple(m["B"][i] + ab / (ac - ab) * (m["B"][i] - m["C"][i]) for i in (0, 1))

    # D: the bisector of the angle BAC meets BC
    K = free_point(t, "c.I9", [B, A, C], "K", "bisect the angle BAC by the straight line AK")
    D = line_meet(t, A, K, B, C, "D")
    # E: the bisector of the angle BAG, between AB and CA produced, meets CB produced
    ray = t.produce(C, A, "produce CA beyond A")
    at = tuple(m["A"][i] + 0.5 * (m["A"][i] - m["C"][i]) for i in (0, 1))
    G = t.step("g.point", [ray, C, A], "take a point G on CA produced", result=pt("G", *at))
    L = free_point(t, "c.I9", [B, A, G], "L", "bisect the angle BAG by the straight line AL", past=[E0])
    E = line_meet(t, A, L, B, C, "E")

    def equidistant(X, V1, V2, W1, bis, f1, f2):
        """X on the bisector AW of the angle V1AV2 (bis: the angle V1AW equals WAV2): the perpendiculars XF1 on AV1
        and XF2 on AV2 are equal."""
        x, v1, v2, w = (r.value["pt"] for r in (X, V1, V2, W1))
        Fa = t.tool("c.I12", [X, A, V1], f1, f"from {x} draw {x}{f1} perpendicular to the straight line A{v1}")
        line_through(t, A, V1, t.coords[f1])
        t.step("g.join", [X, Fa], f"join {x}{f1}")
        Fb = t.tool("c.I12", [X, A, V2], f2, f"from {x} draw {x}{f2} perpendicular to the straight line A{v2}")
        line_through(t, A, V2, t.coords[f2])
        t.step("g.join", [X, Fb], f"join {x}{f2}")
        a1 = t.step("fig.same_angle", [W1, A, V1, X], f"{x} is on A{w}, so the angle {v1}A{x} is the angle {v1}A{w}")
        a2 = t.step("fig.same_angle", [W1, A, V2, X], f"and the angle {x}A{v2} is the angle {w}A{v2}")
        a3 = t.step("fig.same_angle", [V1, A, X, Fa], f"{f1} is on A{v1}, so the angle {x}A{f1} is the angle {x}A{v1}")
        a4 = t.step("fig.same_angle", [V2, A, X, Fb], f"{f2} is on A{v2}, so the angle {x}A{f2} is the angle {x}A{v2}")
        e = t.step("ax.trans", [a3, a1], f"so the angle {x}A{f1} is the angle {w}A{v1}")
        e = t.step("ax.trans", [e, bis], f"which equals the angle {w}A{v2}, the angle being bisected")
        e = t.step("ax.trans", [e, a2], f"which is the angle {x}A{v2}")
        e = t.step("ax.trans", [e, a4], f"which is the angle {x}A{f2}: so the angles {x}A{f1} and {x}A{f2} are equal")
        r = t.step("ax.trans", [pick(Fa, Fa.value["facts"][0]), pick(Fb, Fb.value["facts"][0])],
                   f"the angles {x}{f1}A and {x}{f2}A are right angles, so they are equal")
        cm = t.step("ax.common", [A, X], f"A{x} is common to the triangles A{x}{f1} and A{x}{f2}")
        k = t.step("I.26.aas", [e, r, cm, A, Fa, X, A, Fb, X],
                   f"the triangles A{f1}{x} and A{f2}{x} have two angles equal, each to each, and the side A{x} opposite the equal right angles: "
                   f"they are equal in every respect")
        return pick(k, eq([seg(x, f1)], [seg(x, f2)]))

    eD = equidistant(D, B, C, K, pick(K, K.value["facts"][0]), "M", "N")
    eE = equidistant(E, B, G, L, pick(L, L.value["facts"][0]), "P", "Q")
    return g, [("bisectors", t)]
