"""q8472076c5d: two fixed circles and a variable circle touching both; the straight line joining the points of
contact passes through a fixed point.

The fixed point S is found from the fixed circles alone: through E draw the radius EH parallel to the radius OA,
the same way where the variable circle touches the two alike, the opposite way where not; AH meets the line of
centres at S, and the rectangle OS, LB equals the rectangle OA, OE, where LB is the difference (the sum) of the
radii (lem:line_through_ends_of_parallel_radii_cuts_line_of_centres_where_rectangles_equal). For any variable
circle (centre X) touching at P and Q, each contact is on its line of centres (III.11, III.12 proved from Book I);
QP meets the circle with centre O again at N, and the isosceles triangles OPN, XPQ make ON parallel to EQ, so
NQ meets the line of centres at a point whose rectangle with LB is the same; it is S, since from O the farther
point has the greater rectangle. So PQ passes through S.

One trace for each configuration where the steps differ: the six manners of touching (the rest are the letter
swaps of these), each with the centres apart and X off the line of centres (a-f); the equal circles touched
alike, where PQ is parallel to the line of centres and there is no fixed point (g-i); X on the line of centres,
stated as a given (j-r); the fixed circles with one centre, where the fixed point is that centre (s, t)."""
KIND = "relation"
import math


def _xy(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))


def _meet_circles(c1, R1, c2, R2, sgn=1):
    d = math.dist(c1, c2)
    a = (d * d + R1 * R1 - R2 * R2) / (2 * d)
    h = math.sqrt(R1 * R1 - a * a)
    e = ((c2[0] - c1[0]) / d, (c2[1] - c1[1]) / d)
    return (c1[0] + a * e[0] - sgn * h * e[1], c1[1] + a * e[1] + sgn * h * e[0])


def figure(O0, r1, E0, r2, rho, kinds, sgn=1, aA=110, aB=-60, where="off"):
    """The givens: the fixed circles (centre O through A, centre E through B; where="one", one centre O, the
    second through B), the variable circle (centre X through P) touching the first at P and the second at Q in the
    manners `kinds`; where="on": X on the line of centres, stated as a given (l0)."""
    d = {"out": lambda r: rho + r, "Win": lambda r: r - rho, "Cin": lambda r: rho - r}
    d1, d2 = d[kinds[0]](r1), d[kinds[1]](r2)
    if where == "one":
        X0 = _xy(O0, d1, 20)
        assert abs(d1 - d2) < 1e-12
        E0 = O0
    elif where == "on":
        # X on the line of centres, on the side of O towards E (sgn) or away from it
        u = P.sub(E0, O0); L = math.hypot(*u)
        X0 = P.add_at(O0, u, sgn * d1)
        assert abs(math.dist(X0, E0) - d2) < 1e-9, (math.dist(X0, E0), d2)
    else:
        X0 = _meet_circles(O0, d1, E0, d2, sgn)
    def contact(C, r, kind):
        u = P.sub(X0, C); L = math.hypot(*u); u = (u[0] / L, u[1] / L)
        return (C[0] + r * u[0], C[1] + r * u[1]) if kind != "Cin" else (C[0] - r * u[0], C[1] - r * u[1])
    P0, Q0 = contact(O0, r1, kinds[0]), contact(E0, r2, kinds[1])
    e = "O" if where == "one" else "E"
    k1, k2, kW = {"circle": ["O", "A"]}, {"circle": [e, "B"]}, {"circle": ["X", "P"]}
    g = {"O": pt("O", *O0), "A": pt("A", *_xy(O0, r1, aA)), "B": pt("B", *_xy(E0, r2, aB)),
         "X": pt("X", *X0), "P": dict(pt("P", *P0), on=[k1]), "Q": dict(pt("Q", *Q0), on=[k2, kW])}
    if where != "one":
        g["E"] = pt("E", *E0)
    def touch(kind, cn, T):
        if kind == "out":
            a, b = sorted([cn, "XP"])
            return ["touch_out", a, b, T]
        return ["touch_in", cn, "XP", T] if kind == "Win" else ["touch_in", "XP", cn, T]
    g.update(k1=k1, k2=k2, kW=kW, h1=touch(kinds[0], "OA", "P"), h2=touch(kinds[1], e + "B", "Q"))
    if where == "on":
        g["l0"] = P.line_fact(*P.order_on_line(["O", "X", "E"], {"O": O0, "X": X0, "E": E0}))
    return g


