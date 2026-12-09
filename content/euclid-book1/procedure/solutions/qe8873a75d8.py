KIND = "relation"

# The quadrilateral GHKL; its opposite sides GL, HK produced meet at M and GH, LK produced at N. The middle points
# P, Q, S of GK, HL, MN are in one straight line.
#
# The method, by areas and Book I alone, for a quadrilateral with no re-entrant angle: each of P, Q, S makes with
# GH and LK two triangles which, added (for P and Q, the middle points of the diameters) or the less taken from the
# greater (for S, which is on the other side of LK), are half the quadrilateral. Bisect GH, LK at U, V and cut NE
# equal to UH from NH and NF equal to VK from NK: each of those triangles is double the triangle the point makes
# with NE or NF (I.38). So the quadrilateral is four times the triangle NEF together with four times the triangle
# each of P, Q, S makes with EF; these three triangles on EF are equal and on one side of it, so P, Q, S lie on one
# parallel to EF (I.39, I.29, I.14).
#
# Where an angle of GHKL is re-entrant (at L, say: any other is the same with the letters exchanged), the four
# straight lines make the quadrilateral MHNL, which has no re-entrant angle; its opposite sides meet at G and K and
# its diameters are HL and MN. The three straight lines whose middle points are asked are the same, so the
# argument is the one above, on MHNL.


def _ix(p, q, a, b):
    d1, d2 = P.sub(q, p), P.sub(b, a)
    den = d1[0] * d2[1] - d1[1] * d2[0]
    k = ((a[0] - p[0]) * d2[1] - (a[1] - p[1]) * d2[0]) / den
    return (p[0] + k * d1[0], p[1] + k * d1[1])


def _parallel(t, X, A, B, why):
    """Through X draw the straight line parallel to AB (I.31) and draw it. Returns the fact and its other point."""
    x, a, b = (r.value["pt"] for r in (X, A, B))
    # not a name the solution gives a point it makes later (U, V, E, F)
    k = trace_fresh(t, 1, avoid="UVEF")[0]
    line = parallel_line(t, X, A, B, k, f"through {x} draw {x}{k} parallel to {a}{b}, {why}")
    t.step("g.join", [X, line["K"]], f"draw the parallel {x}{k}")
    return line["fact"], line["K"]


def _double(t, X, A, B, C, eAB, par, aux):
    """B is on AC with AB equal to BC (eAB), and `par` the parallel drawn through X to AC, named by `aux`: the
    triangles XAB, XBC are equal (I.38), so the triangle XAC is double the triangle XAB. Returns that step."""
    x, a, b, c = (r.value["pt"] for r in (X, A, B, C))
    e = t.step("I.38", [eAB, par, A, B, B, C, X, X, aux],
               f"{a}{b} equals {b}{c}, in one straight line, and {x} is on the parallel to {a}{c}: "
               f"the triangles {x}{a}{b} and {x}{b}{c} are equal")
    w = t.step("fig.area_split_tri", [X, A, C, B], f"{b} is on {a}{c}: the triangle {x}{a}{c} is the triangles {x}{a}{b} and {x}{b}{c}")
    return t.step("ax.subst", [w, e], f"put the triangle {x}{a}{b} for its equal {x}{b}{c}: the triangle {x}{a}{c} is double the triangle {x}{a}{b}",
                  out=tri(x, b, c))


def _figure(quad):
    """The given figure on the corners G, H, K, L (in order round the quadrilateral)."""
    s = 0.125
    pts = dict(quad)
    pts["N"] = _ix(pts["G"], pts["H"], pts["L"], pts["K"])
    pts["M"] = _ix(pts["G"], pts["L"], pts["H"], pts["K"])
    g = place([(k, (0.38 + s * x, 0.1 + s * y)) for k, (x, y) in pts.items()], 7.0)
    c = {k: tuple(v["at"]) for k, v in g.items()}
    lines = [P.order_on_line(list(x), c) for x in ("GLM", "HKM", "GHN", "LKN")]
    for i, x in enumerate(lines):
        g[f"l{i + 1}"] = P.line_fact(*x)
        # the side, and the side produced to its meeting point
        g.update(segs(x[0] + x[1], x[1] + x[2]))
    mids = {x: ((c[a][0] + c[b][0]) / 2, (c[a][1] + c[b][1]) / 2) for x, a, b in (("P", "G", "K"), ("Q", "H", "L"), ("S", "M", "N"))}
    g["goal"] = P.norm(["line", "".join(P.order_on_line(["P", "Q", "S"], mids))])
    return g


