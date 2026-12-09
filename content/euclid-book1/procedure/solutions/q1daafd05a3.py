KIND = "relation"

# A triangle ABC, its circumcentre O (OA, OB, OC equal) and its symmedian point K: each AK, BK, CK makes with
# one side the angle the median from its vertex makes with the other (D, E, F the middle points of BC, CA, AB:
# the angle BAK equals the angle DAC, and so on). The circle on OK as diameter has its centre M, the middle of
# OK. The perpendicular from O on BC falls at its middle point D and meets the circle again at a; so b on CA
# (at E) and c on AB (at F). What is asked: aK, bK, cK are parallel to BC, CA, AB.
#
# The angle OaK is in a semicircle, so a right angle, and BC is at right angles to the same straight line Oa:
# so aK and BC are parallel (I.28). Where the steps differ is the order of O, a and the foot on the
# perpendicular: a lies at K's distance from the side, O at the circumcentre's. When the angle opposite the
# side is acute, O is on the vertex's side of it, beyond a (O farther from the side than K) or between the side
# and a (O nearer); when that angle is right O is the foot itself; when it is obtuse the side is between O and a.
# Three figures, one per kind of triangle, take every order: the acute triangle has sides of both acute kinds.
# Between the two acute orders is the boundary where O and K are equally far from the side: the perpendicular
# from O is then at right angles to OK and touches the circle at O, so a is O itself and aK is OK. There the
# angle in a semicircle is gone and the right angle at O comes from the touching line (III.18, proved from
# Book I); the fourth figure, an acute triangle with this boundary on BC, states it as a given (the
# perpendicular OD touches the circle at O).
#
# Left out, because the item has no meaning there: K at O (the triangle equilateral: there is no circle on OK),
# and a at K (the perpendicular from O on a side through K, the triangle isosceles on that side: a is K and aK
# is no straight line). K is within the triangle, so a never falls on the side itself. Two sides at a boundary
# at once (both touching, or one touching and the angle opposite another right) take only steps written here.

import math


def _circum(A, B, C):
    ax, ay = A
    bx, by = B
    cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy)


def _symmedian(A, B, C):
    a2, b2, c2 = P.dist(B, C) ** 2, P.dist(C, A) ** 2, P.dist(A, B) ** 2
    s = a2 + b2 + c2
    return ((a2 * A[0] + b2 * B[0] + c2 * C[0]) / s, (a2 * A[1] + b2 * B[1] + c2 * C[1]) / s)


SIDES = (("B", "C", "A", "D", "a"), ("C", "A", "B", "E", "b"), ("A", "B", "C", "F", "c"))


