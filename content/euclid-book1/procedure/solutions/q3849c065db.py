KIND = "construction"

# The data: the side AB and six angles, given apart (three drawn at C, three at M); the angles BAG, ABG are two
# angles of the triangle ABG of the figure, so together they are less than two right angles, and so for GBH, BGH
# and for HBL, BHL (the statement gives them as angles of a figure). The figure ABLHG is made from them by three
# triangles: on AB, then on BG, then on BH, each by I.23 at both ends of its base and Postulate 5.

# the figure the data are read off (only its angles enter the given figure)
_FIG = {"A": (0.12, 0.10), "B": (0.47, 0.06), "L": (0.66, 0.40), "H": (0.46, 0.66), "G": (0.13, 0.50)}


def _deg(a, v, b):
    pa, pv, pb = _FIG[a], _FIG[v], _FIG[b]
    u, w = P.sub(pa, pv), P.sub(pb, pv)
    return math.degrees(math.atan2(abs(P.cross(u, w)), P.dot(u, w)))


def _fan(V, at, specs):
    """Given angles drawn at the vertex V: each spec (its two arm names, its size, the direction of its first arm
    in degrees, the lengths of its arms)."""
    out = {V: pt(V, *at)}
    for (p, q), size, start, (l1, l2) in specs:
        for n, deg, ln in ((p, start, l1), (q, start + size, l2)):
            out[n] = pt(n, at[0] + ln * math.cos(math.radians(deg)), at[1] + ln * math.sin(math.radians(deg)))
    return out


def _arm(t, R, V, X, P1, Q, P2, name, away, reason):
    """At V on VX construct the angle equal to the given angle P1 Q P2 (I.23), its arm on the side of VX away
    from the point `away` (or towards it when away is negated by a leading '-'). Returns the free point."""
    m = t.coords
    towards = away.startswith("-")
    away = away.lstrip("-")
    for a, b in ((P1, P2), (P2, P1)):
        at0 = P.WANT["c.I23"]([R[V].value, R[X].value, R[a].value, R[Q].value, R[b].value], name)[0]
        if P.same_side(at0, m[away], m[V], m[X]) == towards:
            return free_point(t, "c.I23", [R[V], R[X], R[a], R[Q], R[b]], name, reason)
    raise AssertionError("no side")


def _triangle(t, R, X, Y, aX, aY, nX, nY, top, hsum, away):
    """On the base XY: at X the angle aX (three names of a given angle), at Y the angle aY, the arms on the side
    of XY away from `away`; they meet at `top` (Postulate 5). Returns the steps stating the angles at X and Y of the
    triangle equal to the given ones."""
    U = _arm(t, R, X, Y, *aX, nX, away, f"at {X} on {X}{Y} construct the angle {Y}{X}{nX} equal to the given angle {''.join(aX)}")
    R[nX] = U
    t.step("g.join", [R[X], U], f"draw {X}{nX}")
    V = _arm(t, R, Y, X, *aY, nY, "-" + nX, f"at {Y} on {Y}{X} construct the angle {X}{Y}{nY} equal to the given angle {''.join(aY)}, on the same side")
    R[nY] = V
    t.step("g.join", [R[Y], V], f"draw {Y}{nY}")
    eX = pick(U, P.facts_of(U.value)[0])
    eY = pick(V, P.facts_of(V.value)[0])
    s = t.step("ax.subst", [hsum, eX], f"the angle {nX}{X}{Y} equals {''.join(aX)}", out=ang(*aX))
    s = t.step("ax.subst", [s, eY], f"and {X}{Y}{nY} equals {''.join(aY)}: the angles {nX}{X}{Y}, {X}{Y}{nY} together are less than two right angles",
               out=ang(*aY))
    m = t.coords
    at = _line_meet(m[X], m[nX], m[Y], m[nY])[0]
    where = P.PRODUCTIONS["post.5"]["run"]([s.value, U.value, V.value, R[X].value, R[Y].value])
    t.step("post.5", [s, U, V, R[X], R[Y]],
           f"{X}{Y} falls on {X}{nX} and {Y}{nY} making the interior angles on one side less than two right angles: produced, they meet on that side, {where}",
           decision=(P.meets_options(X, nX, Y, nY),
                     f"where the straight lines {X}{nX} and {Y}{nY}, which Postulate 5 says meet, meet: between {X} and {nX}, at {nX} or beyond it, and between {Y} and {nY}, at {nY} or beyond it"))
    o1 = line_through(t, R[X], U, at, f", till it meets {Y}{nY}")
    o2 = line_through(t, R[Y], V, at)
    ends = [k for o in (o1, o2) for k in (o.value.get("seg") or o.value.get("ray"))]
    T = t.step("g.mark", [o1, o2] + [R[k] for k in dict.fromkeys(ends)], f"mark {top} where they meet", result=pt(top, *at))
    R[top] = T
    a1 = t.step("fig.same_angle", [U, R[X], R[Y], T], f"{top} is on {X}{nX}: the angle {top}{X}{Y} is the angle {nX}{X}{Y}")
    a2 = t.step("fig.same_angle", [V, R[Y], R[X], T], f"{top} is on {Y}{nY}: the angle {X}{Y}{top} is the angle {X}{Y}{nY}")
    return (t.step("ax.trans", [a1, eX], f"so the angle {top}{X}{Y} equals the given angle {''.join(aX)}"),
            t.step("ax.trans", [a2, eY], f"and the angle {X}{Y}{top} equals the given angle {''.join(aY)}"))


