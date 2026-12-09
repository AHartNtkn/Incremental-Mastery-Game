KIND = "construction"

# Three given straight lines AB, CD, EF, any two together greater than the third: the triangle ABK with AK equal to
# CD and BK equal to EF (I.22), and from each corner the perpendicular to the opposite side (I.12). Where the
# perpendiculars fall depends on the triangle's angles, so each kind of triangle is its own figure: acute-angled
# (each foot within the side), obtuse-angled at K (the feet from A and B on the sides produced beyond K) and
# right-angled at K (the sides KA, KB are the perpendiculars from A and B).

KINDS3 = ["acute-angled", "right-angled", "obtuse-angled"]


def _figure(ab, cd, ef):
    g = place([("A", (0.0, 0.0)), ("B", (ab, 0.0)),
               ("C", (-0.05, -0.2)), ("D", (-0.05 + cd, -0.2)),
               ("E", (-0.05, -0.32)), ("F", (-0.05 + ef, -0.32))], 7.0)
    g.update(segs("AB", "CD", "EF"))
    s = seg
    g.update(h1=gt([s("A", "B"), s("C", "D")], [s("E", "F")]), h2=gt([s("A", "B"), s("E", "F")], [s("C", "D")]),
             h3=gt([s("C", "D"), s("E", "F")], [s("A", "B")]))
    return g


def _triangle(t, A, B, C, D, Ee, Fp, kind, why):
    t.plan(KINDS3, kind, "whether the triangle on the three straight lines has a right or an obtuse angle", why)
    K = t.tool("c.I22", [A, B, C, D, Ee, Fp, t.g("h1"), t.g("h2"), t.g("h3")], "K",
               "any two of the three given straight lines are together greater than the third: on AB construct the triangle ABK "
               "with AK equal to CD and BK equal to EF")
    t.step("g.join", [A, K], "join AK")
    t.step("g.join", [B, K], "join BK: ABK is the triangle whose sides equal AB, CD, EF")
    return K


def _perpendicular(t, X, U, V, f):
    """From the corner X the perpendicular XF to UV (I.12); where the foot falls beyond V, UV is produced to it."""
    x, u, v = (r.value["pt"] for r in (X, U, V))
    m = t.coords
    foot = P.WANT["c.I12"]([X.value, U.value, V.value], f)[0]
    if not P.between(m[u], foot, m[v]):
        a, b = (U, V) if P.dist(foot, m[v]) < P.dist(foot, m[u]) else (V, U)
        t.produce(a, b, f"the foot falls beyond {b.value['pt']}: produce {a.value['pt']}{b.value['pt']} beyond {b.value['pt']}")
    Ft = t.tool("c.I12", [X, U, V], f, f"from the corner {x} draw {x}{f} perpendicular to the opposite side {u}{v}")
    t.step("g.join", [X, Ft], f"join {x}{f}, the perpendicular from {x}")
    return P.facts_of(Ft.value)[0]


def _goal(feet):
    return [eq([seg("A", "K")], [seg("C", "D")]), eq([seg("B", "K")], [seg("E", "F")])] + feet


def solve():
    traces = []
    # acute-angled
    g = _figure(0.5, 0.42, 0.36)
    t, (A, B, C, D, Ee, Fp) = setup(g, *"ABCDEF")
    K = _triangle(t, A, B, C, D, Ee, Fp, "acute-angled",
                  "the square on each given straight line is less than the squares on the other two: every angle of the triangle is acute, "
                  "and each perpendicular falls within the opposite side")
    feet = [_perpendicular(t, X, U, V, f) for X, U, V, f in ((K, A, B, "L"), (A, B, K, "M"), (B, K, A, "N"))]
    g["goal"] = _goal(feet)
    traces.append(("acute", t))
    # obtuse-angled at K: AB the greatest, its square greater than the squares on CD, EF
    g2 = _figure(0.56, 0.3, 0.33)
    t, (A, B, C, D, Ee, Fp) = setup(g2, *"ABCDEF")
    K = _triangle(t, A, B, C, D, Ee, Fp, "obtuse-angled",
                  "the square on AB is greater than the squares on CD, EF: the angle at K is obtuse, so the perpendiculars from A and B "
                  "fall on the sides through K produced")
    feet = [_perpendicular(t, X, U, V, f) for X, U, V, f in ((K, A, B, "L"), (A, B, K, "M"), (B, K, A, "N"))]
    t.goal = _goal(feet)
    traces.append(("obtuse", t))
    # right-angled at K: the square on AB equals the squares on CD, EF
    cd, ef = 0.3, 0.4
    g3 = _figure((cd * cd + ef * ef) ** 0.5, cd, ef)
    g3["h4"] = eq([P.sq("A", "B")], [P.sq("C", "D"), P.sq("E", "F")])
    t, (A, B, C, D, Ee, Fp) = setup(g3, *"ABCDEF")
    K = _triangle(t, A, B, C, D, Ee, Fp, "right-angled",
                  "the square on AB equals the squares on CD, EF: the triangle is right-angled at K, and its sides KA, KB are the "
                  "perpendiculars from A and B")
    e1 = t.step("lem.sq_of_equal", [pick(K, eq([seg("A", "K")], [seg("C", "D")]))], "AK equals CD, so the squares on them are equal")
    e2 = t.step("lem.sq_of_equal", [pick(K, eq([seg("B", "K")], [seg("E", "F")]))], "BK equals EF, so the squares on them are equal")
    s = t.step("ax.subst", [t.g("h4"), e1], "put the square on AK for the square on CD", out=P.sq("C", "D"))
    s = t.step("ax.subst", [s, e2], "and the square on BK for the square on EF: the square on AB equals the squares on AK, BK",
               out=P.sq("E", "F"))
    r = t.step("I.48", [s], "so the angle AKB is a right angle: AK is perpendicular to BK, and BK to AK")
    foot = _perpendicular(t, K, A, B, "L")
    t.goal = _goal([foot, r.value])
    traces.append(("right", t))
    return g, traces