def vertical(t, A, B, C, D, E, lAB):
    """The straight lines AB and CD cut at E, AB a straight line a proposition proved (it is read only by citing
    it): the vertical angles AEC, BED are equal, by Euclid's proof of I.15 (I.13 twice, then take the common
    angle away). Returns that step."""
    a, b, c, d, e = (x.value["pt"] for x in (A, B, C, D, E))
    s1 = t.step("I.13", [A, E, C, D], f"{a}{e} stands on {c}{d}: the angles {a}{e}{c}, {a}{e}{d} together equal two right angles")
    s2 = t.step("I.13", [D, E, A, B, lAB], f"{d}{e} stands on {a}{b}: the angles {d}{e}{a}, {d}{e}{b} together equal two right angles")
    s3 = t.step("ax.trans", [s1, s2], f"so the angles {a}{e}{c}, {a}{e}{d} together equal the angles {a}{e}{d}, {d}{e}{b} together")
    return t.step("ax.cancel", [s3], f"take the common angle {a}{e}{d} away: the vertical angles {a}{e}{c}, {b}{e}{d} are equal")


def fixed_point(t, O, A, E, B, k1, k2, h, sense):
    """The point S of the line of centres that the fixed circles alone determine: through E the radius EH of the
    circle with centre E parallel to the radius OA, drawn the same way (or the opposite way), and AH meets OE at S.
    Returns S and the step concluding the rectangle OS, LB equals the rectangle OA, OE (L on EB, EL equal to OA)."""
    m = t.coords
    t.step("g.join", [O, E], "join the centres O, E")
    t.step("g.join", [O, A], "join the radius OA")
    t.step("g.join", [E, B], "join the radius EB")
    if sense == "same":
        L = t.tool("c.I3.on", [B, E, O, A, h], "L", "from EB cut off EL equal to OA: LB is the difference of the radii")
    else:
        ray = t.produce(B, E, "produce BE beyond E")
        L = t.tool("c.I3", [ray, B, E, O, A], "L", "on BE produced cut off EL equal to OA: LB is the sum of the radii")
    eL = pick(L, eq([seg("E", "L")], [seg("O", "A")]))
    r2 = math.dist(m["E"], m["B"])
    u = P.sub(m["A"], m["O"]); u = (u[0] / math.hypot(*u), u[1] / math.hypot(*u))
    sg = 1 if sense == "same" else -1
    G = t.tool("c.I31.line", [E, O, A], "G", "through E draw EG parallel to OA" + ("" if sense == "same" else ", on the other side of OE from A"),
               at=P.add_at(m["E"], u, sg * 1.5 * r2))
    j = t.step("g.join", [E, G], "join EG")
    H = t.step("g.mark", [j, k2, E, G, E, B], "mark H, where EG meets the circle with centre E", result=pt("H", *P.add_at(m["E"], u, sg * r2)))
    pG = pick(G, P.par("EG", "OA"))
    pH = t.step("fig.par_on_line", [pG, E, G, H], "H is on EG: EH is parallel to OA")
    S, rect_ = line_through_ends_of_parallel_radii_cuts_line_of_centres_where_rectangles_equal(
        t, k1, O, A, k2, E, B, L, eL, A, H, pH,
        "the radii OA, EH are parallel: AH meets the line of centres at S, the rectangle OS, LB equal to the rectangle OA, OE",
        h=h if sense == "same" else None, name="S")
    return S, rect_, eL