def solve():
    a1, a2, a3 = _deg("B", "A", "G"), _deg("A", "B", "G"), _deg("G", "B", "H")
    a4, a5, a6 = _deg("B", "G", "H"), _deg("H", "B", "L"), _deg("B", "H", "L")
    g = {"A": pt("A", 0.06, 0.08), "B": pt("B", 0.35, 0.03)}
    g.update(_fan("C", (0.74, 0.16), [(("D", "E"), a1, 97, (0.12, 0.09)), (("F", "I"), a2, 205, (0.1, 0.13)),
                                       (("J", "K"), a3, -38, (0.11, 0.1))]))
    g.update(_fan("M", (0.78, 0.62), [(("N", "O"), a4, 120, (0.1, 0.12)), (("P", "Q"), a5, 233, (0.13, 0.1)),
                                       (("S", "T"), a6, -22, (0.09, 0.11))]))
    g.update(segs("AB", "CD", "CE", "CF", "CI", "CJ", "CK", "MN", "MO", "MP", "MQ", "MS", "MT"))
    g.update(h1=gt(["R", "R"], [ang("D", "C", "E"), ang("F", "C", "I")]),
             h2=gt(["R", "R"], [ang("J", "C", "K"), ang("N", "M", "O")]),
             h3=gt(["R", "R"], [ang("P", "M", "Q"), ang("S", "M", "T")]))
    g["goal"] = [eq([ang("B", "A", "G")], [ang("D", "C", "E")]), eq([ang("A", "B", "G")], [ang("F", "C", "I")]),
                 eq([ang("G", "B", "H")], [ang("J", "C", "K")]), eq([ang("B", "G", "H")], [ang("N", "M", "O")]),
                 eq([ang("H", "B", "L")], [ang("P", "M", "Q")]), eq([ang("B", "H", "L")], [ang("S", "M", "T")])]
    names_ = "ABCDEFIJKMNOPQST"
    t, refs = setup(g, *names_)
    R = dict(zip(names_, refs))
    # the triangle ABG on either side of AB (the same construction; here the side away from C); then GBH on the
    # side of BG away from A, and HBL on the side of BH away from G, so that the figure goes round B in order.
    # Its sides AG, GH, HL, LB are drawn by the arms that meet at G, H and L.
    gA, gB = _triangle(t, R, "A", "B", ("D", "C", "E"), ("F", "C", "I"), "U", "V", "G", t.g("h1"), "-C")
    gB2, gG = _triangle(t, R, "B", "G", ("J", "C", "K"), ("N", "M", "O"), "W", "X", "H", t.g("h2"), "A")
    hB, hH = _triangle(t, R, "B", "H", ("P", "M", "Q"), ("S", "M", "T"), "Y", "Z", "L", t.g("h3"), "G")
    assert all(t.drawn(x, y) for x, y in ("AG", "GH", "HL", "LB"))
    t.step("g.state", [gA, gB, gB2, gG, hB, hH],
           "ABLHG is the figure: on the side AB, its angles BAG, ABG, GBH, BGH, HBL, BHL are the given angles")
    return g, [("triangles_on_the_diagonals", t)]
