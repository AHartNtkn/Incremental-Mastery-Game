KIND = "construction"

# Given the angle AVB (its arms VA, VB) and the finite straight line PQ. Asked: a straight line LM, L on the arm VA
# and M on the arm VB, parallel and equal to PQ. Through V a straight line VK is drawn parallel and equal to PQ, on
# the side of VA on which B lies; the parallel to VA through K meets VB at M, and the parallel to VK through M meets
# VA at L. VKML is a parallelogram, so ML equals VK (I.34), that is PQ, and is parallel to it (I.30).
#
# Where V lies with respect to PQ decides how VK is drawn, so each place is its own trace on its own figure:
# - V off PQ and PQ produced: the parallel to PQ through V is drawn (I.31); where its taken point D falls
#   decides whether VK is cut off from DV produced beyond V (D on the other side of VA from B) or from VD itself
#   (D on B's side);
# - V on PQ produced (stated: the boundary): PQ's own straight line is VK's; VK is cut off from VQ (P and Q on B's
#   side of VA, P nearer V) or from PV produced beyond V (P and Q on the other side; with P and Q exchanged where Q
#   is nearer V, a letter swap);
# - V between P and Q (stated): VK is cut off from the end on B's side, VQ, produced beyond Q (VP, where P is on
#   B's side, a letter swap);
# - V at an end of the given straight line, which is then VQ (stated): K is Q itself where Q is on B's side; else
#   VK is cut off from QV produced beyond V.
# The data rule out the rest: a straight line with its ends on both arms has a direction that falls without the
# angle and its vertically opposite angle, so PQ is neither parallel to an arm nor falls within those angles.

CASE = (["V off the given straight line and its production", "V on the given straight line produced",
         "V between the ends of the given straight line", "V at an end of the given straight line"],
        "where the vertex V lies with respect to the given straight line: off it and its production, on it produced, "
        "between its ends, or at an end")


def _unit(a, b):
    d = math.dist(a, b)
    return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)


def _figure(V, A, B, line, ends):
    """The angle AVB and the given straight line `line`; `ends` the places of its ends other than V."""
    g = {"V": pt("V", *V), "A": pt("A", *A), "B": pt("B", *B)}
    for n, at in ends.items():
        g[n] = pt(n, *at)
    g.update(segs("VA", "VB", line))
    g["goal"] = [P.par("LM", line), eq([seg("L", "M")], [seg(*line)])]
    return g


def _cut_from(t, V, X, Pp, Q, name, reason):
    """From V along the straight line VX (produced beyond X if the cut needs it) cut off V`name` equal to PQ:
    at V place a straight line equal to PQ (I.2), describe the circle with centre V through its end, and mark where
    it cuts VX. Returns (the point, the step concluding V`name` equal to PQ)."""
    m = t.coords
    Vn, Xn, Pn, Qn = (x.value["pt"] for x in (V, X, Pp, Q))
    u = _unit(m[Vn], m[Xn])
    L = math.dist(m[Pn], m[Qn])
    at = [m[Vn][0] + L * u[0], m[Vn][1] + L * u[1]]
    W = trace_fresh(t, 1, avoid={name}, prefer="WXYZSTU")[0]
    w = t.tool("c.I2", [V, Pp, Q], W, f"{reason}: at the point {Vn} place the straight line {Vn}{W} equal to {Pn}{Qn}")
    circ = t.step("g.circle", [V, w], f"with centre {Vn} and distance {Vn}{W} describe a circle")
    line = line_through(t, V, X, at)
    lv = line.value
    ends = list(lv["seg"]) if "seg" in lv else list(lv["ray"])
    K = t.step("g.mark", [circ, line] + [t.points[x] for x in dict.fromkeys([Vn, W] + ends)],
               f"mark {name}, where the circle cuts {''.join(ends)}" + (" produced" if "ray" in lv else ""),
               result={"pt": name, "at": at})
    r = t.step("def.circle", [circ, V, w, K], f"{Vn} is the centre of the circle through {W} and {name}: {Vn}{name} equals {Vn}{W}")
    e = t.step("ax.trans", [r, pick(w, eq([seg(Pn, Qn)], [seg(Vn, W)]))],
               f"{Vn}{name} and {Pn}{Qn} both equal {Vn}{W}: {Vn}{name} equals {Pn}{Qn}")
    return K, e