def _figure(A0, B0, C0, touching=None):
    """The figure on the triangle A0 B0 C0. Where O is the middle of a side (the angle opposite it right), the
    perpendicular from O on that side is drawn at O itself, which then is that side's foot. `touching` names the
    foot (D, E or F) of the side whose perpendicular touches the circle at O (O and K equally far from that side):
    that side has no point a, b or c of its own, and its goal is that OK is parallel to it."""
    O0, K0 = _circum(A0, B0, C0), _symmedian(A0, B0, C0)
    M0 = ((O0[0] + K0[0]) / 2, (O0[1] + K0[1]) / 2)
    at = {"A": A0, "B": B0, "C": C0, "O": O0, "K": K0, "M": M0}
    k = {"circle": ["M", "O"]}
    g = {n: pt(n, *at[n]) for n in "ABCOM"}
    g["K"] = dict(pt("K", *K0), on=[k])
    g.update(segs("AB", "BC", "CA"))
    g.update(k=k, l0=P.line_fact("O", "M", "K"),
             h1=eq([seg("O", "A")], [seg("O", "B")]), h2=eq([seg("O", "B")], [seg("O", "C")]))
    foot = {}
    for X, Y, Z, Fn, p in SIDES:
        mid = ((at[X][0] + at[Y][0]) / 2, (at[X][1] + at[Y][1]) / 2)
        Fx = "O" if P.dist(mid, O0) < 1e-9 else Fn
        foot[Fn] = Fx
        if Fx != "O":
            g[Fn] = pt(Fn, *mid)
        if Fn == touching:
            continue
        # where the perpendicular from O meets the circle on OK again: the foot of the perpendicular from K on it
        u = (-(at[Y][1] - at[X][1]), at[Y][0] - at[X][0])
        n = math.hypot(*u)
        u = (u[0] / n, u[1] / n)
        s = P.dot(P.sub(K0, O0), u)
        p0 = (O0[0] + s * u[0], O0[1] + s * u[1])
        g[p] = dict(pt(p, *p0), on=[k])
    # the middle points of the sides (the median's feet), on the sides; the symmedians
    for X, Y, Z, Fn, p in SIDES:
        Fx = foot[Fn]
        g[f"m{Fn}"] = P.line_fact(X, Fx, Y)
        g[f"e{Fn}"] = eq([seg(X, Fx)], [seg(Fx, Y)])
        # the symmedian from Z: the angle it makes with ZX is the angle the median makes with ZY
        g[f"k{Fn}"] = eq([ang(X, Z, "K")], [ang(Fx, Z, Y)])
        # the perpendicular from O on XY, through its foot, meets the circle again at p
        if Fn == touching:
            # the perpendicular from O on XY, OFx, touches the circle at O
            g[f"r{Fn}"] = eq([ang("O", Fx, X)], ["R"])
            g[f"t{Fn}"] = ["touch", "MO", "O" + Fx]
            g.update(segs("O" + Fx))
        elif Fx == "O":
            g[f"r{Fn}"] = eq([ang(p, "O", X)], ["R"])
            g.update(segs("O" + p))
        else:
            g[f"r{Fn}"] = eq([ang("O", Fx, X)], ["R"])
            # the perpendicular is drawn from O to the side, and on through it to p where p lies beyond
            pts3 = sorted(["O", Fx, p], key=lambda q: P.dot(P.sub(g[q]["at"], g[Fx]["at"]), P.sub(O0, g[Fx]["at"])))
            g[f"p{Fn}"] = P.line_fact(pts3[0], pts3[1], pts3[2])
            g.update(segs(pts3[0] + pts3[2]))
    g["goal"] = [P.par(("O" if Fn == touching else p) + "K", X + Y) for X, Y, Z, Fn, p in SIDES]
    return g, foot


def _parallel(t, R, X, Y, V, W, L, Fp, at_L, at_F):
    """The angles at L (on the perpendicular, the end of LK) and at the foot Fp, towards K and towards W, both
    right: LK is parallel to XY (I.28)."""
    lv, fv = L.value["pt"], Fp.value["pt"]
    s = t.step("ax.add", [at_L, at_F], f"the angles K{lv}{fv}, {lv}{fv}{W} are both right angles: together two right angles",
               result=eq([ang("K", lv, fv), ang(lv, fv, W)], ["R", "R"]))
    t.step("I.28.int", [s, L, R["K"], R[V], R[W], L, Fp],
           f"{lv}{fv} falls on {lv}K and {X}{Y} making the interior angles K{lv}{fv}, {lv}{fv}{W} on one side together two "
           f"right angles: {lv}K is parallel to {X}{Y}")


def _right_at_foot(t, R, X, Y, W, Fx, L, gv):
    """The angle LFxW is right, from gv, the right angle LFxX (L on the perpendicular at Fx; L may be O)."""
    Fp, lv = R[Fx], L.value["pt"]
    if W == X:
        return gv
    s = t.step("I.13", [L, Fp, R[X], R[Y]], f"{lv}{Fx} stands on {X}{Y}: the angles {lv}{Fx}{X}, {lv}{Fx}{Y} together are two right angles")
    s = t.step("ax.subst", [s, gv], f"the angle {lv}{Fx}{X} is a right angle", out=ang(lv, Fx, X))
    return t.step("ax.cancel", [s], f"so the angle {lv}{Fx}{Y} is a right angle")


