KIND = "relation"

# AF divided into five equal parts at B, C, D, E; O a point without it; a straight line parallel to AF meets OA,
# OB, OC, OD, OE, OF (produced if need be) at G, H, K, L, M, N (the source's a, b, c, d, e, f). What is asked:
# GH, HK, KL, LM, MN are equal; and hence a way to divide a given straight line into equal parts.
#
# The straight line from O to the middle of a base bisects every parallel to the base (lemma
# median_bisects_parallel), once for each two neighbouring parts. The parallel falls between O and AF, beyond
# AF, or beyond O (the lines through O produced back past it); the lemma puts its triangles together
# differently in each, so each is its own figure. The method then divides a given straight line UV: a line
# parallel to it is cut into five equal parts by laying off one length five times, the lines from its ends
# through U and V meet at O, and the lines from O to its points of division cut UV into five equal parts.

import math

BASE, LOW = "ABCDEF", "GHKLMN"


def _figure(lam):
    """The parallel at the fraction lam of the way from O to AF (beyond AF where lam exceeds 1, beyond O where
    lam is negative)."""
    if lam > 1:
        A0, F0, O0 = (0.25, 0.42), (0.72, 0.47), (0.45, 0.92)
    elif lam < 0:
        A0, F0, O0 = (0.2, 0.3), (0.82, 0.36), (0.5, 0.62)
    else:
        A0, F0, O0 = (0.08, 0.2), (0.9, 0.27), (0.38, 0.88)
    g = {}
    for i, k in enumerate(BASE):
        at = (A0[0] + (F0[0] - A0[0]) * i / 5, A0[1] + (F0[1] - A0[1]) * i / 5)
        g[k] = pt(k, *at)
        g[LOW[i]] = pt(LOW[i], O0[0] + lam * (at[0] - O0[0]), O0[1] + lam * (at[1] - O0[1]))
    g["O"] = pt("O", *O0)
    if lam < 0:
        ends = [LOW[i] + k for i, k in enumerate(BASE)]
    elif lam > 1:
        ends = ["O" + LOW[i] for i in range(6)]
    else:
        ends = ["O" + k for k in BASE]
    g.update(segs("AF", "GN", *ends))
    for i in range(4):
        g[f"l{i + 1}"] = P.line_fact(*BASE[i:i + 3])
        g[f"l{i + 5}"] = P.line_fact(*LOW[i:i + 3])
    for i, k in enumerate(BASE):
        g[f"m{i + 1}"] = (P.line_fact("O", LOW[i], k) if 0 < lam < 1 else
                          P.line_fact("O", k, LOW[i]) if lam > 1 else P.line_fact(LOW[i], "O", k))
    for i in range(4):
        g[f"h{i + 1}"] = eq([seg(BASE[i], BASE[i + 1])], [seg(BASE[i + 1], BASE[i + 2])])
    g["h5"] = P.par("GN", "AF")
    g["goal"] = [eq([seg(LOW[i], LOW[i + 1])], [seg(LOW[i + 1], LOW[i + 2])]) for i in range(4)]
    return g


CASES = ["between O and AF", "beyond AF", "beyond O"]


def _bisected(g, case):
    t = Trace(g)
    R = {k: t.g(k) for k in BASE + LOW + "O"}
    t.plan(CASES, case, "where the parallel meets the straight lines from O", f"the parallel GN lies {case}")
    # the parallel through O, so that the triangles with the vertex O on AF lie between the same parallels
    Pp = free_point(t, "c.I31.line", [R["O"], R["A"], R["F"]], "P",
                    "through O draw OP parallel to AF, so that the triangles with the vertex O on AF lie between the same parallels")
    if not t.drawn("O", "P"):
        t.step("g.join", [R["O"], Pp], "draw OP")
    pOA = pick(Pp, P.par("OP", "AF"))
    pOx = t.step("I.30", i30(t, pOA, t.g("h5")), "OP and GN are both parallel to AF, so OP is parallel to GN")
    for i in range(4):
        X, Y, Z = (R[k] for k in BASE[i:i + 3])
        x, y, z = (R[k] for k in LOW[i:i + 3])
        s6_median_bisects_parallel(
            t, R["O"], X, Y, Z, x, y, z, t.g(f"h{i + 1}"), t.g("h5"), pOA, pOx,
            f"in the triangle O{BASE[i]}{BASE[i + 2]}, O{BASE[i + 1]} goes to the middle of the base and {LOW[i]}{LOW[i + 2]} is parallel to it: "
            f"O{BASE[i + 1]} bisects {LOW[i]}{LOW[i + 2]} at {LOW[i + 1]}")
    return t


