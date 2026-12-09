KIND = "relation"


def solve():
    # AF divided into five equal parts at B, C, D, E; O without it; the straight line GN parallel to AF meets
    # OA, OB, OC, OD, OE, OF at G, H, K, L, M, N (the source's a, b, c, d, e, f)
    A0, F0, O0 = (0.08, 0.2), (0.9, 0.27), (0.38, 0.88)
    base = "ABCDEF"
    low = "GHKLMN"
    lam = 0.58
    g = {}
    for i, k in enumerate(base):
        at = (A0[0] + (F0[0] - A0[0]) * i / 5, A0[1] + (F0[1] - A0[1]) * i / 5)
        g[k] = pt(k, *at)
        g[low[i]] = pt(low[i], O0[0] + lam * (at[0] - O0[0]), O0[1] + lam * (at[1] - O0[1]))
    g["O"] = pt("O", *O0)
    g.update(segs("AF", "GN", *("O" + k for k in base)))
    for i in range(4):
        g[f"l{i + 1}"] = P.line_fact(*base[i:i + 3])
        g[f"l{i + 5}"] = P.line_fact(*low[i:i + 3])
    for i, k in enumerate(base):
        g[f"m{i + 1}"] = P.line_fact("O", low[i], k)
    for i in range(4):
        g[f"h{i + 1}"] = eq([seg(base[i], base[i + 1])], [seg(base[i + 1], base[i + 2])])
    g["h5"] = P.par("GN", "AF")
    g["goal"] = [eq([seg(low[i], low[i + 1])], [seg(low[i + 1], low[i + 2])]) for i in range(4)]
    t, refs = setup(g, *base, *low, "O")
    R = dict(zip(base + low + "O", refs))
    m = t.coords
    # where the parallel through O would meet the lines it is read against: nowhere near
    Pp = free_point(t, "c.I31.line", [R["O"], R["A"], R["F"]], "P", "through O draw OP parallel to AF, so that the triangles with the vertex O on AF lie between the same parallels")
    if not t.drawn("O", "P"):
        t.step("g.join", [R["O"], Pp], "draw OP")
    pOA = pick(Pp, P.par("OP", "AF"))
    pOx = t.step("I.30", i30(t, pOA, t.g("h5")), "OP and GN are both parallel to AF, so OP is parallel to GN")
    for i in range(4):
        X, Y, Z = (R[k] for k in base[i:i + 3])
        x, y, z = (R[k] for k in low[i:i + 3])
        s6_median_bisects_parallel(
            t, R["O"], X, Y, Z, x, y, z, t.g(f"h{i + 1}"), t.g("h5"), pOA, pOx,
            f"in the triangle O{base[i]}{base[i + 2]}, O{base[i + 1]} goes to the middle of the base and {low[i]}{low[i + 2]} is parallel to it: "
            f"O{base[i + 1]} bisects {low[i]}{low[i + 2]} at {low[i + 1]}")
    return g, [("equal_triangles", t)]