def _roles(m):
    """The quadrilateral with no re-entrant angle that the four straight lines make, lettered as the argument
    takes it: corners G, H, K, L in order, N on GH and LK produced beyond G and L, M on GL and HK produced beyond
    L and K. Returns the map from the argument's letters to the figure's."""
    for quad in (("G", "H", "K", "L"), ("H", "M", "L", "N"), ("G", "M", "K", "N")):
        for i in range(4):
            for rev in (False, True):
                q = quad[i:] + quad[:i]
                q = (q[0],) + tuple(reversed(q[1:])) if rev else q
                g_, h_, k_, l_ = q
                c = [m[x] for x in q]
                if {P.side(c[(j + 2) % 4], c[j], c[(j + 1) % 4]) for j in range(4)} not in ({1}, {-1}):
                    continue
                rest = [x for x in "GHKLMN" if x not in q]
                n_ = next(x for x in rest if P.collinear(m[x], m[g_], m[h_]) and P.collinear(m[x], m[l_], m[k_]))
                m_ = next(x for x in rest if x != n_)
                if P.between(m[n_], m[g_], m[h_]) and P.between(m[n_], m[l_], m[k_]) and \
                        P.between(m[g_], m[l_], m[m_]) and P.between(m[h_], m[k_], m[m_]):
                    roles = dict(zip("GHKLMN", (g_, h_, k_, l_, m_, n_)))
                    mid = {frozenset("GK"): "P", frozenset("HL"): "Q", frozenset("MN"): "S"}
                    for r, a, b in (("P", "G", "K"), ("Q", "H", "L"), ("S", "M", "N")):
                        roles[r] = mid[frozenset((roles[a], roles[b]))]
                    return roles
    raise AssertionError("no quadrilateral of the four straight lines is lettered so")


