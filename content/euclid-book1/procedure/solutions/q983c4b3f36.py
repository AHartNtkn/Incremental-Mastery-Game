KIND = "relation"

# The source's A', B', C' are D, E, F here, and its R is S (R names the right angle in the step library).
#
# Every triangle compared has its vertex at O or is cut from one that has: along each straight line through O
# the cut-off AP equals OD, so triangles with one vertex on the equal bases AP, OD (I.38) are equal. For each
# side, say AB, the triangle OAB is cut by P and Q into pieces equal to triangles on the feet D, E; this gives
# one equality for each side, and the three together, once the triangles OAB, OBC, OCA are put together from
# their parts at D, E, F and taken away, leave the three triangles about O in DEF equal to the three about O
# in PQS.
#
# Where P falls is what the steps turn on. AP equals OD, so P is between A and O when OD is less than OA, and
# between O and D when it is greater. At most one of the three straight lines through O has its part beyond O
# greater than its part towards the corner (the part beyond O is to the whole line as the triangle on the
# opposite side with vertex O is to ABC, and only one of the three can exceed half of ABC). So there are two
# figures: P, Q, S each between its corner and O, and O within PQS; or P beyond O (between O and D), and then
# P is within the triangle OQS. Where the two meet, OD equal to OA (the boundary, stated as a given), the cut-off
# AP is AO itself and P falls at O: the triangle PQS is OQS, and the equalities for AB and CA come from the equal
# bases AO, OD alone, each by two triangles on them (with the vertex at the other corner and at its foot), so this
# figure has its own trace. Only one end can fall at O, and then the other two are between their corners and O.


def _bary(A, B, C, u, v, w):
    return (u * A[0] + v * B[0] + w * C[0], u * A[1] + v * B[1] + w * C[1])


def _figure(u, v, w):
    A0, B0, C0 = (0.08, 0.12), (0.9, 0.18), (0.42, 0.9)
    O0 = _bary(A0, B0, C0, u, v, w)
    D0 = _bary(A0, B0, C0, 0, v / (v + w), w / (v + w))
    E0 = _bary(A0, B0, C0, u / (u + w), 0, w / (u + w))
    F0 = _bary(A0, B0, C0, u / (u + v), v / (u + v), 0)
    cut = lambda X, Y: P.add_at(X, P.sub(Y, X), P.dist(O0, Y))   # from the corner X towards its foot Y, OY's length
    P0, Q0, S0 = cut(A0, D0), cut(B0, E0), cut(C0, F0)
    at_O = abs(u - 0.5) < 1e-12   # the boundary: OD equal to OA, and the cut-off AP is AO itself
    g = {k: pt(k, *at) for k, at in zip("ABCODEFPQS", (A0, B0, C0, O0, D0, E0, F0, P0, Q0, S0)) if not (at_O and k == "P")}
    g.update(segs("AB", "BC", "CA", "AD", "BE", "CF"))
    for i, (X, x, Dp) in enumerate((("A", "P", "D"), ("B", "Q", "E"), ("C", "S", "F"))):
        if at_O and x == "P":
            g["l0a"] = P.line_fact("A", "O", "D")
            continue
        near = P.dist(g[X]["at"], g[x]["at"]) < P.dist(g[X]["at"], O0)
        g[f"l{i}a"] = P.line_fact(X, x, "O") if near else P.line_fact(X, "O", x)
        g[f"l{i}b"] = P.line_fact(x, "O", Dp) if near else P.line_fact("O", x, Dp)
    g.update(l7=P.line_fact("B", "D", "C"), l8=P.line_fact("C", "E", "A"), l9=P.line_fact("A", "F", "B"),
             h1=eq([seg("A", "P")], [seg("O", "D")]), h2=eq([seg("B", "Q")], [seg("O", "E")]),
             h3=eq([seg("C", "S")], [seg("O", "F")]),
             goal=eq([tri("D", "E", "F")], [tri("P", "Q", "S")]))
    if at_O:
        g.update(h1=eq([seg("A", "O")], [seg("O", "D")]), goal=eq([tri("D", "E", "F")], [tri("O", "Q", "S")]))
    return g


T = lambda *ss: [tri(*s) for s in ss]


def _replace(f, old, new):
    """The equality f with the terms `old` (all on one side) replaced by `new`."""
    L, Rr = list(f[1]), list(f[2])
    for side_ in (L, Rr):
        if all(side_.count(o) >= old.count(o) for o in old):
            for o in old:
                side_.remove(o)
            side_ += new
            return eq(L, Rr)
    raise AssertionError(f"{old} not on one side of {f}")