def _touching_side(t, R, k, X, Y, Fx):
    """The perpendicular OFx from O on XY touches the circle on OK at O: a is O, and OK is parallel to XY."""
    O, K, M, Fp = R["O"], R["K"], R["M"], R[Fx]
    if not t.drawn("O", "K"):
        t.step("g.join", [O, K], "join OK")
    r = tangent_at_right_angles_to_radius(t, k, M, O, O, Fp, Fp, t.g(f"t{Fx}"),
                                          f"O{Fx} touches the circle on OK at O, so it is at right angles to MO, drawn from "
                                          f"the centre M to the point of contact")
    s = t.step("fig.same_angle", [M, O, Fp, K], f"K is on OM produced: the angle {Fx}OK is the angle {Fx}OM")
    at_O = t.step("ax.trans", [s, r], f"so the angle KO{Fx} is a right angle")
    sd = t.step("rec.side", [O, Fp, K, R[X]], f"K and {X} lie on "
                + ("the same side" if P.same_side(t.coords["K"], t.coords[X], t.coords["O"], t.coords[Fx]) else "opposite sides")
                + f" of the perpendicular O{Fx}")
    W = X if sd.value == "same" else Y
    V = Y if W == X else X
    at_F = _right_at_foot(t, R, X, Y, W, Fx, O, t.g(f"r{Fx}"))
    _parallel(t, R, X, Y, V, W, O, Fp, at_O, at_F)


PLAN = (["acute", "right", "obtuse", "touching"],
        "the angle of the triangle opposite each side, where O lies; whether a perpendicular from O touches the circle on OK")


def _trace(g, foot, opening):
    t = Trace(g)
    R = {n: t.g(n) for n in g if P.is_point(g[n])}
    k = t.g("k")
    t.plan(PLAN[0], opening[0], PLAN[1], opening[1])
    for X, Y, Z, Fn, p in SIDES:
        Fx = foot[Fn]
        if f"t{Fn}" in g:
            _touching_side(t, R, k, X, Y, Fx)
            continue
        O, K, Pp, Fp = R["O"], R["K"], R[p], R[Fx]
        t.step("g.join", [Pp, K], f"join {p}K")
        if not t.drawn(p, "O"):
            t.step("g.join", [Pp, O], f"join {p}O")
        right = angle_in_semicircle_right(t, k, R["M"], O, K, Pp,
                                       f"{p} is on the circle on the diameter OK: the angle O{p}K, in a semicircle, is a right angle")
        # which end of the side lies on K's side of the perpendicular
        sd = t.step("rec.side", [O, Pp, K, R[X]], f"K and {X} lie on "
                    + ("the same side" if P.same_side(t.coords["K"], t.coords[X], t.coords["O"], t.coords[p]) else "opposite sides")
                    + f" of the perpendicular O{p}")
        W = X if sd.value == "same" else Y
        V = Y if W == X else X
        gv = t.g(f"r{Fn}")
        if Fx == "O":
            # the perpendicular is drawn at O itself
            _parallel(t, R, X, Y, V, W, Pp, O, right, _right_at_foot(t, R, X, Y, W, "O", Pp, gv))
            continue
        # the angle at p, between pK and the perpendicular towards the side
        r1 = t.step("rec.ray", [Pp, O, Fp], (f"{Fx} lies on the ray from {p} through O" if P.on_ray(t.coords[Fx], t.coords[p], t.coords["O"]) else f"{Fx} lies on O{p} produced beyond {p}"))
        if r1.value == "same":
            at_p = t.step("fig.same_angle", [O, Pp, K, Fp], f"{Fx} is on {p}O: the angle K{p}{Fx} is the angle K{p}O")
            at_p = t.step("ax.trans", [at_p, right], f"so the angle K{p}{Fx} is a right angle")
        else:
            s = t.step("I.13", [K, Pp, O, Fp], f"K{p} stands on O{Fx}: the angles K{p}O, K{p}{Fx} together are two right angles")
            s = t.step("ax.subst", [s, right], f"the angle K{p}O is a right angle", out=ang("K", p, "O"))
            at_p = t.step("ax.cancel", [s], f"so the angle K{p}{Fx} is a right angle")
        # the angle at the foot, between the perpendicular towards p and the side towards W
        r2 = t.step("rec.ray", [Fp, O, Pp], f"{p} lies on the ray from {Fx} through O" if P.on_ray(t.coords[p], t.coords[Fx], t.coords["O"])
                    else f"{p} lies on O{Fx} produced beyond {Fx}")
        if r2.value == "same":
            q = t.step("fig.same_angle", [O, Fp, R[X], Pp], f"{p} is on {Fx}O: the angle {p}{Fx}{X} is the angle O{Fx}{X}")
            at_F = t.step("ax.trans", [q, gv], f"so the angle {p}{Fx}{X} is a right angle")
            at_F = _right_at_foot(t, R, X, Y, W, Fx, Pp, at_F)
        else:
            # the side lies between O and p: the angle at the foot towards p is vertically opposite one towards O
            oV = _right_at_foot(t, R, X, Y, V, Fx, O, gv)
            vt = t.step("I.15", [O, Pp, R[V], R[W], Fp], f"O{p} and {X}{Y} cut at {Fx}: the vertical angles O{Fx}{V}, {p}{Fx}{W} are equal")
            at_F = t.step("ax.trans", [vt, oV], f"so the angle {p}{Fx}{W} is a right angle")
        _parallel(t, R, X, Y, V, W, Pp, Fp, at_p, at_F)
    return t