def _trace(g, kind, why):
    t, _ = setup(g, *"GHKLMN")
    m = t.coords
    roles = _roles(m)
    TR = str.maketrans(roles)
    A = lambda s: s.translate(TR)       # the argument's letters as the figure's
    R = lambda r: t.points[A(r)]
    T3 = lambda a, b, c: tri(A(a), A(b), A(c))
    S2 = lambda a, b: seg(A(a), A(b))
    st = lambda rule, ins, reason, **k: t.step(rule, ins, A(reason), **k)
    t.plan(["no angle re-entrant", "an angle re-entrant"], kind, "whether an angle of the quadrilateral GHKL is re-entrant", why)
    G, H, K, L, M, N = (R(x) for x in "GHKLMN")
    q = P.quad(*A("GHKL"))

    # the middle points
    for a, b, w in (("G", "K", "the diameter "), ("H", "L", "the diameter "), ("M", "N", "")):
        if not t.drawn(A(a), A(b)):
            st("g.join", [R(a), R(b)], f"join {w}{a}{b}")
    Pp = t.tool("c.I10", [G, K], A("P"), A("bisect GK at P"))
    Q = t.tool("c.I10", [H, L], A("Q"), A("bisect HL at Q"))
    S = t.tool("c.I10", [M, N], A("S"), A("bisect MN at S"))
    eP = pick(Pp, eq([S2("G", "P")], [S2("P", "K")]))
    eQ = pick(Q, eq([S2("H", "Q")], [S2("Q", "L")]))
    eS = pick(S, eq([S2("M", "S")], [S2("S", "N")]))

    # P: the quadrilateral is twice the triangles PGH, PLK together
    for y in "HL":
        st("g.join", [Pp, R(y)], f"join P{y}")
    pH, kH = _parallel(t, H, G, K, A("so that the triangles with the vertex H on GP, PK are between the same parallels"))
    pL, kL = _parallel(t, L, G, K, A("for the triangles with the vertex L on GP, PK"))
    a1 = _double(t, H, G, Pp, K, eP, pH, kH)
    a2 = _double(t, L, K, Pp, G, eP, pL, kL)
    d = st("fig.area_split", [G, H, K, L, G, K], "the diameter GK cuts the quadrilateral GHKL into the triangles GHK and KLG")
    d = st("ax.subst", [d, a1], "put twice the triangle HGP for the triangle GHK", out=T3("G", "H", "K"))
    fP = st("ax.subst", [d, a2], "and twice the triangle LKP for the triangle KLG: the quadrilateral GHKL is twice the triangles PGH, PLK together",
            out=T3("G", "K", "L"))
    # Q: the quadrilateral is twice the triangles QGH, QLK together
    for y in "GK":
        st("g.join", [Q, R(y)], f"join Q{y}")
    pG, kG = _parallel(t, G, H, L, A("so that the triangles with the vertex G on HQ, QL are between the same parallels"))
    pK, kK = _parallel(t, K, H, L, A("for the triangles with the vertex K on HQ, QL"))
    b1 = _double(t, G, H, Q, L, eQ, pG, kG)
    b2 = _double(t, K, L, Q, H, eQ, pK, kK)
    d = st("fig.area_split", [G, H, K, L, H, L], "the diameter HL cuts the quadrilateral GHKL into the triangles HKL and LGH")
    d = st("ax.subst", [d, b1], "put twice the triangle GHQ for the triangle LGH", out=T3("G", "H", "L"))
    fQ = st("ax.subst", [d, b2], "and twice the triangle KLQ for the triangle HKL: the quadrilateral GHKL is twice the triangles QGH, QLK together",
            out=T3("H", "K", "L"))
    # S: twice the triangle SGH is the quadrilateral and twice the triangle SLK together
    for y in "GHKL":
        st("g.join", [S, R(y)], f"join S{y}")
    dbl = {}
    for y in "HGKL":
        pY, kY = _parallel(t, R(y), M, N, A(f"so that the triangles with the vertex {y} on MS, SN are between the same parallels"))
        dbl[y] = _double(t, R(y), N, S, M, eS, pY, kY)
    halfS = {}
    for a, b in (("G", "H"), ("L", "K")):
        # a is between N and b: the triangle Mab is twice Sab
        w1 = st("fig.area_split_tri", [S, N, R(b), R(a)], f"{a} is on N{b}: the triangle SN{b} is the triangles SN{a} and S{a}{b}")
        w1 = st("ax.doubles", [w1], f"so twice the triangle SN{b} is twice the triangles SN{a}, S{a}{b}")
        w2 = st("fig.area_split_tri", [M, N, R(b), R(a)], f"{a} is on N{b}: the triangle MN{b} is the triangles MN{a} and M{a}{b}")
        s = st("ax.trans", [dbl[b], w1], f"the triangle MN{b} is twice SN{b}: so it is twice the triangles SN{a}, S{a}{b}")
        s = st("ax.trans", [w2, s], f"so the triangles MN{a}, M{a}{b} together are twice the triangles SN{a}, S{a}{b}")
        halfS[a] = st("ax.subtract", [s, dbl[a]], f"take away the triangle MN{a} and twice SN{a}, its equal: the triangle M{a}{b} is twice the triangle S{a}{b}",
                      result=eq([T3("M", a, b)], [T3("S", a, b), T3("S", a, b)]))
    w = st("fig.area_split", [M, G, H, L, K], "LK cuts the triangle MGH into the quadrilateral GHKL and the triangle MLK")
    w = st("ax.subst", [w, halfS["G"]], "put twice the triangle SGH for the triangle MGH", out=T3("M", "G", "H"))
    fS = st("ax.subst", [w, halfS["L"]], "and twice the triangle SLK for the triangle MLK: twice SGH is the quadrilateral GHKL and twice SLK together",
            out=T3("M", "L", "K"))

    # GH, LK bisected at U, V; NE equal to UH cut from NH and NF equal to VK from NK
    U = t.tool("c.I10", [G, H], "U", A("bisect GH at U"))
    V = t.tool("c.I10", [L, K], "V", A("bisect LK at V"))
    eU, eV = pick(U, eq([S2("G", "U")], [S2("U", "H")])), pick(V, eq([S2("L", "V")], [S2("V", "K")]))
    gH = st("ax.whole_part_seg", [H, U, N], "U is on NH: NH is greater than UH")
    E = t.tool("c.I3.on", [H, N, U, H, gH], "E", A("from NH, the greater, cut off NE equal to UH"))
    gK = st("ax.whole_part_seg", [K, V, N], "V is on NK: NK is greater than VK")
    F = t.tool("c.I3.on", [K, N, V, K, gK], "F", A("from NK, the greater, cut off NF equal to VK"))
    eE, eF = pick(E, eq([S2("N", "E")], [S2("U", "H")])), pick(F, eq([S2("N", "F")], [S2("V", "K")]))
    st("g.join", [E, F], "join EF")

    # each of P, Q, S: its triangle with GH is twice its triangle with NE, its triangle with LK twice that with NF
    four = {}
    for x, X, f0 in (("P", Pp, fP), ("Q", Q, fQ), ("S", S, fS)):
        for y in "UVNEF":
            if not t.drawn(A(x), A(y)):
                st("g.join", [X, R(y)], f"join {x}{y}")
        p1, k1 = _parallel(t, X, N, H, A(f"so that the triangles with the vertex {x} on GU, UH, NE are between the same parallels"))
        p2, k2 = _parallel(t, X, N, K, A(f"and the triangles with the vertex {x} on LV, VK, NF"))
        hs = []
        for (a, b, c, w_, pr, kr) in (("G", "H", "U", "E", p1, k1), ("L", "K", "V", "F", p2, k2)):
            Mid, Nw = R(c), R(w_)
            eMid, eNw = (eU, eE) if c == "U" else (eV, eF)
            h = _double(t, X, R(b), Mid, R(a), eMid, pr, kr)
            e1 = st("I.38", [eNw, pr, N, Nw, Mid, R(b), X, X, kr],
                    f"N{w_} equals {c}{b}, in one straight line, and {x} is on the parallel to N{b}: the triangles {x}N{w_} and {x}{c}{b} are equal")
            e1 = st("ax.doubles", [e1], f"so twice the triangle {x}N{w_} is twice the triangle {x}{c}{b}")
            h = st("ax.trans", [h, e1], f"so the triangle {x}{a}{b} is double the triangle {x}N{w_}")
            hs.append(st("ax.doubles", [h], f"and twice the triangle {x}{a}{b} is four times the triangle {x}N{w_}"))
        if x != "S":
            s = st("ax.subst", [f0, hs[0]], f"put four times the triangle {x}NE for twice the triangle {x}GH",
                   result=eq([q], [T3(x, "N", "E")] * 4 + [T3(x, "L", "K")] * 2))
            s = st("ax.subst", [s, hs[1]], f"and four times the triangle {x}NF for twice the triangle {x}LK: the quadrilateral GHKL is four times the triangles {x}NE, {x}NF",
                   result=eq([q], [T3(x, "N", "E")] * 4 + [T3(x, "N", "F")] * 4))
            c1 = st("fig.area_split", [N, E, X, F, N, X], f"N{x} cuts the quadrilateral NE{x}F into the triangles NE{x} and {x}FN")
            c2 = st("fig.area_split", [N, E, X, F, E, F], f"EF cuts the quadrilateral NE{x}F into the triangles E{x}F and FNE")
            c = st("ax.trans", [c1, c2], f"so the triangles NE{x}, {x}FN together equal the triangles E{x}F, FNE together")
            c = st("ax.doubles", [c], f"so twice the triangles NE{x}, {x}FN together equal twice the triangles E{x}F, FNE together")
            c = st("ax.doubles", [c], f"and four times the triangles NE{x}, {x}FN together equal four times the triangles E{x}F, FNE together")
            four[x] = st("ax.trans", [s, c], f"so the quadrilateral GHKL is four times the triangles NEF, E{x}F together")
        else:
            s = st("ax.subst", [f0, hs[0]], "put four times the triangle SNE for twice the triangle SGH",
                   result=eq([q] + [T3("S", "L", "K")] * 2, [T3("S", "N", "E")] * 4))
            s = st("ax.subst", [s, hs[1]], "and four times the triangle SNF for twice the triangle SLK: four times SNE is the quadrilateral GHKL and four times SNF together",
                   result=eq([q] + [T3("S", "N", "F")] * 4, [T3("S", "N", "E")] * 4))
            # F is within the triangle NES: EF produced meets NS
            tn = trace_fresh(t, 1)[0]
            Tt = line_meet(t, E, F, M, N, tn)
            a = st("fig.area_split_tri", [E, N, S, Tt], f"{tn} is on NS: the triangle ENS is the triangles EN{tn} and E{tn}S")
            b = st("fig.area_split_tri", [N, E, Tt, F], f"F is on E{tn}: the triangle NE{tn} is the triangles NEF and NF{tn}")
            c = st("fig.area_split_tri", [S, E, Tt, F], f"F is on E{tn}: the triangle SE{tn} is the triangles SEF and SF{tn}")
            d = st("fig.area_split_tri", [F, N, S, Tt], f"{tn} is on NS: the triangle FNS is the triangles FN{tn} and F{tn}S")
            w = st("ax.subst", [a, b], f"put the triangles NEF, NF{tn} for the triangle EN{tn}", out=T3("E", "N", tn))
            w = st("ax.subst", [w, c], f"and the triangles SEF, SF{tn} for the triangle E{tn}S", out=T3("E", tn, "S"))
            w = st("ax.subst", [w, d], f"the triangles NF{tn}, SF{tn} together are the triangle FNS: the triangle ENS is the triangles NEF, SEF, SNF together",
                   result=eq([T3("E", "N", "S")], [T3("N", "E", "F"), T3("S", "E", "F"), T3("S", "N", "F")]))
            w = st("ax.doubles", [w], "so twice the triangle ENS is twice the triangles NEF, SEF, SNF together")
            w = st("ax.doubles", [w], "and four times the triangle ENS is four times the triangles NEF, SEF, SNF together")
            w = st("ax.trans", [s, w], "so the quadrilateral GHKL and four times SNF together equal four times the triangles NEF, SEF, SNF together")
            four[x] = st("ax.cancel", [w], "take away four times the triangle SNF from both: the quadrilateral GHKL is four times the triangles NEF, ESF together")

    # the triangles PEF, QEF, SEF are equal, on one side of EF
    eqs = {}
    for x in ("Q", "S"):
        s = st("ax.trans", [four["P"], four[x]], f"four times the triangles NEF, EPF together equal four times the triangles NEF, E{x}F together")
        s = st("ax.cancel", [s], f"take away four times NEF: four times EPF equals four times E{x}F")
        s = st("ax.halves", [s], f"halves of equals are equal: twice EPF equals twice E{x}F")
        eqs[x] = st("ax.halves", [s], f"and the triangle EPF equals the triangle E{x}F")
    # P lies between S and Q in every figure lettered as the argument takes it: carried parallel to LK onto the
    # straight line NH, K and L go to N and M to a point beyond N (M is beyond L on GL), so P, Q, S go to the middle
    # points of NG, NH and of N and that point, which lie in the order S, P, Q. So PS and PQ, both parallel to EF,
    # make with the transversal PE angles together equal to two right angles: they are one straight line (I.14)
    def i39(e, V, W, reason):
        # the vertices in the order the equality names the triangles
        first = P.letters(P.one_fact(e.value)[1][0])
        V1, V2 = (V, W) if V.value["pt"] in first else (W, V)
        return st("I.39", [e, e, E, F, E, F, V1, V2], reason)
    pS = i39(eqs["S"], Pp, S, "the equal triangles EPF, ESF are on the same base EF and on the same side of it: PS is parallel to EF")
    pQ = i39(eqs["Q"], Pp, Q, "the equal triangles EPF, EQF are on the same base EF and on the same side of it: PQ is parallel to EF")
    i = st("I.29.int", [pS, Pp, S, E, F, Pp, E],
           "PE falls on the parallels PS, EF: the interior angles SPE, PEF together equal two right angles")
    j = st("I.29.alt", [pQ, Q, Pp, E, F, Pp, E],
           "and on the parallels PQ, EF: the alternate angles QPE, PEF are equal")
    i = st("ax.subst", [i, j], "put the angle QPE for its equal PEF", out=ang(A("P"), "E", "F"))
    st("I.14", [i, E, Pp, S, Q],
       "with EP, at P, PS and PQ on opposite sides make the adjacent angles two right angles: "
       "SP, PQ are one straight line, so P, Q, S are in one straight line")
    t.goal = g["goal"]
    return t


def solve():
    g = _figure({"G": (0.0, 0.0), "H": (4.0, 0.25), "K": (3.3, 3.2), "L": (0.7, 1.7)})
    t1 = _trace(g, "no angle re-entrant",
                "no angle of GHKL is re-entrant: GH, LK produced meet beyond G and L, and GL, HK produced beyond L and K")
    g2 = _figure({"G": (0.0, 0.0), "H": (4.0, 0.0), "K": (2.1, 3.0), "L": (1.7, 1.15)})
    t2 = _trace(g2, "an angle re-entrant",
                "the angle at L is re-entrant: the four straight lines make the quadrilateral MHNL, with no re-entrant angle, whose opposite "
                "sides MH, NL meet at K and HN, LM at G; its diameters are MN, HL, and GK joins the meeting points, so the argument is made on it")
    return g, [("areas", t1), ("areas_re-entrant", t2)]