def _trace(g):
    names_ = "ABCODEFPQS"
    t = Trace(g)
    R = {n: t.g(n) for n in names_ if n in g}
    at_O = "P" not in g
    m = t.coords

    def join(x, y):
        if not t.drawn(x, y):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")

    def split(V, X, Y, Z):
        """Z on XY: the triangle VXY is the triangles VXZ, VZY."""
        join(V, Z)
        return t.step("fig.area_split_tri", [R[V], R[X], R[Y], R[Z]],
                      f"{Z} is on {X}{Y}: the triangle {V}{X}{Y} is the triangles {V}{X}{Z}, {V}{Z}{Y}")

    def equal_bases(V, X1, Y1, X2, Y2, base, line):
        """The triangles with the vertex V on the equal bases X1Y1, X2Y2 of the straight line `line` (I.38),
        between the same parallels once the parallel to that line is drawn through V."""
        for x, y in ((V, X1), (V, Y1), (V, X2), (V, Y2)):
            join(x, y)
        n = fresh_names(t, 1)[0]
        K = free_point(t, "c.I31.line", [R[V], R[line[0]], R[line[1]]], n,
                       f"through {V} draw {V}{n} parallel to {line}, so that the triangles with the vertex {V} on {line} lie between the same parallels")
        R[n] = K
        return t.step("I.38", [base, pick(K, P.par(V + n, line)), R[X1], R[Y1], R[X2], R[Y2], R[V], R[V]],
                      f"{X1}{Y1} equals {X2}{Y2}, on the one straight line {line}: the triangles {V}{X1}{Y1}, {V}{X2}{Y2} with the vertex {V} are equal")

    def sub(f, g_, why, old, new):
        return t.step("ax.subst", [f, g_], why, result=_replace(f.value, old, new))

    cevian = {"A": ("P", "D", "AD", "h1"), "B": ("Q", "E", "BE", "h2"), "C": ("S", "F", "CF", "h3")}
    if at_O:
        del cevian["A"]
    beyond = {X: not P.between(m[X], m[c[0]], m["O"]) for X, c in cevian.items()}
    # the recognition: where each cut-off end falls, between the corner and O or beyond O (at the boundary, the
    # given OA equal to OD puts P at O, and the recognition is of the other two)
    for X, (x, Dp, ln, h) in cevian.items():
        t.step("rec.ray", [R["O"], R[X], R[x]],
               f"{x} lies on O{X}, between {X} and O: O{Dp} is less than O{X}" if not beyond[X]
               else f"{x} lies on O{X} produced beyond O: O{Dp} is greater than O{X}")
    # where the cut-off end is beyond O, the rest of the line to its foot equals the part from the corner to O
    rest = {}
    for X, (x, Dp, ln, h) in cevian.items():
        if beyond[X]:
            a1 = t.step("fig.seg_sum", [R[X], R["O"], R[x]], f"O is on {X}{x}: {X}{x} is {X}O and O{x} together")
            a2 = t.step("fig.seg_sum", [R["O"], R[x], R[Dp]], f"{x} is on O{Dp}: O{Dp} is O{x} and {x}{Dp} together")
            s = sub(t.g(h), a1, f"{X}{x} equals O{Dp}: put {X}O, O{x} for {X}{x}", [seg(X, x)], [seg(X, "O"), seg("O", x)])
            s = sub(s, a2, f"and O{x}, {x}{Dp} for O{Dp}", [seg("O", Dp)], [seg("O", x), seg(x, Dp)])
            rest[X] = t.step("ax.cancel", [s], f"take away O{x}, common to both: {X}O equals {x}{Dp}")
    pairs = []
    O = "O"
    for X, Y in (("A", "B"), ("B", "C"), ("C", "A")):
        join(O, X)
        join(O, Y)
        if at_O and "A" in (X, Y):
            # P is O: the triangles with one vertex on the equal bases AO, OD are equal, for the vertex at the other
            # corner Z and for the vertex at its foot W
            Z = Y if X == "A" else X
            W = cevian[Z][1]
            z1 = equal_bases(Z, "A", O, O, "D", t.g("h1"), "AD")
            z2 = equal_bases(W, "A", O, O, "D", t.g("h1"), "AD")
            e = t.step("ax.add", [z1, z2], f"add them across: the triangles {X}O{Y}, DO{W} together equal {Z}OD, AO{W} together",
                       result=eq(z1.value[1] + z2.value[2], z1.value[2] + z2.value[1]))
            pairs.append(e)
            continue
        x, Dp, lX, hX = cevian[X]
        y, Ep, lY, hY = cevian[Y]
        if not beyond[X] and not beyond[Y]:
            # x between X and O, y between Y and O
            s1 = split(X, O, Y, y)
            s2 = split(y, O, X, x)
            s3 = equal_bases(y, X, x, O, Dp, t.g(hX), lX)
            s4 = equal_bases(X, Y, y, O, Ep, t.g(hY), lY)
            s5 = split(Dp, O, Y, y)
            s6 = equal_bases(Dp, Y, y, O, Ep, t.g(hY), lY)
            e = sub(s1, s2, f"put the triangles {y}O{x}, {y}{x}{X} for {y}O{X}", T(y + O + X), T(y + O + x, y + x + X))
            e = sub(e, s3, f"put {y}O{Dp} for its equal {y}{X}{x}", T(y + X + x), T(y + O + Dp))
            e = sub(e, s4, f"and {X}O{Ep} for its equal {X}{Y}{y}: the triangle {X}O{Y} is the triangles {x}O{y}, {y}O{Dp}, {X}O{Ep}",
                    T(X + Y + y), T(X + O + Ep))
            f = sub(s5, s6, f"put {Dp}O{Ep} for its equal {Dp}{Y}{y}: the triangle {Dp}O{Y} is the triangles {Dp}O{y}, {Dp}O{Ep}",
                    T(Dp + Y + y), T(Dp + O + Ep))
            c = t.step("ax.common_figure", [R[Dp], R[O], R[Ep]], f"the triangle {Dp}O{Ep} is common")
            e = t.step("ax.add", [e, c], f"add the triangle {Dp}O{Ep} to each",
                       result=eq(e.value[1] + T(Dp + O + Ep), e.value[2] + T(Dp + O + Ep)))
            e = sub(e, f, f"the triangles {Dp}O{y}, {Dp}O{Ep} together are {Dp}O{Y}: the triangles {X}O{Y}, {Dp}O{Ep} together equal "
                    f"{x}O{y}, {X}O{Ep}, {Dp}O{Y} together", T(Dp + O + y, Dp + O + Ep), T(Dp + O + Y))
        elif beyond[X]:
            # x beyond O, between O and its foot; y between Y and O
            t1 = split(y, O, Dp, x)
            t2 = equal_bases(y, x, Dp, X, O, rest[X], lX)
            t3 = split(X, O, Y, y)
            t4 = equal_bases(X, Y, y, O, Ep, t.g(hY), lY)
            t5 = split(Dp, O, Y, y)
            t6 = equal_bases(Dp, Y, y, O, Ep, t.g(hY), lY)
            e = sub(t5, t6, f"put {Dp}O{Ep} for its equal {Dp}{Y}{y}", T(Dp + Y + y), T(Dp + O + Ep))
            e = sub(e, t1, f"put {y}O{x}, {y}{x}{Dp} for {y}O{Dp}", T(y + O + Dp), T(y + O + x, y + x + Dp))
            e = sub(e, t2, f"and {y}{X}O for its equal {y}{x}{Dp}: the triangle {Dp}O{Y} is the triangles {x}O{y}, {y}{X}O, {Dp}O{Ep}",
                    T(y + x + Dp), T(y + X + O))
            f = sub(t3, t4, f"put {X}O{Ep} for its equal {X}{Y}{y}: the triangle {X}O{Y} is the triangles {X}O{y}, {X}O{Ep}",
                    T(X + Y + y), T(X + O + Ep))
            c = t.step("ax.common_figure", [R[X], R[O], R[Ep]], f"the triangle {X}O{Ep} is common")
            e = t.step("ax.add", [e, c], f"add the triangle {X}O{Ep} to each",
                       result=eq(e.value[1] + T(X + O + Ep), e.value[2] + T(X + O + Ep)))
            e = sub(e, f, f"the triangles {X}O{y}, {X}O{Ep} together are {X}O{Y}: the triangles {Dp}O{Y}, {X}O{Ep} together equal "
                    f"{x}O{y}, {Dp}O{Ep}, {X}O{Y} together", T(X + O + y, X + O + Ep), T(X + O + Y))
        else:
            # x between X and O; y beyond O, between O and its foot
            u1 = split(y, O, X, x)
            u2 = equal_bases(y, X, x, O, Dp, t.g(hX), lX)
            u3 = split(X, O, Ep, y)
            u4 = equal_bases(X, y, Ep, Y, O, rest[Y], lY)
            u5 = split(Dp, O, Ep, y)
            u6 = equal_bases(Dp, y, Ep, Y, O, rest[Y], lY)
            e = sub(u3, u1, f"put {y}O{x}, {y}{x}{X} for {y}O{X}", T(y + O + X), T(y + O + x, y + x + X))
            e = sub(e, u2, f"put {y}O{Dp} for its equal {y}{X}{x}", T(y + X + x), T(y + O + Dp))
            e = sub(e, u4, f"and {X}{Y}O for its equal {X}{y}{Ep}: the triangle {X}O{Ep} is the triangles {x}O{y}, {y}O{Dp}, {X}{Y}O",
                    T(X + y + Ep), T(X + Y + O))
            f = sub(u5, u6, f"put {Dp}{Y}O for its equal {Dp}{y}{Ep}: the triangle {Dp}O{Ep} is the triangles {Dp}O{y}, {Dp}{Y}O",
                    T(Dp + y + Ep), T(Dp + Y + O))
            c = t.step("ax.common_figure", [R[Dp], R[Y], R[O]], f"the triangle {Dp}{Y}O is common")
            e = t.step("ax.add", [e, c], f"add the triangle {Dp}{Y}O to each",
                       result=eq(e.value[1] + T(Dp + Y + O), e.value[2] + T(Dp + Y + O)))
            e = sub(e, f, f"the triangles {Dp}O{y}, {Dp}{Y}O together are {Dp}O{Ep}: the triangles {X}O{Ep}, {Dp}{Y}O together equal "
                    f"{x}O{y}, {X}O{Y}, {Dp}O{Ep} together", T(Dp + O + y, Dp + Y + O), T(Dp + O + Ep))
        pairs.append(e)
    # the three equalities together
    a = t.step("ax.add", [pairs[0], pairs[1]], "add the equalities found for AB and for BC",
               result=eq(pairs[0].value[1] + pairs[1].value[1], pairs[0].value[2] + pairs[1].value[2]))
    a = t.step("ax.add", [a, pairs[2]], "and the one for CA",
               result=eq(a.value[1] + pairs[2].value[1], a.value[2] + pairs[2].value[2]))
    # the triangles about O in ABC, made up of their parts at the feet
    for (X, Y, Z) in (("A", "B", "F"), ("B", "C", "D"), ("C", "A", "E")):
        s = split(O, X, Y, Z)
        whole, prts = T(O + X + Y), T(O + X + Z, O + Z + Y)
        if all(p_ in a.value[1] for p_ in prts) or all(p_ in a.value[2] for p_ in prts):
            a = sub(a, s, f"put the triangle O{X}{Y} for its parts O{X}{Z}, O{Z}{Y}", prts, whole)
        else:
            a = sub(a, s, f"put its parts O{X}{Z}, O{Z}{Y} for the triangle O{X}{Y}", whole, prts)
    a = t.step("ax.cancel", [a], "take away from both sides the triangles common to them")

    def three(Pn, Qn, Sn, Wn):
        """O on SW, W on PQ: the triangle PQS is the triangles OPQ, OQS, OSP."""
        w1 = t.step("fig.area_split_tri", [R[Sn], R[Pn], R[Qn], R[Wn]], f"{Wn} is on {Pn}{Qn}: the triangle {Pn}{Qn}{Sn} is the triangles {Sn}{Pn}{Wn}, {Sn}{Wn}{Qn}")
        w2 = t.step("fig.area_split_tri", [R[Pn], R[Sn], R[Wn], R["O"]], f"O is on {Sn}{Wn}: the triangle {Sn}{Pn}{Wn} is the triangles O{Sn}{Pn}, O{Pn}{Wn}")
        w3 = t.step("fig.area_split_tri", [R[Qn], R[Sn], R[Wn], R["O"]], f"and the triangle {Sn}{Wn}{Qn} is the triangles O{Sn}{Qn}, O{Wn}{Qn}")
        w4 = t.step("fig.area_split_tri", [R["O"], R[Pn], R[Qn], R[Wn]], f"and O{Pn}{Wn}, O{Wn}{Qn} together are the triangle O{Pn}{Qn}")
        s = sub(w1, w2, f"put O{Sn}{Pn}, O{Pn}{Wn} for {Sn}{Pn}{Wn}", T(Sn + Pn + Wn), T(O + Sn + Pn, O + Pn + Wn))
        s = sub(s, w3, f"and O{Sn}{Qn}, O{Wn}{Qn} for {Sn}{Wn}{Qn}", T(Sn + Wn + Qn), T(O + Sn + Qn, O + Wn + Qn))
        return sub(s, w4, f"so the triangle {Pn}{Qn}{Sn} is the triangles O{Pn}{Qn}, O{Qn}{Sn}, O{Sn}{Pn}",
                   T(O + Pn + Wn, O + Wn + Qn), T(O + Pn + Qn))

    for a_, b_ in (("D", "E"), ("E", "F"), ("F", "D"), ("Q", "S")) + ((("P", "Q"), ("S", "P")) if not at_O else ()):
        join(a_, b_)
    # O within the triangle DEF: FO produced meets DE, and DEF is the three triangles about O
    wD = fresh_names(t, 1)[0]
    R[wD] = line_meet(t, R["F"], R["O"], R["D"], R["E"], wD)
    small = three("D", "E", "F", wD)
    if at_O:
        t.step("ax.trans", [small, a], "they make up the triangle DEF: the triangles DEF and OQS are equal")
        return t
    if not any(beyond.values()):
        # O within PQS too
        wP = fresh_names(t, 1)[0]
        R[wP] = line_meet(t, R["S"], R["O"], R["P"], R["Q"], wP)
        big = three("P", "Q", "S", wP)
        s = t.step("ax.trans", [small, a], "so the triangle DEF equals the triangles OPQ, OQS, OSP together")
        t.step("ax.trans", [s, big], "which make up the triangle PQS: the triangles DEF and PQS are equal")
        return t
    # P (the end beyond O) within the triangle O Q S: OP produced meets QS, and OQS is OPQ, PQS, OSP together
    X = next(k for k, v in beyond.items() if v)
    x = cevian[X][0]
    o1, o2 = [cevian[k][0] for k in "ABC" if k != X]
    wP = fresh_names(t, 1)[0]
    R[wP] = line_meet(t, R["O"], R[x], R[o1], R[o2], wP)
    w1 = t.step("fig.area_split_tri", [R["O"], R[o1], R[o2], R[wP]], f"{wP} is on {o1}{o2}: the triangle O{o1}{o2} is the triangles O{o1}{wP}, O{wP}{o2}")
    w2 = t.step("fig.area_split_tri", [R[o1], R["O"], R[wP], R[x]], f"{x} is on O{wP}: the triangle {o1}O{wP} is the triangles {o1}O{x}, {o1}{x}{wP}")
    w3 = t.step("fig.area_split_tri", [R[o2], R["O"], R[wP], R[x]], f"and the triangle {o2}O{wP} is the triangles {o2}O{x}, {o2}{x}{wP}")
    w4 = t.step("fig.area_split_tri", [R[x], R[o1], R[o2], R[wP]], f"and {x}{o1}{wP}, {x}{wP}{o2} together are the triangle {x}{o1}{o2}")
    s = sub(w1, w2, f"put {o1}O{x}, {o1}{x}{wP} for {o1}O{wP}", T(o1 + O + wP), T(o1 + O + x, o1 + x + wP))
    s = sub(s, w3, f"and {o2}O{x}, {o2}{x}{wP} for {o2}O{wP}", T(o2 + O + wP), T(o2 + O + x, o2 + x + wP))
    big = sub(s, w4, f"so the triangle O{o1}{o2} is the triangles {x}O{o1}, {x}{o1}{o2}, {x}O{o2}",
              T(x + o1 + wP, x + wP + o2), T(x + o1 + o2))
    s = sub(a, big, f"put the triangles {x}O{o1}, {x}{o1}{o2}, {x}O{o2} for the triangle O{o1}{o2}", T(O + o1 + o2),
            T(o1 + O + x, o2 + O + x, x + o1 + o2))
    s = t.step("ax.cancel", [s], f"take away the triangles {x}O{o1}, {x}O{o2}, common to both: the triangles ODE, OEF, OFD together equal the triangle PQS")
    t.step("ax.trans", [small, s], "they make up the triangle DEF: the triangles DEF and PQS are equal")
    return t


def solve():
    g1 = _figure(0.28, 0.34, 0.38)
    g2 = _figure(0.6, 0.18, 0.22)
    t1 = _trace(g1)
    t2 = _trace(g2)
    t2.goal = g2["goal"]
    g3 = _figure(0.5, 0.23, 0.27)
    t3 = _trace(g3)
    t3.goal = g3["goal"]
    return g1, [("equal_bases_within", t1), ("equal_bases_beyond", t2), ("equal_bases_at_O", t3)]
