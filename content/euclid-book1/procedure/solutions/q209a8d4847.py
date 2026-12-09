KIND = "locus"


def _fig():
    O0 = (0.12, 0.16)
    u1, u2 = (math.cos(math.radians(4)), math.sin(math.radians(4))), (math.cos(math.radians(68)), math.sin(math.radians(68)))
    at = lambda u, k: (O0[0] + k * u[0], O0[1] + k * u[1])
    A0, B0, C0, D0 = at(u1, 0.17), at(u1, 0.5), at(u2, 0.14), at(u2, 0.42)
    E0, F0 = at(u1, 0.33), at(u2, 0.28)
    area = 0.075
    oef = 0.5 * abs(P.cross(P.sub(E0, O0), P.sub(F0, O0)))
    h = 2 * (area - oef) / P.dist(E0, F0)
    d = P.sub(F0, E0)
    dl = math.hypot(*d)
    n = (d[1] / dl, -d[0] / dl)
    if P.dot(n, P.sub(O0, E0)) > 0:
        n = (-n[0], -n[1])
    mid = ((E0[0] + F0[0]) / 2, (E0[1] + F0[1]) / 2)
    on = lambda s: (mid[0] + h * n[0] + s * d[0], mid[1] + h * n[1] + s * d[1])
    X0, Y0 = (0.66, 0.12), (0.93, 0.17)
    # Z with the triangle XYZ of the given area
    xy = P.sub(Y0, X0)
    xl = math.hypot(*xy)
    hz = 2 * area / xl
    Z0 = (X0[0] + 0.4 * xy[0] - hz * xy[1] / xl, X0[1] + 0.4 * xy[1] + hz * xy[0] / xl)
    g = {n_: pt(n_, *p) for n_, p in (("A", A0), ("B", B0), ("C", C0), ("D", D0), ("X", X0), ("Y", Y0), ("Z", Z0),
                                      ("V", on(-0.22)), ("W", on(0.18)))}
    return g