def through_fixed_point(t, S, fixed, eL, N, Q, pNQ, h, sense, order):
    """PQ passes through S, by contradiction: were S off it, NQ (the same straight line) would meet the line of
    centres at another point S', with the rectangle OS', LB equal to the rectangle OA, OE (the parallel radii ON, EQ,
    lem:line_through_ends_of_parallel_radii_cuts_line_of_centres_where_rectangles_equal), so equal to the rectangle
    OS, LB; but of S and S' on one straight line from O the farther has the greater rectangle with LB
    (lem:rectangle_on_greater_straight_line_greater). `order`: S, P, Q in the order they lie."""
    m = t.coords
    names_ = ["O", "A", "E", "B", "L", "P", "Q", "N"]
    k1, k2 = {"circle": ["O", "A"]}, {"circle": ["E", "B"]}
    fig = {n: pt(n, *m[n]) for n in names_}
    # the supposed figure: S on the line of centres where it lies, but off PQ (not drawn to scale)
    w = P.sub(m["S"], m["O"])
    fig["S"] = pt("S", *P.add_at(m["O"], w, 1.35 * math.hypot(*w)))
    fig["N"] = dict(fig["N"], on=[k1])
    fig["P"] = dict(fig["P"], on=[k1])
    fig["Q"] = dict(fig["Q"], on=[k2])
    fig.update(k1=k1, k2=k2)
    on_line = lambda ns: P.line_fact(*P.order_on_line(list(ns), {**m, "S": tuple(fig["S"]["at"])}))
    fig.update(l1=on_line("SOE") if sense == "same" else on_line("OSE"), l2=on_line("ELB"), l3=on_line("NPQ"))
    fig.update(segs("EO", "AO", "BE", "NQ", "NO", "EQ"))
    fig.update(segs("ES") if sense == "same" else {})
    carried = [fixed, eL, pNQ] + ([h] if h is not None else [])

    def argue(sub, s_, args):
        R = {n: sub.g(n) for n in names_ + ["S"]}
        S2, r2 = line_through_ends_of_parallel_radii_cuts_line_of_centres_where_rectangles_equal(
            sub, sub.g("k1"), R["O"], R["A"], sub.g("k2"), R["E"], R["B"], R["L"], args[1], R["N"], R["Q"], args[2],
            "the radii ON, EQ are parallel: NQ meets the line of centres at a point, the rectangle of its distance from O and LB equal to the rectangle OA, OE",
            h=args[3] if len(args) > 3 else None)
        s2 = S2.value["pt"]
        e = sub.step("ax.trans", [r2, args[0]], f"so the rectangle O{s2}, LB equals the rectangle OS, LB")
        mm = sub.coords
        near, far = (S2, R["S"]) if math.dist(mm["O"], mm[s2]) < math.dist(mm["O"], mm["S"]) else (R["S"], S2)
        g_ = rectangle_on_greater_straight_line_greater(sub, R["O"], near, far, R["L"], R["B"],
                 f"{near.value['pt']} lies between O and {far.value['pt']}: the rectangle O{far.value['pt']}, LB is greater than the rectangle O{near.value['pt']}, LB")
        sub.step("ax.absurd", [e, g_], "the same rectangles both equal and unequal: impossible")
    n = t.suppose(["not", P.line_fact(*order)], fig, carried,
                  "suppose PQ did not pass through S", argue)
    return t.step("ax.not_not", [n], "so PQ passes through S")


KINDS = (["without both", "within both", "both within it", "the one within it and it within the other",
          "without the one and within the other", "without the one, the other within it"],
         "how the variable circle touches each of the fixed circles")
CENTRES = (["apart", "one centre"], "whether the fixed circles have one centre")
RADII = (["unequal", "equal"], "whether the fixed circles are equal, where the variable circle touches both alike")
WHERE_X = (["off the line of centres", "on the line of centres"], "where the centre X of the variable circle lies")


def contact_line(t, kind, k, C, Tq, h):
    """The line of centres of the fixed circle k (centre C) and the variable circle falls on their contact Tq."""
    X, kW = t.points["X"], t.g("kW")
    c, tq = C.value["pt"], Tq.value["pt"]
    if kind == "out":
        return line_of_centres_through_contact_without(
            t, C, X, Tq, h, f"the circles with centres {c} and X touch without at {tq}: {c}X passes through {tq}")
    if kind == "Win":
        return line_of_centres_through_contact(
            t, k, C, X, Tq, h, f"the variable circle touches the circle with centre {c} through {k.value['circle'][1]} within at {tq}: {c}X produced falls on {tq}")
    return line_of_centres_through_contact(
        t, kW, X, C, Tq, h, f"the circle with centre {c} through {k.value['circle'][1]} touches the variable circle within at {tq}: X{c} produced falls on {tq}")


