KIND = "relation"


def solve():
    # AD, BE at right angles to BC, CA, meeting at O. Where O falls decides the steps: within the triangle (every
    # angle acute) O lies within AD and BE; with an obtuse angle O lies on each of them produced. With the
    # obtuse angle at C, O lies beyond the feet D, E; with it at A, beyond A on DA and beyond E on BE (an obtuse
    # angle at B is that figure with A, D and B, E exchanged). A right angle puts O at its vertex, where one of
    # the rectangles has a side of no length, so the figure has no such triangle.
    traces = []
    g = None
    for name, (a, b) in (("acute", (57, 64)), ("obtuse_at_C", (38, 27)), ("obtuse_at_A", (112, 31))):
        gi = figure(a, b)
        g = g or gi
        traces.append((name, trace(gi)))
    return g, traces


def figure(angA, angB):
    """The triangle ABC with the angles angA, angB at A, B (degrees), the feet D, E and the meeting point O."""
    import math
    B0, C0 = (0.12, 0.2), (0.92, 0.26)
    angC = 180 - angA - angB
    ux, uy = (C0[0] - B0[0]) / math.dist(B0, C0), (C0[1] - B0[1]) / math.dist(B0, C0)
    c_ = math.dist(B0, C0) * math.sin(math.radians(angC)) / math.sin(math.radians(angA))
    th = math.radians(angB)
    A0 = (B0[0] + c_ * (ux * math.cos(th) - uy * math.sin(th)), B0[1] + c_ * (uy * math.cos(th) + ux * math.sin(th)))
    D0, E0 = foot(A0, B0, C0), foot(B0, C0, A0)
    m = {"A": A0, "B": B0, "C": C0, "D": D0, "E": E0, "O": meet(A0, D0, B0, E0)}
    g = {k: pt(k, *v) for k, v in m.items()}
    g.update(segs("AB", "BC", "CA", "AD", "BE"))
    g.update(l1=["line", P.order_on_line(list("BDC"), m)], l2=["line", P.order_on_line(list("CEA"), m)],
             l3=["line", P.order_on_line(list("AOD"), m)], l4=["line", P.order_on_line(list("BOE"), m)],
             h1=eq([ang("A", "D", "B")], ["R"]), h2=eq([ang("A", "D", "C")], ["R"]),
             h3=eq([ang("B", "E", "A")], ["R"]), h4=eq([ang("B", "E", "C")], ["R"]),
             goal=eq([P.rect("A", "O", "O", "D")], [P.rect("B", "O", "O", "E")]))
    return g


def trace(g):
    t, (A, B, C, D, E, O) = setup(g, *"ABCDEO")
    # where O lies on AD and on BE: within each, or on each produced
    pA = place(t, A, D, O)
    pB = place(t, B, E, O)
    K = t.tool("c.I10", [A, B], "K", "bisect AB at K")
    eK = pick(K, eq([seg("A", "K")], [seg("K", "B")]))
    sA = power(t, A, B, D, K, O, eK, t.g("h1"), C, pA)
    sB = power(t, B, A, E, K, O, eK, t.g("h3"), C, pB)
    e = t.step("lem.sq_of_equal", [eK], "AK equals KB, so the squares on them are equal")
    if pA == "within":
        w = t.step("ax.trans", [sA, e], "so the rectangle AO, OD with the square on OK equals the square on KB")
        w = t.step("ax.trans", [w, sB], "which is the rectangle BO, OE with the square on OK")
        t.step("ax.cancel", [w], "take the square on OK from both: the rectangle AO, OD equals the rectangle BO, OE")
    else:
        w = t.step("ax.trans", [sA, sB], "the rectangle AO, OD with the square on AK and the rectangle BO, OE with the "
                   "square on BK both equal the square on OK")
        w = t.step("ax.subst", [w, e], "put the square on KB for the square on AK", out="S:AK")
        t.step("ax.cancel", [w], "take the square on KB from both: the rectangle AO, OD equals the rectangle BO, OE")
    return t


def place(t, A, D, O):
    """Read where O lies on the straight line AD: within AD, beyond D or beyond A."""
    a, d, o = (x.value["pt"] for x in (A, D, O))
    r1 = t.step("rec.ray", [A, D, O], f"{o} lies on {a}{d}, on the side of {a} towards {d}" if on_ray(t, A, D, O)
                else f"{o} lies on {d}{a} produced beyond {a}",
                decision=(["same", "opposite"], f"whether {o} lies on the side of {a} towards {d} or on {d}{a} produced beyond {a}")).value
    if r1 == "opposite":
        return "beyond " + a
    r2 = t.step("rec.ray", [D, A, O], f"{o} lies within {a}{d}" if on_ray(t, D, A, O) else f"{o} lies on {a}{d} produced beyond {d}",
                decision=(["same", "opposite"], f"whether {o} lies within {a}{d} or on {a}{d} produced beyond {d}")).value
    return "within" if r2 == "same" else "beyond " + d


