KIND = "construction"

# Given: the straight line UV (the radius), the point P, and the circle with centre O drawn through K.
# Asked: a circle of radius UV through P touching the given circle. Where P lies decides the construction:
# - P without the given circle: the circle sought touches it without; its centre X is UV from P and the
#   radius of the given circle and UV together from O;
# - P within it: the circle sought lies within the given one (a circle through P that held the given circle
#   within it would pass outside the given circle at P), so UV is less than the radius, and X is UV from P
#   and the radius less UV from O;
# - P on it: the circles touch at P, and X is on OP produced, UV beyond P.
# (Where the two circles that place X do not meet, no circle of radius UV through P touches the given one.)

PLAN = (["touch without", "touch within", "touch at P"],
        "whether P lies without the given circle, within it, or on it")


def _meet(m, c1, R1, c2, R2):
    """One of the points where the circle about c1 with radius R1 cuts the circle about c2 with radius R2."""
    d = math.dist(m[c1], m[c2])
    a = (d * d + R1 * R1 - R2 * R2) / (2 * d)
    h = math.sqrt(R1 * R1 - a * a)
    e = ((m[c2][0] - m[c1][0]) / d, (m[c2][1] - m[c1][1]) / d)
    return (m[c1][0] + a * e[0] - h * e[1], m[c1][1] + a * e[1] + h * e[0])