def one_line(t, Y, want, proved, say=""):
    """Points all on one straight line, known three at a time (drawn straight lines, and `proved`, straight lines
    propositions proved): the three points `want` in one straight line. Each further three is found one of two
    ways, Y a point off the line joined to the point v that is between the others:
    (i) x, v, z in one straight line and y on vz (or vz produced): the angles Yvx, Yvz together equal two right
    angles (I.13), the angle Yvy is the angle Yvz, so Yvx, Yvy together equal two right angles and x, v, y are in
    one straight line (I.14);
    (ii) x, v, z and y, v, z each in one straight line, x and y on the same side of v: the angles Yvx, Yvy each
    make two right angles with Yvz (I.13), so are equal; were x, y, v not in one straight line, the one would be
    within the other and the angles unequal (Common notion 5).
    `say` closes the reason of the step concluding `want`, which it returns."""
    import itertools
    m = t.coords
    y_ = Y.value["pt"]
    have = {}
    for s in t.lines:
        for tr in itertools.combinations(sorted(s), 3):
            have[frozenset(tr)] = None
    for r in proved:
        have.setdefault(frozenset(P.one_fact(r.value)[1]), r)
    mid = lambda fs: next(v for v in fs if P.between(m[min(fs - {v})], m[v], m[max(fs - {v})]))
    how = {}
    while frozenset(want) not in have:
        new = {}
        for F in have:
            v = mid(F)
            for x in F - {v}:
                z = next(iter(F - {v, x}))
                for G in have:
                    if G == F or not {v, z} <= G:
                        continue
                    y = next(iter(G - {v, z}))
                    if y in F:
                        continue
                    if v == mid(G):
                        # (ii): x and y each in one straight line with v, z, beyond v from z
                        n, d = frozenset((x, y, v)), ("ii", F, G, x, v, z, y)
                    elif P.dot(P.sub(m[y], m[v]), P.sub(m[z], m[v])) > 0:
                        # (i): y on vz or vz produced
                        n, d = frozenset((x, v, y)), ("i", F, G, x, v, z, y)
                    else:
                        continue
                    if n not in have and n not in new:
                        new[n] = d
        assert new, f"no way to {want}"
        for n, d in new.items():
            have[n] = "derive"
            how[n] = d
    refs = {}

    def get(fs):
        if fs in refs:
            return refs[fs]
        if have[fs] != "derive":
            return have[fs]
        kind, F, G, x, v, z, y = how[fs]
        lF, lG = get(F), get(G)
        R_ = t.points
        end = say if fs == frozenset(want) else ""
        if not t.drawn(y_, v):
            t.step("g.join", [Y, R_[v]], f"join {y_}{v}")
        s1 = t.step("I.13", [Y, R_[v], R_[x], R_[z]] + ([lF] if lF is not None else []),
                    f"{y_}{v} stands on the straight line {x}{v}{z}: the angles {y_}{v}{x}, {y_}{v}{z} together equal two right angles")
        if kind == "i":
            s2 = t.step("fig.same_angle_on_line" if lG is not None else "fig.same_angle",
                        [R_[z], R_[v], Y, R_[y]] + ([lG] if lG is not None else []),
                        f"{y} is on {v}{z}" + ("" if P.between(m[v], m[y], m[z]) else " produced") + f": the angle {y_}{v}{y} is the angle {y_}{v}{z}")
            s3 = t.step("ax.subst", [s1, s2], f"so the angles {y_}{v}{x}, {y_}{v}{y} together equal two right angles", out=ang(y_, v, z))
            refs[fs] = t.step("I.14", [s3, Y, R_[v], R_[x], R_[y]],
                              f"{v}{x}, {v}{y} make with {v}{y_} adjacent angles together equal to two right angles: {x}, {v}, {y} are in one straight line" + end)
            return refs[fs]
        s2 = t.step("I.13", [Y, R_[v], R_[y], R_[z]] + ([lG] if lG is not None else []),
                    f"{y_}{v} stands on the straight line {y}{v}{z}: the angles {y_}{v}{y}, {y_}{v}{z} together equal two right angles")
        s3 = t.step("ax.trans", [s1, s2], f"so the angles {y_}{v}{x}, {y_}{v}{z} together equal the angles {y_}{v}{y}, {y_}{v}{z} together")
        s4 = t.step("ax.cancel", [s3], f"take the common angle {y_}{v}{z} away: the angles {y_}{v}{x}, {y_}{v}{y} are equal")
        near, far = (x, y) if math.dist(m[v], m[x]) < math.dist(m[v], m[y]) else (y, x)
        order = P.order_on_line([v, near, far], m)
        uf, uy = P.sub(m[far], m[v]), P.sub(m[y_], m[v])
        uf, uy = (uf[0] / math.hypot(*uf), uf[1] / math.hypot(*uf)), (uy[0] / math.hypot(*uy), uy[1] / math.hypot(*uy))
        w = (uf[0] + 2 * uy[0], uf[1] + 2 * uy[1])
        fig = {y_: pt(y_, *m[y_]), v: pt(v, *m[v]), far: pt(far, *m[far]),
               near: pt(near, *P.add_at(m[v], w, math.dist(m[v], m[near]) / math.hypot(*w)))}
        fig.update(segs(y_ + v, v + far, v + near))

        def argue(sub, s_, args):
            gr = sub.step("ax.whole_part_ang", [sub.g(y_), sub.g(v), sub.g(far), sub.g(near)],
                          f"{v}{near} would fall within the angle {y_}{v}{far}: the angle {y_}{v}{far} would be greater than the angle {y_}{v}{near}")
            sub.step("ax.absurd", [args[0], gr], f"but the angles {y_}{v}{far}, {y_}{v}{near} are equal: impossible")
        n = t.suppose(["not", ["line", order]], fig, [s4],
                      f"suppose {near} were not on the straight line {v}{far}", argue)
        refs[fs] = t.step("ax.not_not", [n], f"so {order[0]}, {order[1]}, {order[2]} are in one straight line" + end)
        return refs[fs]
    return get(frozenset(want))