def power(t, A, B, D, K, O, eK, hD, away, where):
    """The angle ADB right, K the middle of AB, O on the straight line AD. Within AD: the square on AK equals the
    rectangle AO, OD with the square on OK. On AD produced: the square on OK equals the rectangle AO, OD with
    the square on AK. Returns that step."""
    a, b, d, k, o = (x.value["pt"] for x in (A, B, D, K, O))
    f = trace_fresh(t, 1)[0]
    F = t.tool("c.I12", [K, A, D], f, f"from {k} let fall the perpendicular {k}{f} on {a}{d}")
    rA = pick(F, eq([ang(k, f, a)], ["R"]))
    r2 = t.step("fig.same_angle", [A, D, B, F], f"{f} is on {d}{a}, so the angle {f}{d}{b} is the angle {a}{d}{b}")
    r3 = t.step("ax.trans", [r2, hD], f"so the angle {f}{d}{b} is a right angle")
    r4 = t.step("ax.trans", [rA, r3], f"so the exterior angle {a}{f}{k} equals the interior opposite angle {f}{d}{b}")
    pKF = t.step("I.28", [r4, F, K, D, B, F, D, A],
                 f"{a}{d} falls on {f}{k} and {d}{b} making the exterior angle {a}{f}{k} equal to the interior opposite "
                 f"angle {f}{d}{b}: {k}{f} is parallel to {b}{d}")
    eF = parallel_through_middle_of_side_bisects_third_side(t, A, B, D, K, F, eK, pKF,
                         f"{k}{f} is drawn through the middle point {k} of {a}{b} parallel to {b}{d}: it bisects {a}{d}, so {a}{f} equals {f}{d}")
    # the angle KFD is a right angle too
    x1 = t.step("I.13", [K, F, A, D], f"{k}{f} stands on {a}{d}: the angles {k}{f}{a} and {k}{f}{d} together equal two right angles")
    x2 = t.step("ax.subst", [x1, rA], f"the angle {k}{f}{a} is a right angle", out=ang(k, f, a))
    rD = t.step("ax.cancel", [x2], f"take a right angle from both: the angle {k}{f}{d} is a right angle")
    if where == "within":
        half = t.step("rec.ray", [F, A, O], f"{o} lies between {f} and {a}" if on_ray(t, F, A, O) else f"{o} lies between {f} and {d}",
                      decision=(["same", "opposite"], f"whether {o} lies between {f} and {a} or between {f} and {d}")).value
        end = a if half == "same" else d
    else:
        end = where[-1]
    End = A if end == a else D
    other = D if end == a else A
    x = t.step("fig.same_angle", [End, F, K, O], f"{o} is on {f}{end}, so the angle {k}{f}{o} is the angle {k}{f}{end}")
    rO = t.step("ax.trans", [x, rA if end == a else rD], f"so the angle {k}{f}{o} is a right angle")
    q1 = t.step("I.47", [rA], f"{a}{f}{k} is right-angled at {f}: the square on {a}{k} equals the squares on {a}{f}, {f}{k}")
    q2 = t.step("I.47", [rO], f"{o}{f}{k} is right-angled at {f}: the square on {o}{k} equals the squares on {o}{f}, {f}{k}")
    if where == "within":
        h = rectangle_unequal_parts_with_square_between(t, other, End, F, O, eF, f"{a}{d} is bisected at {f} and cut unequally at {o}: the square on {f}{end} "
                   f"equals the rectangle {a}{o}, {o}{d} with the square on {f}{o}", away=away)
        if end == d:
            s = t.step("lem.sq_of_equal", [eF], f"{a}{f} equals {f}{d}, so the squares on them are equal")
            h = t.step("ax.trans", [s, h], f"so the square on {a}{f} equals the rectangle {a}{o}, {o}{d} with the square on {f}{o}")
        w = t.step("ax.subst", [q1, h], f"put the rectangle {a}{o}, {o}{d} with the square on {f}{o} for the square on {a}{f}",
                   out="S:" + "".join(sorted(a + f)))
        return t.step("ax.subst", [w, q2], f"put the square on {o}{k} for the squares on {o}{f}, {f}{k}: the square on "
                      f"{a}{k} equals the rectangle {a}{o}, {o}{d} with the square on {o}{k}", out="S:" + "".join(sorted(f + o)))
    h = rectangle_on_line_produced_with_square_on_half(t, other, End, F, O, eF, f"{a}{d} is bisected at {f} and produced to {o}: the rectangle {a}{o}, "
                         f"{o}{d} with the square on {f}{end} equals the square on {f}{o}", side=away)
    if end == d:
        s = t.step("lem.sq_of_equal", [eF], f"{a}{f} equals {f}{d}, so the squares on them are equal")
        h = t.step("ax.subst", [h, s], f"put the square on {a}{f} for the square on {f}{d}", out="S:" + "".join(sorted(d + f)))
    w = t.step("ax.subst", [q2, h], f"put the rectangle {a}{o}, {o}{d} with the square on {a}{f} for the square on {f}{o}",
               out="S:" + "".join(sorted(f + o)))
    return t.step("ax.subst", [w, q1], f"put the square on {a}{k} for the squares on {a}{f}, {f}{k}: the square on "
                  f"{o}{k} equals the rectangle {a}{o}, {o}{d} with the square on {a}{k}", out="S:" + "".join(sorted(a + f)))


def on_ray(t, V, A, X):
    m = t.coords
    v, a, x = (m[p.value["pt"]] for p in (V, A, X))
    return (a[0] - v[0]) * (x[0] - v[0]) + (a[1] - v[1]) * (x[1] - v[1]) > 0


def foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    s = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return a[0] + s * d[0], a[1] + s * d[1]


def meet(p, q, r, s):
    den = (p[0] - q[0]) * (r[1] - s[1]) - (p[1] - q[1]) * (r[0] - s[0])
    u = ((p[0] - r[0]) * (r[1] - s[1]) - (p[1] - r[1]) * (r[0] - s[0])) / den
    return p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])