def _parallelogram(t, V, A, B, K, eK, line):
    """VK drawn on B's side of VA and equal to the given straight line (`eK`): complete the parallelogram VKML
    with L on VA and M on VB. Returns (the fact ML parallel to VK, the fact ML equal to the given line)."""
    Kn = K.value["pt"]
    E = free_point(t, "c.I31.line", [K, V, A], "E", f"through {Kn} draw the straight line {Kn}E parallel to the arm VA")
    M = line_meet(t, K, E, V, B, "M")
    F = free_point(t, "c.I31.line", [M, K, V], "F", f"through M draw the straight line MF parallel to {Kn}V, towards the arm VA",
                   avoid_lines=[(t.coords["V"], t.coords["A"])])
    L = line_meet(t, M, F, V, A, "L")
    pKM = t.step("fig.par_on_line", [pick(E, P.par(Kn + "E", "VA")), K, E, M], f"M is on {Kn}E, so {Kn}M is parallel to VA")
    pML = t.step("fig.par_on_line", [pick(F, P.par("MF", Kn + "V")), M, F, L], f"L is on MF, so ML is parallel to V{Kn}")
    pg = t.step("def.parallelogram_from", [V, K, M, L, pML, pKM],
                f"V{Kn} is parallel to ML and {Kn}M to LV: V{Kn}ML is a parallelogram")
    s1 = t.step("I.34", [pg], f"the opposite sides of the parallelogram V{Kn}ML are equal: ML equals V{Kn}")
    eML = pick(s1, eq([seg(Kn, "V")], [seg("L", "M")]))
    if eK is None:
        return pML, eML
    a, b = line
    s2 = t.step("ax.trans", [eML, eK], f"ML equals V{Kn}, and V{Kn} equals {a}{b}: so ML equals {a}{b}")
    return pML, s2


def _off(V, A, B, Pa, Qa, same):
    """V off PQ and PQ produced: VK on the parallel to PQ through V."""
    g = _figure(V, A, B, "PQ", {"P": Pa, "Q": Qa})
    t, (V, A, B, Pp, Q) = setup(g, *"VABPQ")
    t.plan(CASE[0], CASE[0][0], CASE[1], "V lies neither on PQ nor on PQ produced: a straight line parallel to PQ can "
           "be drawn through it")
    # D is taken apart from the places on the parallel where VK, equal to PQ, may end
    m = t.coords
    u, L = _unit(m["P"], m["Q"]), math.dist(m["P"], m["Q"])
    ends = [(m["V"][0] + k * L * u[0], m["V"][1] + k * L * u[1]) for k in (1, -1)]
    D = free_point(t, "c.I31.line", [V, Pp, Q], "D", "through V draw the straight line VD parallel to PQ", avoid=ends)
    t.step("g.join", [V, D], "draw the parallel VD")
    pVD = pick(D, P.par("VD", "PQ"))
    feature = "whether D lies on the same side of the arm VA as B or on the other side"
    if same:
        t.step("rec.side", [V, A, D, B], "D lies on the same side of the arm VA as B: VK is cut off from VD itself, so "
               "that the parallel to VA drawn through its end meets the arm VB", decision=(["same", "opposite"], feature))
        K, eK = _cut_from(t, V, D, Pp, Q, "K", "from VD cut off VK equal to PQ")
        pVK = t.step("fig.par_on_line", [pVD, V, D, K], "K is on VD, so VK is parallel to PQ")
    else:
        t.step("rec.side", [V, A, D, B], "D lies on the other side of the arm VA from B; the parallel through V is to be cut "
               "off on the side of B, so that the parallel to VA drawn through its end meets the arm VB",
               decision=(["same", "opposite"], feature))
        ray = t.produce(D, V, "produce DV beyond V, to the side of VA on which B lies")
        K = t.tool("c.I3", [ray, D, V, Pp, Q], "K", "from DV produced beyond V cut off VK equal to PQ")
        eK = pick(K, eq([seg("V", "K")], [seg("P", "Q")]))
        pVK = t.step("fig.par_on_line", [pVD, V, D, K], "K is on DV produced, so VK is parallel to PQ")
    pML, _ = _parallelogram(t, V, A, B, K, eK, "PQ")
    t.step("I.30", i30(t, pML, pVK), "ML and PQ are both parallel to VK, so ML is parallel to PQ")
    return g, t