def trace(name, O0, r1, E0, r2, rho, kinds, plan_i, aA=110, aB=-60, sgn=1, where="off"):
    g = figure(O0, r1, E0, r2, rho, kinds, sgn, aA, aB, where)
    like = (kinds[0] == "out") == (kinds[1] == "out")
    equal = abs(r1 - r2) < 1e-12
    sense = "same" if like else "opposite"
    if like and where != "one":
        g["h3"] = (eq if equal else gt)([seg("E", "B")], [seg("O", "A")])
    t, (O, A, B, X, Pp, Q) = setup(g, *"OABXPQ")
    E = t.points["E"] if where != "one" else O
    k1, k2, kW = t.g("k1"), t.g("k2"), t.g("kW")
    m = t.coords
    e_ = E.value["pt"]
    def manner(kind, which, at):
        return {"out": f"touches the circle through {which} without, at {at}",
                "Win": f"lies within the circle through {which}, touching it at {at}",
                "Cin": f"has the circle through {which} within it, touching it at {at}"}[kind]
    t.plan(KINDS[0], KINDS[0][plan_i], KINDS[1],
           f"the variable circle {manner(kinds[0], 'A', 'P')}, and {manner(kinds[1], 'B', 'Q')} (given): "
           + ("it touches them alike" if like else "it touches them not alike"))
    t.plan(CENTRES[0], CENTRES[0][where == "one"], CENTRES[1],
           "the circles through A and B have the one centre O (given)" if where == "one" else "the centres O and E are apart (given)")
    if where == "one":
        lP = contact_line(t, kinds[0], k1, O, Pp, t.g("h1"))
        lQ = contact_line(t, kinds[1], k2, O, Q, t.g("h2"))
        order = P.order_on_line(["O", "P", "Q"], m)
        g["goal"] = one_line(t, A, "OPQ", [lP, lQ], ": PQ passes through the common centre O").value
        return g, t
    if like:
        t.plan(RADII[0], RADII[0][equal], RADII[1], "the radius EB equals the radius OA (given)" if equal
               else "the radius EB is greater than the radius OA (given)")
    t.plan(WHERE_X[0], WHERE_X[0][where == "on"], WHERE_X[1],
           "X is on the straight line OE (given)" if where == "on" else "X is not on the straight line OE (given)")
    h = t.g("h3") if like else None
    if not equal:
        S, fixed, eL = fixed_point(t, O, A, E, B, k1, k2, h, sense)
    else:
        t.step("g.join", [O, E], "join the centres O, E")
    lP = contact_line(t, kinds[0], k1, O, Pp, t.g("h1"))
    lQ = contact_line(t, kinds[1], k2, E, Q, t.g("h2"))
    if where == "on":
        want = "OPQ" if equal else "SPQ"
        g["goal"] = one_line(t, A, want, [lP, lQ, t.g("l0")],
                             ": PQ falls on the line of centres" if equal else ": PQ passes through S").value
        return g, t
    t.step("g.join", [Pp, Q], "join PQ")
    u = P.sub(m["P"], m["Q"]); u = (u[0] / math.hypot(*u), u[1] / math.hypot(*u))
    bb = P.dot(P.sub(m["P"], m["O"]), u)
    atN = pt("N", *P.add_at(m["P"], u, -2 * bb))
    if kinds[0] == "out":
        ray = t.produce(Q, Pp, "produce QP beyond P")
        N = t.step("g.mark", [k1, ray, O, A, Q, Pp], "mark N, where QP produced meets the circle with centre O again", result=atN)
    elif kinds[0] == "Win":
        ray = t.produce(Pp, Q, "produce PQ beyond Q")
        N = t.step("g.mark", [k1, ray, O, A, Pp, Q], "mark N, where PQ produced meets the circle with centre O again", result=atN)
    else:
        N = t.step("g.mark", [k1, t.segs["PQ"], O, A, Pp, Q], "mark N, where PQ meets the circle with centre O again", result=atN)
    t.step("g.join", [O, N], "join ON")
    t.step("g.join", [O, Pp], "join OP")
    rP = t.step("def.circle", [k1, O, A, Pp], "P is on the circle with centre O: OP equals OA")
    rN = t.step("def.circle", [k1, O, A, N], "N is on the circle with centre O: ON equals OA")
    e = t.step("ax.trans", [rP, rN], "so OP equals ON")
    e1 = t.step("I.5", [e], "OP equals ON: the angles OPN, ONP at the base of the triangle OPN are equal")
    rQ = t.step("def.circle", [kW, X, Pp, Q], "Q is on the circle with centre X: XQ equals XP")
    e2 = t.step("I.5", [rQ], "XP equals XQ: the angles XPQ, XQP at the base of the triangle XPQ are equal")
    if kinds[0] == "out":
        v = vertical(t, O, X, N, Q, Pp, lP)
    else:
        v1 = t.step("fig.same_angle_on_line", [O, Pp, N, X, lP], "O and X are on one straight line from P, on the same side: the angle OPN is the angle XPN")
        v2 = t.step("fig.same_angle", [N, Pp, X, Q], "N and Q are on one straight line from P, on the same side: the angle XPN is the angle XPQ")
        v = t.step("ax.trans", [v1, v2], "so the angle OPN is the angle XPQ")
    c = t.step("ax.trans", [e1, v], "the angle ONP equals the angle OPN, that is the angle XPQ")
    c = t.step("ax.trans", [c, e2], "which equals the angle XQP: so the angles ONP, XQP are equal")
    if kinds[0] == "out":
        a1 = t.step("fig.same_angle", [Pp, N, O, Q], "Q is on NP produced: the angle ONQ is the angle ONP")
        a2 = t.step("fig.same_angle", [Pp, Q, X, N], "N is on QP produced: the angle XQN is the angle XQP")
        c = t.step("ax.trans", [a1, c], "so the angle ONQ equals the angle XQP")
        c = t.step("ax.trans", [c, a2], "which is the angle XQN: the alternate angles ONQ, NQX are equal")
        p = t.step("I.27", [c, O, N, Q, X, N, Q], "NQ falls on NO and QX making the alternate angles ONQ, NQX equal: NO is parallel to QX")
    elif kinds[0] == "Win":
        a1 = t.step("fig.same_angle", [Pp, N, O, Q], "Q is on NP: the angle ONQ is the angle ONP")
        c = t.step("ax.trans", [a1, c], "so the exterior angle PQX equals the interior and opposite angle QNO")
        p = t.step("I.28.ext", [c, Q, X, N, O, Q, N, Pp], "PN falls on QX and NO making the exterior angle PQX equal to the interior and opposite angle QNO: QX is parallel to NO")
    else:
        a2 = t.step("fig.same_angle", [Pp, Q, X, N], "N is on QP: the angle XQN is the angle XQP")
        c = t.step("ax.trans", [c, a2], "so the exterior angle PNO equals the interior and opposite angle NQX")
        p = t.step("I.28.ext", [c, N, O, Q, X, N, Q, Pp], "PQ falls on NO and QX making the exterior angle PNO equal to the interior and opposite angle NQX: NO is parallel to QX")
    p = t.step("fig.par_on_line", [p, Q, X, E, lQ], "E is on the straight line XQ: NO is parallel to QE")
    if equal:
        rE = t.step("def.circle", [k2, E, B, Q], "Q is on the circle with centre E: EQ equals EB")
        e3 = t.step("ax.trans", [rN, t.g("h3")], "ON equals OA, which equals EB")
        e3 = t.step("ax.trans", [e3, rE], "which equals EQ: so ON equals EQ")
        i33 = t.step("I.33", [e3, p, O, N, E, Q],
                     "ON and EQ are equal and parallel, and drawn the same way: OE and NQ, joining their ends, are equal and parallel")
        pNQ = pick(i33, P.par("OE", "NQ"))
        g["goal"] = P.par("OE", "PQ")
        t.step("fig.par_on_line", [pNQ, Q, N, Pp], "P is on NQ: PQ is parallel to OE, and so meets it nowhere")
        return g, t
    order = "".join(P.order_on_line(["S", "P", "Q"], m))
    through_fixed_point(t, S, fixed, eL, N, Q, p, h, sense, order=tuple(order))
    g["goal"] = ["line", order]
    return g, t