def solve():
    g = _fig()
    g.update(segs("AB", "CD", "XY", "YZ", "XZ", "VA", "VB", "VC", "VD", "WA", "WB", "WC", "WD"))
    # V and W are two vertices for which the triangles on AB and CD together equal the given triangle XYZ
    g.update(h1=eq([tri("V", "A", "B"), tri("V", "C", "D")], [tri("X", "Y", "Z")]),
             h2=eq([tri("W", "A", "B"), tri("W", "C", "D")], [tri("X", "Y", "Z")]))
    goal = [P.par("VW", "EF"), eq([tri("P", "A", "B"), tri("P", "C", "D")], [tri("X", "Y", "Z")])]
    t, (A, B, C, D, X, Y, Z, V, W) = setup(g, *"ABCDXYZVW")
    m = t.coords
    K = free_point(t, "c.I31.line", [A, C, D], "K", "through A draw AK parallel to CD")
    t.step("g.join", [A, K], "join AK")
    O = line_meet(t, B, A, D, C, "O")
    # OE on OB equal to AB, OF on OD equal to CD
    s = t.step("fig.seg_sum", [O, A, B], "A is on OB: OB is OA, AB together")
    s = pick(t.step("ax.whole_part_sum", [s], "the whole OB is greater than its part AB"), P.gt([seg("O", "B")], [seg("A", "B")]))
    E = t.tool("c.I3.on", [B, O, A, B, s], "E", "OB is greater than AB: from O along OB cut off OE equal to AB")
    s = t.step("fig.seg_sum", [O, C, D], "C is on OD: OD is OC, CD together")
    s = pick(t.step("ax.whole_part_sum", [s], "the whole OD is greater than its part CD"), P.gt([seg("O", "D")], [seg("C", "D")]))
    F = t.tool("c.I3.on", [D, O, C, D, s], "F", "OD is greater than CD: from O along OD cut off OF equal to CD")
    t.step("g.join", [E, F], "join EF")
    oe = pick(E, P.facts_of(E.value)[0])
    of = pick(F, P.facts_of(F.value)[0])
    R_ = {"A": A, "B": B, "C": C, "D": D, "O": O, "E": E, "F": F}

    def region(Q):
        q = Q.value["pt"]
        t.step("rec.inside", [O, E, F, Q], f"{q} lies within the angle EOF",
               decision=(["inside", "outside", "opposite"], f"where {q} lies with respect to the angle EOF, between the straight lines of the two bases: the triangles on AB and CD are then the parts of the figure OE{q}F, or one is taken from the other"))
        t.step("rec.side", [E, F, O, Q], f"{q} and O lie on opposite sides of EF",
               decision=(["opposite", "same"], f"whether {q} lies beyond EF from O (the figure OE{q}F is then the triangles OEF, E{q}F) or on O's side (it is OEF less E{q}F)"))

    def to_quad(Q, k1, k2):
        """The triangles on AB and CD with vertex Q equal the triangles OEQ, OFQ, and these make up OEQF, which is
        the triangles OEF and EQF. Returns (QAB = OEQ, QCD = OFQ, OEQF = OEQ + OFQ, OEQF = OEF + EQF)."""
        q = Q.value["pt"]
        K1 = free_point(t, "c.I31.line", [Q, A, B], k1, f"through {q} draw {q}{k1} parallel to AB",
                        avoid_lines=[(m["A"], m["B"])])
        t1 = t.step("I.38", [oe, pick(K1, P.facts_of(K1.value)[0]), A, B, O, E, Q, Q, K1],
                    f"AB equals OE, in one straight line, and {q} is on the parallel {q}{k1}: the triangles AB{q} and OE{q} are equal")
        K2 = free_point(t, "c.I31.line", [Q, C, D], k2, f"through {q} draw {q}{k2} parallel to CD",
                        avoid_lines=[(m["C"], m["D"])])
        t2 = t.step("I.38", [of, pick(K2, P.facts_of(K2.value)[0]), C, D, O, F, Q, Q, K2],
                    f"CD equals OF, in one straight line, and {q} is on the parallel {q}{k2}: the triangles CD{q} and OF{q} are equal")
        for x in (O, E, F):
            if not t.drawn(q, x.value["pt"]):
                t.step("g.join", [Q, x], f"join {q}{x.value['pt']}")
        a1 = t.step("fig.area_split", [O, E, Q, F, O, Q], f"O{q} cuts the figure OE{q}F into the triangles OE{q}, O{q}F")
        a2 = t.step("fig.area_split", [O, E, Q, F, E, F], f"EF cuts the figure OE{q}F into the triangles OEF, E{q}F")
        return t1, t2, a1, a2

    # V and W: the triangles EVF, EWF are equal, so VW is parallel to EF
    base = {}
    for Q, (k1, k2) in ((V, "GH"), (W, "LM")):
        q = Q.value["pt"]
        region(Q)
        t1, t2, a1, a2 = to_quad(Q, k1, k2)
        h = t.g("h1" if q == "V" else "h2")
        w = t.step("ax.subst", [h, t1], f"the triangle AB{q} equals OE{q}", out=tri("A", "B", q))
        w = t.step("ax.subst", [w, t2], f"the triangle CD{q} equals OF{q}", out=tri("C", "D", q))
        w = t.step("ax.subst", [w, a1], f"the triangles OE{q}, O{q}F make up the figure OE{q}F: it equals XYZ")
        w = t.step("ax.subst", [w, a2], f"so the triangles OEF, E{q}F together equal XYZ")
        base[q] = w
    w = t.step("ax.trans", [base["V"], base["W"]], "the triangles OEF, EVF together equal the triangles OEF, EWF together")
    w = t.step("ax.cancel", [w], "take away the triangle OEF: the triangles EVF, EWF are equal")
    par_ = t.step("I.39", [w, w, E, F, E, F, V, W], "the equal triangles EVF, EWF are on the same base EF and on the same side of it: they are between the same parallels, VW parallel to EF")
    # every point of the straight line VW within the angle satisfies the condition
    t.step("g.join", [V, W], "join VW")
    ray = t.produce(V, W, "produce VW beyond W")
    pat = (m["W"][0] + 0.45 * (m["W"][0] - m["V"][0]), m["W"][1] + 0.45 * (m["W"][1] - m["V"][1]))
    Pp = t.step("g.point", [ray, V, W], "take any point P on VW produced, within the angle EOF", result=pt("P", *pat),
                free="any point of the straight line VW within the angle EOF: the same argument")
    region(Pp)
    t.step("g.join", [Pp, A], "join PA")
    t.step("g.join", [Pp, B], "join PB")
    t.step("g.join", [Pp, C], "join PC")
    t.step("g.join", [Pp, D], "join PD")
    e = t.step("I.37", [par_, E, F, V, Pp], "the triangles EFV, EFP are on the same base EF and between the same parallels EF, VW: they are equal")
    t1, t2, a1, a2 = to_quad(Pp, "NQ"[0], "NQ"[1])
    w = t.step("ax.subst", [base["V"], e], "the triangle EVF equals EPF: so the triangles OEF, EPF together equal XYZ", out=tri("E", "F", "V"))
    w = t.step("ax.subst", [w, a2], "the triangles OEF, EPF make up the figure OEPF: it equals XYZ")
    w = t.step("ax.subst", [w, a1], "the figure OEPF is the triangles OEP, OPF: they together equal XYZ")
    w = t.step("ax.subst", [w, t1], "the triangle OEP equals ABP", out=tri("O", "E", "P"))
    t.step("ax.subst", [w, t2], "the triangle OFP equals CDP: so the triangles ABP, CDP together equal XYZ, and the locus is the straight line VW", out=tri("O", "F", "P"))
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, [("equal_bases_on_the_lines", t)]
