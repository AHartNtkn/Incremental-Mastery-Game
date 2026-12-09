KIND = "relation"


def solve():
    # the acute triangle ABC (angles 70, 80 and 30 degrees at A, B, C, so that no two of its parts are equal);
    # AD and BE at right angles to BC and CA, meeting at O
    import math
    B0, C0 = (0.12, 0.2), (0.92, 0.26)
    ux, uy = (C0[0] - B0[0]) / math.dist(B0, C0), (C0[1] - B0[1]) / math.dist(B0, C0)
    c_ = math.dist(B0, C0) * math.sin(math.radians(30)) / math.sin(math.radians(70))
    th = math.radians(80)
    A0 = (B0[0] + c_ * (ux * math.cos(th) - uy * math.sin(th)), B0[1] + c_ * (uy * math.cos(th) + ux * math.sin(th)))
    foot = lambda p, a, b: (lambda d, s: (a[0] + s * d[0], a[1] + s * d[1]))(
        (b[0] - a[0], b[1] - a[1]),
        ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))
    D0, E0 = foot(A0, B0, C0), foot(B0, C0, A0)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "D": pt("D", *D0), "E": pt("E", *E0)}
    g.update(segs("AB", "BC", "CA", "AD", "BE"))
    g["O"] = pt("O", *meet(A0, D0, B0, E0))
    g.update(l1=P.line_fact("B", "D", "C"), l2=P.line_fact("C", "E", "A"),
             l3=P.line_fact("A", "O", "D"), l4=P.line_fact("B", "O", "E"),
             h1=eq([ang("A", "D", "B")], ["R"]), h2=eq([ang("A", "D", "C")], ["R"]),
             h3=eq([ang("B", "E", "A")], ["R"]), h4=eq([ang("B", "E", "C")], ["R"]),
             goal=eq([P.rect("A", "O", "O", "D")], [P.rect("B", "O", "O", "E")]))
    t, (A, B, C, D, E, O) = setup(g, *"ABCDEO")
    K = t.tool("c.I10", [A, B], "K", "bisect AB at K")
    eK = pick(K, eq([seg("A", "K")], [seg("K", "B")]))
    sA = power(t, A, B, D, K, O, eK, t.g("h1"), "A", "D", C)
    sB = power(t, B, A, E, K, O, eK, t.g("h3"), "B", "E", C)
    e = t.step("lem.sq_of_equal", [eK], "AK equals KB, so the squares on them are equal")
    w = t.step("ax.trans", [sA, e], "so the rectangle AO, OD with the square on OK equals the square on KB")
    w = t.step("ax.trans", [w, sB], "which is the rectangle BO, OE with the square on OK")
    t.step("ax.cancel", [w], "take the square on OK from both: the rectangle AO, OD equals the rectangle BO, OE")
    return g, [("middle_of_AB", t)]