CONFIGS = [
    # off the line of centres, unequal circles touched alike, and not alike
    ("a", (0.32, 0.5), 0.06, (0.62, 0.5), 0.15, 0.10, ("out", "out"), 0),
    ("b", (0.45, 0.5), 0.15, (0.65, 0.5), 0.30, 0.08, ("Win", "Win"), 1),
    ("c", (0.40, 0.45), 0.05, (0.60, 0.45), 0.10, 0.25, ("Cin", "Cin"), 2),
    ("d", (0.42, 0.5), 0.08, (0.57, 0.5), 0.30, 0.14, ("Cin", "Win"), 3, 140),
    ("e", (0.40, 0.5), 0.12, (0.60, 0.5), 0.30, 0.10, ("out", "Win"), 4),
    ("f", (0.27, 0.5), 0.10, (0.57, 0.5), 0.06, 0.15, ("out", "Cin"), 5),
    # equal circles touched alike
    ("g", (0.35, 0.5), 0.08, (0.62, 0.5), 0.08, 0.10, ("out", "out"), 0),
    ("h", (0.45, 0.5), 0.20, (0.60, 0.5), 0.20, 0.08, ("Win", "Win"), 1),
    ("i", (0.42, 0.45), 0.06, (0.60, 0.45), 0.06, 0.22, ("Cin", "Cin"), 2),
    # X on the line of centres (O, X, E in that order unless sgn says otherwise)
    ("j", (0.30, 0.5), 0.06, (0.64, 0.5), 0.12, 0.08, ("out", "out"), 0, 110, -60, 1, "on"),
    ("k", (0.40, 0.5), 0.15, (0.66, 0.5), 0.27, 0.08, ("Win", "Win"), 1, 110, -60, 1, "on"),
    ("l", (0.40, 0.5), 0.05, (0.75, 0.5), 0.10, 0.25, ("Cin", "Cin"), 2, 110, -60, 1, "on"),
    ("m", (0.42, 0.5), 0.10, (0.56, 0.5), 0.34, 0.15, ("Cin", "Win"), 3, 150, -60, -1, "on"),
    ("n", (0.40, 0.5), 0.10, (0.44, 0.5), 0.30, 0.08, ("out", "Win"), 4, 125, -60, -1, "on"),
    ("o", (0.27, 0.5), 0.10, (0.27 + 0.34, 0.5), 0.06, 0.15, ("out", "Cin"), 5, 125, -60, 1, "on"),
    ("p", (0.30, 0.5), 0.08, (0.62, 0.5), 0.08, 0.08, ("out", "out"), 0, 110, -60, 1, "on"),
    ("q", (0.45, 0.5), 0.20, (0.69, 0.5), 0.20, 0.08, ("Win", "Win"), 1, 110, -60, 1, "on"),
    ("r", (0.20, 0.5), 0.06, (0.58, 0.5), 0.06, 0.25, ("Cin", "Cin"), 2, 110, -60, 1, "on"),
    # one centre
    ("s", (0.5, 0.5), 0.08, (0.5, 0.5), 0.30, 0.11, ("out", "Win"), 4, 130, -60, 1, "one"),
    ("t", (0.5, 0.5), 0.08, (0.5, 0.5), 0.30, 0.19, ("Cin", "Win"), 3, 130, -60, 1, "one"),
]


def solve():
    out, g0 = [], None
    for c in CONFIGS:
        g, t = trace(*c)
        t.goal = g["goal"]
        g0 = g0 or g
        out.append((c[0], t))
    return g0, out