def solve():
    acute = ((0.752, 0.850), (0.197, 0.138), (0.908, 0.171))
    obtuse = ((0.5, 0.62), (0.12, 0.3), (0.88, 0.34))
    # the right angle at A: A on the circle on BC as diameter
    B0, C0 = (0.12, 0.22), (0.9, 0.3)
    Mid = ((B0[0] + C0[0]) / 2, (B0[1] + C0[1]) / 2)
    rr = P.dist(B0, C0) / 2
    th = math.atan2(C0[1] - B0[1], C0[0] - B0[0]) + math.radians(180 - 2 * 34)
    right_ = ((Mid[0] + rr * math.cos(th), Mid[1] + rr * math.sin(th)), B0, C0)
    # O and K equally far from BC: A on the line where the circumcentre's and the symmedian point's heights above BC
    # agree, found on the upright x = 0.7 by halving (the figure is any triangle with that property)
    B1, C1 = (0.15, 0.15), (0.9, 0.15)

    def gap(y):
        A1 = (0.7, y)
        return _circum(A1, B1, C1)[1] - _symmedian(A1, B1, C1)[1]

    lo, hi = 0.5, 1.0
    assert gap(lo) < 0 < gap(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) < 0 else (lo, mid)
    touching = ((0.7, lo), B1, C1)
    out, first = [], None
    for name, tri_, opening, tch in (
            ("acute", acute, ("acute", "every angle of the triangle is acute: O lies within it"), None),
            ("right", right_, ("right", "the angle BAC is a right angle: O is the middle point of BC"), None),
            ("obtuse", obtuse, ("obtuse", "the angle BAC is obtuse: O lies beyond BC from A"), None),
            ("touching", touching, ("touching", "every angle of the triangle is acute, and the perpendicular OD from O on BC "
                                    "touches the circle on OK at O (O and K are equally far from BC): A' is O itself"), "D")):
        g, foot = _figure(*tri_, touching=tch)
        t = _trace(g, foot, opening)
        if first is None:
            first = g
        else:
            t.goal = g["goal"]
        out.append((name, t))
    return first, out