def _on_line(V, A, B, d, k_near, k_far, where, same=True):
    """V on the straight line PQ (stated): `where` "produced" (P the end nearer V) or "between". The straight line
    from V along PQ on B's side is VK's."""
    d = _unit((0, 0), d)
    g = _figure(V, A, B, "PQ", {"P": (V[0] + k_near * d[0], V[1] + k_near * d[1]), "Q": (V[0] + k_far * d[0], V[1] + k_far * d[1])})
    g["l1"] = P.line_fact("V", "P", "Q") if where == "produced" else P.line_fact("P", "V", "Q")
    t, (V, A, B, Pp, Q) = setup(g, *"VABPQ")
    sides = (["same", "opposite"], "whether Q lies on the same side of the arm VA as B or on the other side")
    if where == "produced":
        t.plan(CASE[0], CASE[0][1], CASE[1], "V lies on PQ produced beyond P: the straight line through V parallel to PQ "
               "would be PQ's own, so VK is taken on PQ's straight line")
        if same:
            t.step("rec.side", [V, A, Q, B], "Q lies on the same side of the arm VA as B, and P with it, since P is "
                   "between V and Q: VK is cut off from VQ", decision=sides)
            t.step("g.join", [V, Pp], "join VP: QP produced to V")
            K, eK = _cut_from(t, V, Q, Pp, Q, "K", "from VQ cut off VK equal to PQ")
        else:
            t.step("rec.side", [V, A, Q, B], "Q lies on the other side of the arm VA from B, and P with it, since P is "
                   "between V and Q: VK is cut off from PV produced beyond V, on B's side", decision=sides)
            ray = t.produce(Pp, V, "produce PV beyond V, to the side of VA on which B lies")
            K = t.tool("c.I3", [ray, Pp, V, Pp, Q], "K", "from PV produced beyond V cut off VK equal to PQ")
            eK = pick(K, eq([seg("V", "K")], [seg("P", "Q")]))
    else:
        t.plan(CASE[0], CASE[0][2], CASE[1], "V lies on PQ, between P and Q: the straight line through V parallel to PQ "
               "would be PQ's own, so VK is taken on PQ's straight line")
        t.step("rec.side", [V, A, Q, B], "Q lies on the same side of the arm VA as B, and P on the other, since V is "
               "between them: VK is cut off from VQ, produced beyond Q as far as the cut needs", decision=sides)
        K, eK = _cut_from(t, V, Q, Pp, Q, "K", "from VQ produced cut off VK equal to PQ")
    pML, _ = _parallelogram(t, V, A, B, K, eK, "PQ")
    pa = t.step("fig.par_on_line", [pML, K, V, Pp], "P is on the straight line KV, so ML is parallel to KP")
    t.step("fig.par_on_line", [pa, Pp, K, Q], "Q is on the straight line KP, so ML is parallel to PQ")
    return g, t


def _at_end(V, A, B, Qa, same):
    """V at an end of the given straight line, VQ (stated)."""
    g = _figure(V, A, B, "VQ", {"Q": Qa})
    t, (V, A, B, Q) = setup(g, *"VABQ")
    t.goal = g["goal"]
    t.plan(CASE[0], CASE[0][3], CASE[1], "the given straight line VQ has its end at V: it is drawn from V already, so "
           "VK is taken on its straight line")
    sides = (["same", "opposite"], "whether Q lies on the same side of the arm VA as B or on the other side")
    if same:
        t.step("rec.side", [V, A, Q, B], "Q lies on the same side of the arm VA as B: VQ itself, drawn from V on B's side, "
               "is the side of the parallelogram, and nothing is cut off", decision=sides)
        _parallelogram(t, V, A, B, Q, None, "VQ")
        return g, t
    t.step("rec.side", [V, A, Q, B], "Q lies on the other side of the arm VA from B: VK is cut off from QV produced "
           "beyond V, on B's side", decision=sides)
    ray = t.produce(Q, V, "produce QV beyond V, to the side of VA on which B lies")
    K = t.tool("c.I3", [ray, Q, V, V, Q], "K", "from QV produced beyond V cut off VK equal to VQ")
    eK = pick(K, eq([seg("V", "K")], [seg("V", "Q")]))
    pML, _ = _parallelogram(t, V, A, B, K, eK, "VQ")
    t.step("fig.par_on_line", [pML, V, K, Q], "Q is on the straight line KV produced beyond V, so ML is parallel to VQ")
    return g, t


def solve():
    # the angle AVB, its arms VA and VB; the finite straight line PQ, apart from it. PQ's direction is one a
    # straight line with its ends on both arms can have (it falls between VB and VA produced back)
    g, t1 = _off((0.12, 0.18), (0.95, 0.3), (0.5, 0.95), (0.72, 0.86), (1.05, 0.62), same=False)
    _, t2 = _off((0.3, 0.15), (0.95, 0.25), (0.1, 0.8), (0.88, 0.58), (0.6, 0.78), same=True)
    W = (0.55, 0.1), (0.98, 0.32), (0.66, 0.92)
    _, t3 = _on_line(*W, (-0.55, 0.62), 0.12, 0.48, "produced", same=True)
    _, t4 = _on_line(*W, (0.55, -0.62), 0.12, 0.48, "produced", same=False)
    _, t5 = _on_line(*W, (-0.55, 0.62), -0.12, 0.3, "between")
    _, t6 = _at_end(*W, (0.55 - 0.3, 0.1 + 0.34), same=True)
    _, t7 = _at_end(*W, (0.55 + 0.3, 0.1 - 0.34), same=False)
    return g, [("off_parallel_opposite", t1), ("off_parallel_same", t2), ("on_produced_same", t3),
               ("on_produced_opposite", t4), ("between", t5), ("at_end_same", t6), ("at_end_opposite", t7)]