def _method():
    """Divide the given straight line UV into five equal parts."""
    U0, V0 = (0.22, 0.62), (0.68, 0.66)
    g = {"U": pt("U", *U0), "V": pt("V", *V0)}
    g.update(segs("UV"))
    t = Trace(g)
    U, V = t.g("U"), t.g("V")
    A = t.step("g.point", [], "take any point A without UV", result=pt("A", 0.1, 0.2))
    # through A the parallel to UV, and on it five equal lengths, together longer than UV
    u = P.sub(V0, U0)
    u = (u[0] / math.hypot(*u), u[1] / math.hypot(*u))
    step_ = 0.16
    B = t.tool("c.I31.line", [A, U, V], "B", "through A draw AB parallel to UV, B taken at any distance along it",
               at=(0.1 + step_ * u[0], 0.2 + step_ * u[1]))
    pAB = pick(B, P.par("AB", "UV"))
    if not t.drawn("A", "B"):
        t.step("g.join", [A, B], "draw AB")
    pts = {"A": A, "B": B}
    eqs = []
    prev, cur = "A", "B"
    ray = t.produce(A, B, "produce AB beyond B, far enough for four more lengths")
    for nxt in "CDEF":
        k = t.step("g.circle", [pts[cur], pts[prev]], f"with centre {cur} and distance {cur}{prev} describe a circle")
        m = t.coords
        at = P.add_at(m[cur], P.sub(m[cur], m[prev]), P.dist(m[cur], m[prev]))
        X = t.step("g.mark", [k, ray, pts[cur], pts[prev], A, B], f"mark {nxt} where it meets AB produced, beyond {cur}",
                   result=pt(nxt, *at))
        pts[nxt] = X
        eqs.append(t.step("def.circle", [k, pts[cur], pts[prev], X],
                          f"{nxt} is on the circle with centre {cur} through {prev}: {cur}{nxt} equals {prev}{cur}"))
        prev, cur = cur, nxt
    # AU and FV meet at O beyond UV, AF being the longer
    t.step("g.join", [A, U], "join AU")
    t.step("g.join", [pts["F"], V], "join FV")
    # they meet beyond U and V (Postulate 5): through U the parallel UW to FV, on the side away from AF; VU falls
    # on the parallels FV, UW, and AU lies within the angle VUW
    m = t.coords
    fv = P.sub(m["V"], m["F"])
    W = t.tool("c.I31.line", [U, pts["F"], V], "W", "through U draw UW parallel to FV, on the side of UV away from AF",
               at=P.add_at(m["U"], fv, 0.12))
    if not t.drawn("U", "W"):
        t.step("g.join", [U, W], "draw UW")
    pUW = pick(W, P.par("UW", "FV"))
    rFV = t.produce(pts["F"], V, "produce FV beyond V")
    Z = t.step("g.point", [rFV, pts["F"], V], "take a point Z on FV produced", result=pt("Z", *P.add_at(m["V"], fv, 0.08)))
    rAU = t.produce(A, U, "produce AU beyond U")
    au = P.sub(m["U"], m["A"])
    Y = t.step("g.point", [rAU, A, U], "take a point Y on AU produced", result=pt("Y", *P.add_at(m["U"], au, 0.08)))
    ok = _post5_steps(t, pUW, "FV", "UW", ["F", "V", "Z"], ["U", "W"], "V", "U", "Z", "W", "Y")
    assert ok, "Postulate 5's steps did not go through"
    at = _line_meet(m["A"], m["U"], m["F"], m["V"])[0]
    O = t.step("g.mark", [rAU, rFV, A, U, pts["F"], V], "AU and FV, produced, meet: mark O where they meet", result=pt("O", *at))
    pts["O"] = O
    # the straight lines from O to B, C, D, E cut UV
    low = {"A": U, "F": V}
    for k, nm in zip("BCDE", "GHKL"):
        t.step("g.join", [O, pts[k]], f"join O{k}")
        low[k] = line_meet(t, O, pts[k], U, V, nm)
    Pp = free_point(t, "c.I31.line", [O, A, B], "P",
                    "through O draw OP parallel to AB, so that the triangles with the vertex O on AF lie between the same parallels")
    if not t.drawn("O", "P"):
        t.step("g.join", [O, Pp], "draw OP")
    pOA = pick(Pp, P.par("OP", "AB"))
    pOx = t.step("I.30", i30(t, pOA, pAB), "OP and UV are both parallel to AB, so OP is parallel to UV")
    lows, ups = "UGHKLV", "ABCDEF"
    goal = []
    for i in range(4):
        X, Y, Z = (pts[k] for k in ups[i:i + 3])
        x, y, z = (low[k] for k in ups[i:i + 3])
        r = s6_median_bisects_parallel(
            t, O, X, Y, Z, x, y, z, eqs[i], pAB, pOA, pOx,
            f"in the triangle O{ups[i]}{ups[i + 2]}, O{ups[i + 1]} goes to the middle of the base and {lows[i]}{lows[i + 2]} is parallel to it: "
            f"O{ups[i + 1]} bisects {lows[i]}{lows[i + 2]} at {lows[i + 1]}")
        goal.append(r.value)
    t.goal = goal
    return g, t


def solve():
    out, first = [], None
    for case, lam in zip(CASES, (0.58, 1.45, -0.6)):
        g = _figure(lam)
        t = _bisected(g, case)
        if first is None:
            first = g
        else:
            t.goal = g["goal"]
        out.append(({"between O and AF": "equal_triangles", "beyond AF": "equal_triangles_beyond_the_base",
                     "beyond O": "equal_triangles_beyond_the_vertex"}[case], t))
    gm, tm = _method()
    out.append(("dividing_a_given_line", tm))
    return first, out