def _without():
    O0, r, rho = (0.33, 0.42), 0.17, 0.13
    K0 = (O0[0] + r * math.cos(math.radians(200)), O0[1] + r * math.sin(math.radians(200)))
    P0 = (0.7, 0.58)
    U0, V0 = (0.6, 0.12), (0.6 + rho * math.cos(math.radians(12)), 0.12 + rho * math.sin(math.radians(12)))
    g = {k: pt(k, *v) for k, v in zip("OKPUV", (O0, K0, P0, U0, V0))}
    kO = {"circle": ["O", "K"]}
    g.update(segs("UV"))
    g.update(kO=kO, goal=[eq([seg("P", "X")], [seg("U", "V")]), ["touch_out", "OK", "XP", "T"]])
    t, (O, K, Pp, U, V) = setup(g, *"OKPUV")
    t.plan(*PLAN[:1], "touch without", PLAN[1], "P lies without the given circle: the circle sought touches it without")
    ray = t.produce(O, K, "produce the radius OK beyond K")
    L = t.tool("c.I3", [ray, O, K, U, V], "L", "from OK produced cut off KL equal to UV, so that OL is the two radii together")
    c1 = t.step("g.circle", [O, L], "with centre O and distance OL describe a circle: the centre sought is on it")
    M = t.tool("c.I2", [Pp, U, V], "M", "at the point P place the straight line PM equal to UV")
    c2 = t.step("g.circle", [Pp, M], "with centre P and distance PM describe a circle: the centre sought is on it")
    m = t.coords
    d = math.dist(m["O"], m["P"])
    R1, R2 = math.dist(m["O"], m["L"]), math.dist(m["P"], m["M"])
    a = (d * d + R1 * R1 - R2 * R2) / (2 * d)
    h = math.sqrt(R1 * R1 - a * a)
    e = ((m["P"][0] - m["O"][0]) / d, (m["P"][1] - m["O"][1]) / d)
    X0 = (m["O"][0] + a * e[0] - h * e[1], m["O"][1] + a * e[1] + h * e[0])
    X = t.step("g.mark", [c1, c2, O, L, Pp, M], "mark X, where the two circles cut one another", result=pt("X", *X0),
               free="either point where the circles cut: the same construction")
    sOX = t.step("g.join", [O, X], "join OX")
    T0 = (m["O"][0] + r * (X0[0] - m["O"][0]) / R1, m["O"][1] + r * (X0[1] - m["O"][1]) / R1)
    T = t.step("g.mark", [sOX, t.g("kO"), O, X, O, K], "mark T, where OX meets the given circle", result=pt("T", *T0))
    c3 = t.step("g.circle", [X, Pp], "with centre X and distance XP describe a circle")
    # its radius is UV
    s1 = t.step("def.circle", [c2, Pp, M, X], "X is on the circle with centre P: PX equals PM")
    s2 = t.step("ax.trans", [s1, pick(M, eq([seg("M", "P")], [seg("U", "V")]))], "and PM equals UV: so PX equals UV")
    # it passes through T
    s3 = t.step("def.circle", [c1, O, L, X], "X is on the circle with centre O and distance OL: OX equals OL")
    s4 = t.step("fig.seg_sum", [O, K, L], "K is on OL: OL is OK and KL together")
    s5 = t.step("fig.seg_sum", [O, T, X], "T is on OX: OX is OT and TX together")
    s6 = t.step("def.circle", [t.g("kO"), O, K, T], "T is on the given circle: OT equals OK")
    s7 = t.step("ax.trans", [s5, s3], "so OT and TX together equal OL")
    s8 = t.step("ax.trans", [s7, s4], "and so equal OK and KL together")
    s9 = t.step("ax.subst", [s8, s6], "OT equals OK", out=seg("O", "K"))
    s10 = t.step("ax.cancel", [s9], "take OT from both: TX equals KL")
    s11 = t.step("ax.trans", [s10, pick(L, eq([seg("K", "L")], [seg("U", "V")]))], "and KL equals UV: so TX equals UV")
    s12 = t.step("ax.trans", [s2, s11], "both equal UV: XP equals XT")
    s13 = t.step("def.circle", [c3, X, Pp, T, s12], "XT equals XP, the radius: T is on the circle with centre X")
    # the circles touch at T
    ang0 = math.atan2(T0[1] - X0[1], T0[0] - X0[0]) + math.radians(65)
    rr = math.dist(X0, P0)
    W0 = (X0[0] + rr * math.cos(ang0), X0[1] + rr * math.sin(ang0))
    W = t.step("g.point", [c3, X, Pp], "take any point W of the circle with centre X other than T", result=pt("W", *W0),
               free="any point of the circle but T: the same argument")
    t.step("g.join", [O, W], "join OW")
    t.step("g.join", [X, W], "join XW")
    s14 = t.step("I.20", [O, W, X], "the two sides OW, WX of the triangle OWX are together greater than OX")
    s15 = t.step("ax.subst", [s14, s5], "OX is OT and TX together: so OW, WX together are greater than OT, TX together", out=seg("O", "X"))
    s16 = t.step("def.circle", [c3, X, Pp, W], "W is on the circle with centre X: XW equals XP")
    s17 = t.step("ax.trans", [s16, s12], "and XP equals XT: so XW equals XT")
    s18 = t.step("ax.subtract_unequal", [s15, s17], "take the equals XW, XT from the unequals: OW is greater than OT")
    s19 = t.step("ax.trans_unequal", [s18, s6], "and OT equals OK, the radius: so OW is greater than OK")
    s20 = t.step("def.circle", [t.g("kO"), O, K, W, s19], "OW is greater than the radius: W is without the given circle")
    t.step("def.III.3", [t.g("kO"), O, K, c3, X, Pp, T, W, s20, s13],
           "the circles meet at T and any other point of the circle with centre X is without the given circle: they meet and do not cut, so they touch at T")
    return g, t