def power(t, A, B, D, K, O, eK, hD, a, d, away):
    """The chord AD of the circle on AB (the angle ADB right), O on it, K the middle of AB: the square on AK
    equals the rectangle AO, OD with the square on OK. Returns that step."""
    b, k, o = B.value["pt"], K.value["pt"], O.value["pt"]
    f = s4_fresh(t, 1)[0]
    F = t.tool("c.I12", [K, A, D], f, f"from {k} let fall the perpendicular {k}{f} on {a}{d}")
    rA = pick(F, eq([ang(k, f, a)], ["R"]))
    r2 = t.step("fig.same_angle", [A, D, B, F], f"{f} is on {d}{a}, so the angle {f}{d}{b} is the angle {a}{d}{b}")
    r3 = t.step("ax.trans", [r2, hD], f"so the angle {f}{d}{b} is a right angle")
    r4 = t.step("ax.trans", [rA, r3], f"so the exterior angle {a}{f}{k} equals the interior opposite angle {f}{d}{b}")
    pKF = t.step("I.28", [r4, F, K, D, B, F, D, A],
                 f"{a}{d} falls on {f}{k} and {d}{b} making the exterior angle {a}{f}{k} equal to the interior opposite "
                 f"angle {f}{d}{b}: {k}{f} is parallel to {b}{d}")
    eF = s4_mid_parallel(t, A, B, D, K, F, eK, pKF,
                         f"{k}{f} is drawn through the middle point {k} of {a}{b} parallel to {b}{d}: it bisects {a}{d}, so {a}{f} equals {f}{d}")
    side = t.step("rec.ray", [F, A, O], f"{o} lies on {f}{a}" if on_ray(t, F, A, O) else f"{o} lies on {f}{d}",
                  decision=(["same", "opposite"], f"whether {o} lies between {f} and {a} or between {f} and {d}")).value
    if side == "same":
        x1 = t.step("fig.same_angle", [A, F, K, O], f"{o} is on {f}{a}, so the angle {k}{f}{o} is the angle {k}{f}{a}")
        rO = t.step("ax.trans", [x1, rA], f"so the angle {k}{f}{o} is a right angle")
        half = s4_ii5(t, D, A, F, O, eF, f"{d}{a} is bisected at {f} and cut unequally at {o}: the square on {f}{a} "
                      f"equals the rectangle {d}{o}, {o}{a} with the square on {f}{o}", away=away)
    else:
        # O is on FD: the line is cut unequally on FA at O', as far from F as O, and the rectangle AO', O'D is
        # contained by straight lines equal to OD, AO
        x1 = t.step("I.13", [K, F, A, D], f"{k}{f} stands on {a}{d}: the angles {k}{f}{a} and {k}{f}{d} together equal two right angles")
        x2 = t.step("ax.subst", [x1, rA], f"the angle {k}{f}{a} is a right angle", out=ang(k, f, a))
        x3 = t.step("ax.cancel", [x2], f"take a right angle from both: the angle {k}{f}{d} is a right angle")
        x4 = t.step("fig.same_angle", [D, F, K, O], f"{o} is on {f}{d}, so the angle {k}{f}{o} is the angle {k}{f}{d}")
        rO = t.step("ax.trans", [x4, x3], f"so the angle {k}{f}{o} is a right angle")
        q = s4_fresh(t, 1)[0]
        circ = t.step("g.circle", [F, O], f"with centre {f} and distance {f}{o} describe a circle")
        m = t.coords
        u = P.sub(m[a], m[f])
        Q = t.step("g.mark", [circ, t.segs["".join(sorted(a + d))], F, O, A, D], f"mark {q}, where the circle cuts {f}{a}",
                   result=pt(q, *P.add_at(m[f], u, P.dist(m[f], m[o]))))
        eQ = t.step("def.circle", [circ, F, O, Q], f"{q} is on the circle with centre {f} through {o}, so {f}{q} equals {f}{o}")
        y1 = t.step("fig.seg_sum", [A, Q, F], f"{q} is on {a}{f}, so {a}{f} is {a}{q}, {q}{f} together")
        y2 = t.step("fig.seg_sum", [F, O, D], f"{o} is on {f}{d}, so {f}{d} is {f}{o}, {o}{d} together")
        y3 = t.step("ax.subst", [eF, y1], f"put {a}{q}, {q}{f} for {a}{f}", out=seg(a, f))
        y4 = t.step("ax.subst", [y3, y2], f"and {f}{o}, {o}{d} for {f}{d}", out=seg(f, d))
        eU = t.step("ax.subtract", [y4, eQ], f"take away the equals {q}{f}, {f}{o}: {a}{q} equals {o}{d}",
                    result=eq([seg(a, q)], [seg(o, d)]))
        z1 = t.step("fig.seg_sum", [A, F, O], f"{f} is on {a}{o}, so {a}{o} is {a}{f}, {f}{o} together")
        z2 = t.step("fig.seg_sum", [Q, F, D], f"{f} is on {q}{d}, so {q}{d} is {q}{f}, {f}{d} together")
        z3 = t.step("ax.add", [eF, eQ], f"add the equals {f}{o}, {f}{q} to the equals {a}{f}, {f}{d}",
                    result=eq([seg(a, f), seg(f, o)], [seg(f, d), seg(f, q)]))
        z4 = t.step("ax.subst", [z3, z1], f"{a}{f}, {f}{o} together are {a}{o}", out=seg(a, f))
        eV = t.step("ax.subst", [z4, z2], f"and {q}{f}, {f}{d} together are {q}{d}: {q}{d} equals {a}{o}", out=seg(f, d))
        h5 = s4_ii5(t, D, A, F, Q, eF,
                    f"{d}{a} is bisected at {f} and cut unequally at {q}: the square on {f}{a} equals the rectangle {d}{q}, "
                    f"{q}{a}, which is the rectangle {a}{o}, {o}{d}, with the square on {f}{q}", away=away, as_rect=(eV, eU))
        sq = t.step("lem.sq_of_equal", [eQ], f"{f}{q} equals {f}{o}, so the squares on them are equal")
        half = t.step("ax.subst", [h5, sq], f"put the square on {f}{o} for the square on {f}{q}", out="S:" + "".join(sorted(f + q)))
    q1 = t.step("I.47", [rA], f"{a}{f}{k} is right-angled at {f}: the square on {a}{k} equals the squares on {a}{f}, {f}{k}")
    q2 = t.step("I.47", [rO], f"{o}{f}{k} is right-angled at {f}: the square on {o}{k} equals the squares on {o}{f}, {f}{k}")
    w = t.step("ax.subst", [q1, half], f"put the rectangle {a}{o}, {o}{d} with the square on {f}{o} for the square on {a}{f}",
               out="S:" + "".join(sorted(a + f)))
    return t.step("ax.subst", [w, q2], f"put the square on {o}{k} for the squares on {o}{f}, {f}{k}: the square on {a}{k} "
                  f"equals the rectangle {a}{o}, {o}{d} with the square on {o}{k}", out="S:" + "".join(sorted(f + o)))


def on_ray(t, V, A, X):
    m = t.coords
    v, a, x = (m[p.value["pt"]] for p in (V, A, X))
    return (a[0] - v[0]) * (x[0] - v[0]) + (a[1] - v[1]) * (x[1] - v[1]) > 0


def meet(p, q, r, s):
    den = (p[0] - q[0]) * (r[1] - s[1]) - (p[1] - q[1]) * (r[0] - s[0])
    u = ((p[0] - r[0]) * (r[1] - s[1]) - (p[1] - r[1]) * (r[0] - s[0])) / den
    return p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])
