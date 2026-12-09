KIND = "construction"


def solve():
    # the angle AVB, its arms VA and VB; the finite straight line PQ, apart from it. PQ's direction is one a
    # straight line with its ends on both arms can have (Q to P points between VB and VA produced back)
    g = {"V": pt("V", 0.12, 0.18), "A": pt("A", 0.95, 0.3), "B": pt("B", 0.5, 0.95),
         "P": pt("P", 0.72, 0.86), "Q": pt("Q", 1.05, 0.62)}
    g.update(segs("VA", "VB", "PQ"))
    g.update(goal=[P.par("LM", "PQ"), eq([seg("L", "M")], [seg("P", "Q")])])
    t, (V, A, B, Pp, Q) = setup(g, *"VABPQ")
    D = free_point(t, "c.I31.line", [V, Pp, Q], "D", "through V draw the straight line VD parallel to PQ")
    if not t.drawn("V", "D"):
        t.step("g.join", [V, D], "draw the parallel VD")
    t.step("rec.side", [V, A, D, B], "D lies on the other side of the arm VA from B; the parallel through V is to be cut off "
           "on the side of B, so that the parallel to VA drawn through its end meets the arm VB",
           decision=(["same", "opposite"], "whether D lies on the same side of the arm VA as B or on the other side"))
    ray = t.produce(D, V, "produce DV beyond V, to the side of VA on which B lies")
    K = t.tool("c.I3", [ray, D, V, Pp, Q], "K", "from DV produced beyond V cut off VK equal to PQ")
    pVK = t.step("fig.par_on_line", [pick(D, P.par("VD", "PQ")), V, D, K], "K is on DV produced, so VK is parallel to PQ")
    E = free_point(t, "c.I31.line", [K, V, A], "E", "through K draw the straight line KE parallel to the arm VA")
    M = line_meet(t, K, E, V, B, "M")
    F = free_point(t, "c.I31.line", [M, K, V], "F", "through M draw the straight line MF parallel to KV, towards the arm VA",
                   avoid_lines=[(t.coords["V"], t.coords["A"])])
    L = line_meet(t, M, F, V, A, "L")
    pKM = t.step("fig.par_on_line", [pick(E, P.par("KE", "VA")), K, E, M], "M is on KE, so KM is parallel to VA")
    pML = t.step("fig.par_on_line", [pick(F, P.par("MF", "KV")), M, F, L], "L is on MF, so ML is parallel to VK")
    pg = t.step("def.parallelogram_from", [V, K, M, L, pML, pKM],
                "VK is parallel to ML and KM to LV: VKML is a parallelogram")
    s1 = t.step("I.34", [pg], "the opposite sides of the parallelogram VKML are equal: ML equals VK")
    s2 = t.step("ax.trans", [pick(s1, eq([seg("K", "V")], [seg("L", "M")])), pick(K, eq([seg("V", "K")], [seg("P", "Q")]))],
                "ML equals VK, and VK equals PQ: so ML equals PQ")
    t.step("I.30", i30(t, pML, pVK), "ML and PQ are both parallel to VK, so ML is parallel to PQ")
    return g, [("parallelogram", t)]