def _within():
    O0, r, rho = (0.4, 0.45), 0.3, 0.1
    K0 = (O0[0] + r * math.cos(math.radians(200)), O0[1] + r * math.sin(math.radians(200)))
    P0 = (0.52, 0.53)
    U0, V0 = (0.82, 0.08), (0.82 + rho * math.cos(math.radians(15)), 0.08 + rho * math.sin(math.radians(15)))
    g = {k: pt(k, *v) for k, v in zip("OKPUV", (O0, K0, P0, U0, V0))}
    kO = {"circle": ["O", "K"]}
    g.update(segs("UV"))
    g.update(kO=kO, h1=gt([seg("O", "K")], [seg("U", "V")]),
             goal=[eq([seg("P", "X")], [seg("U", "V")]), ["touch_in", "OK", "XP", "T"]])
    t, (O, K, Pp, U, V) = setup(g, *"OKPUV")
    t.goal = g["goal"]
    t.plan(PLAN[0], "touch within", PLAN[1],
           "P lies within the given circle: the circle sought touches it within, so UV is less than the radius OK")
    t.step("g.join", [O, K], "join the radius OK")
    L = t.tool("c.I3.on", [O, K, U, V, t.g("h1")], "L", "from KO cut off KL equal to UV, so that OL is the radius less UV")
    c1 = t.step("g.circle", [O, L], "with centre O and distance OL describe a circle: the centre sought is on it")
    M = t.tool("c.I2", [Pp, U, V], "M", "at the point P place the straight line PM equal to UV")
    c2 = t.step("g.circle", [Pp, M], "with centre P and distance PM describe a circle: the centre sought is on it")
    m = t.coords
    R1, R2 = math.dist(m["O"], m["L"]), math.dist(m["P"], m["M"])
    X0 = _meet(m, "O", R1, "P", R2)
    X = t.step("g.mark", [c1, c2, O, L, Pp, M], "mark X, where the two circles cut one another", result=pt("X", *X0),
               free="either point where the circles cut: the same construction")
    ray = t.produce(O, X, "produce OX beyond X")
    T0 = (m["O"][0] + r * (X0[0] - m["O"][0]) / R1, m["O"][1] + r * (X0[1] - m["O"][1]) / R1)
    T = t.step("g.mark", [ray, t.g("kO"), O, X, O, K], "mark T, where OX produced meets the given circle", result=pt("T", *T0))
    c3 = t.step("g.circle", [X, Pp], "with centre X and distance XP describe a circle")
    # its radius is UV
    s1 = t.step("def.circle", [c2, Pp, M, X], "X is on the circle with centre P: PX equals PM")
    s2 = t.step("ax.trans", [s1, pick(M, eq([seg("M", "P")], [seg("U", "V")]))], "and PM equals UV: so PX equals UV")
    # it passes through T
    s3 = t.step("def.circle", [c1, O, L, X], "X is on the circle with centre O and distance OL: OX equals OL")
    s4 = t.step("fig.seg_sum", [O, L, K], "L is on OK: OK is OL and LK together")
    s5 = t.step("fig.seg_sum", [O, X, T], "X is on OT: OT is OX and XT together")
    s6 = t.step("def.circle", [t.g("kO"), O, K, T], "T is on the given circle: OT equals OK")
    s7 = t.step("ax.trans", [s6, s4], "so OT equals OL and LK together")
    s8 = t.step("ax.trans", [s5, s7], "so OX and XT together equal OL and LK together")
    s9 = t.step("ax.subst", [s8, s3], "OX equals OL", out=seg("O", "X"))
    s10 = t.step("ax.cancel", [s9], "take OL from both: XT equals LK")
    s11 = t.step("ax.trans", [s10, pick(L, eq([seg("K", "L")], [seg("U", "V")]))], "and KL equals UV: so XT equals UV")
    s12 = t.step("ax.trans", [s2, s11], "both equal UV: XP equals XT")
    s13 = t.step("def.circle", [c3, X, Pp, T, s12], "XT equals XP, the radius: T is on the circle with centre X")
    # the circle with centre X touches the given one within, at T
    ang0 = math.atan2(T0[1] - X0[1], T0[0] - X0[0]) + math.radians(70)
    rr = math.dist(X0, P0)
    W0 = (X0[0] + rr * math.cos(ang0), X0[1] + rr * math.sin(ang0))
    W = t.step("g.point", [c3, X, Pp], "take any point W of the circle with centre X other than T", result=pt("W", *W0),
               free="any point of the circle but T: the same argument")
    t.step("g.join", [O, W], "join OW")
    t.step("g.join", [X, W], "join XW")
    s14 = t.step("I.20", [O, X, W], "the two sides OX, XW of the triangle OXW are together greater than OW")
    s16 = t.step("def.circle", [c3, X, Pp, W], "W is on the circle with centre X: XW equals XP")
    s17 = t.step("ax.trans", [s16, s12], "and XP equals XT: so XW equals XT")
    s15 = t.step("ax.subst", [s14, s17], "XW equals XT: so OX, XT together are greater than OW", out=seg("W", "X"))
    s18 = t.step("ax.subst", [s15, s5], "OX, XT together are OT: OT is greater than OW", out=seg("O", "X"))
    s19 = t.step("ax.subst", [s18, s6], "and OT equals OK, the radius: so OK is greater than OW", out=seg("O", "T"))
    s20 = t.step("def.circle", [t.g("kO"), O, K, W, s19], "OW is less than the radius: W is within the given circle")
    t.step("def.III.3", [t.g("kO"), O, K, c3, X, Pp, T, W, s20, s13],
           "the circles meet at T and any other point of the circle with centre X is within the given circle: they meet and do not cut, so the circle with centre X touches the given one within, at T")
    return g, t


