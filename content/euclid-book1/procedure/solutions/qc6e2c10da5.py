KIND = "construction"


def solve():
    # the given straight line AB, in general position on the canvas
    g = {"A": pt("A", 0.18, 0.42), "B": pt("B", 0.37, 0.51)}
    g.update(segs("AB"))
    # what is asked: AB produced to D, with AD three times AB
    g["goal"] = eq([seg("A", "D")], [seg("A", "B"), seg("A", "B"), seg("A", "B")])
    t, (A, B) = setup(g, "A", "B")
    ray = t.produce(A, B, "produce AB beyond B, the line it is to be produced along (Post. 2)")
    m = t.coords
    u = P.sub(m["B"], m["A"])
    k1 = t.step("g.circle", [B, A], "with centre B and distance BA describe a circle (Post. 3)")
    C = t.step("g.mark", [k1, ray, B, A, A, B], "mark C where the circle meets AB produced",
               result=pt("C", m["B"][0] + u[0], m["B"][1] + u[1]))
    k2 = t.step("g.circle", [C, B], "with centre C and distance CB describe a circle")
    D = t.step("g.mark", [k2, ray, C, B, A, B], "mark D where this circle meets AB produced beyond C",
               result=pt("D", m["B"][0] + 2 * u[0], m["B"][1] + 2 * u[1]))
    e1 = t.step("def.circle", [k1, B, A, C], "C is on the circle with centre B through A, so BC equals BA")
    e2 = t.step("def.circle", [k2, C, B, D], "D is on the circle with centre C through B, so CD equals CB")
    e3 = t.step("ax.trans", [e2, e1], "CD and BA both equal BC, so CD equals AB")
    s1 = t.step("fig.seg_sum", [A, B, D], "B lies between A and D: AD is AB and BD together")
    s2 = t.step("fig.seg_sum", [B, C, D], "C lies between B and D: BD is BC and CD together")
    s3 = t.step("ax.subst", [s1, s2], "put BC and CD for BD: AD is AB, BC and CD together", out=seg("B", "D"))
    s4 = t.step("ax.subst", [s3, e1], "put AB for BC, its equal", out=seg("B", "C"))
    t.step("ax.subst", [s4, e3], "and AB for CD, its equal: AD is three times AB, so AB is produced to three times its length",
           out=seg("C", "D"))
    return g, [("circles", t)]