def _on():
    O0, r, rho = (0.35, 0.45), 0.17, 0.13
    K0 = (O0[0] + r * math.cos(math.radians(200)), O0[1] + r * math.sin(math.radians(200)))
    P0 = (O0[0] + r * math.cos(math.radians(40)), O0[1] + r * math.sin(math.radians(40)))
    U0, V0 = (0.6, 0.12), (0.6 + rho * math.cos(math.radians(12)), 0.12 + rho * math.sin(math.radians(12)))
    kO = {"circle": ["O", "K"]}
    g = {k: pt(k, *v) for k, v in zip("OKPUV", (O0, K0, P0, U0, V0))}
    g["P"] = dict(g["P"], on=[kO])
    g.update(segs("UV"))
    g.update(kO=kO, goal=[eq([seg("P", "X")], [seg("U", "V")]), ["touch_out", "OK", "XP", "P"]])
    t, (O, K, Pp, U, V) = setup(g, *"OKPUV")
    t.goal = g["goal"]
    t.plan(PLAN[0], "touch at P", PLAN[1], "P lies on the given circle: the circle sought touches it at P")
    t.step("g.join", [O, Pp], "join OP")
    ray = t.produce(O, Pp, "produce OP beyond P")
    X = t.tool("c.I3", [ray, O, Pp, U, V], "X", "from OP produced cut off PX equal to UV")
    c3 = t.step("g.circle", [X, Pp], "with centre X and distance XP describe a circle: its radius XP is UV")
    eX = pick(X, eq([seg("P", "X")], [seg("U", "V")]))
    # the circles touch at P
    m = t.coords
    X0 = m["X"]
    ang0 = math.atan2(P0[1] - X0[1], P0[0] - X0[0]) + math.radians(75)
    W0 = (X0[0] + rho * math.cos(ang0), X0[1] + rho * math.sin(ang0))
    W = t.step("g.point", [c3, X, Pp], "take any point W of the circle with centre X other than P", result=pt("W", *W0),
               free="any point of the circle but P: the same argument")
    t.step("g.join", [O, W], "join OW")
    t.step("g.join", [X, W], "join XW")
    s1 = t.step("I.20", [O, W, X], "the two sides OW, WX of the triangle OWX are together greater than OX")
    s2 = t.step("fig.seg_sum", [O, Pp, X], "P is on OX: OX is OP and PX together")
    s3 = t.step("ax.subst", [s1, s2], "so OW, WX together are greater than OP, PX together", out=seg("O", "X"))
    s4 = t.step("def.circle", [c3, X, Pp, W], "W is on the circle with centre X: XW equals XP")
    s5 = t.step("ax.subtract_unequal", [s3, s4], "take the equals XW, XP from the unequals: OW is greater than OP")
    s6 = t.step("def.circle", [t.g("kO"), O, K, Pp], "P is on the given circle: OP equals OK")
    s7 = t.step("ax.trans_unequal", [s5, s6], "and OP equals OK, the radius: so OW is greater than OK")
    s8 = t.step("def.circle", [t.g("kO"), O, K, W, s7], "OW is greater than the radius: W is without the given circle")
    t.step("def.III.3", [t.g("kO"), O, K, c3, X, Pp, Pp, W, s8],
           "the circles meet at P and any other point of the circle with centre X is without the given circle: they meet and do not cut, so they touch at P")
    return g, t


def solve():
    g, t1 = _without()
    _, t2 = _within()
    _, t3 = _on()
    return g, [("centre_on_two_circles", t1), ("centre_on_two_circles", t2), ("centre_on_the_radius_produced", t3)]
