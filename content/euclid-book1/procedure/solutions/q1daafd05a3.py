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


def _figure(A0, B0, C0):
    """The figure on the triangle A0 B0 C0. Where O is the middle of a side (the angle opposite it right), the
    perpendicular from O on that side is drawn at O itself, which then is that side's foot."""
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
        if Fx == "O":
            g[f"r{Fn}"] = eq([ang(p, "O", X)], ["R"])
            g.update(segs("O" + p))
        else:
            g[f"r{Fn}"] = eq([ang("O", Fx, X)], ["R"])
            ends = sorted(["O", Fx, p], key=lambda q: P.dot(P.sub(g[q]["at"], O0), P.sub(g[Fx]["at"], O0)))
            # the perpendicular is drawn from O to the side, and on through it to p where p lies beyond
            pts3 = sorted(["O", Fx, p], key=lambda q: P.dot(P.sub(g[q]["at"], g[Fx]["at"]), P.sub(O0, g[Fx]["at"])))
            g[f"p{Fn}"] = P.line_fact(pts3[0], pts3[1], pts3[2])
            g.update(segs(pts3[0] + pts3[2]))
    g["goal"] = [P.par("aK", "BC"), P.par("bK", "CA"), P.par("cK", "AB")]
    return g, foot


def _trace(g, foot, opening):
    t = Trace(g)
    R = {n: t.g(n) for n in g if P.is_point(g[n])}
    k = t.g("k")
    t.plan(["acute", "right", "obtuse"], opening[0], "the angle of the triangle opposite each side, where O lies", opening[1])
    for X, Y, Z, Fn, p in SIDES:
        Fx = foot[Fn]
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
        if Fx == "O":
            # the perpendicular is drawn at O itself
            at_p, at_F = right, None
            gv = t.g(f"r{Fn}")
            if W == X:
                at_F = gv
            else:
                s = t.step("I.13", [Pp, O, R[X], R[Y]], f"{p}O stands on {X}{Y}: the angles {p}O{X}, {p}O{Y} together are two right angles")
                s = t.step("ax.subst", [s, gv], f"the angle {p}O{X} is a right angle", out=ang(p, "O", X))
                at_F = t.step("ax.cancel", [s], f"so the angle {p}O{Y} is a right angle")
            s = t.step("ax.add", [right, at_F], f"the angles K{p}O, {p}O{W} are both right angles: together two right angles",
                       result=eq([ang("K", p, "O"), ang(p, "O", W)], ["R", "R"]))
            t.step("I.28.int", [s, Pp, K, R[[n for n in (X, Y) if n != W][0]], R[W], Pp, O],
                   f"O{p} falls on {p}K and {X}{Y} making the interior angles K{p}O, {p}O{W} on one side together two right "
                   f"angles: {p}K is parallel to {X}{Y}")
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
        gv = t.g(f"r{Fn}")
        r2 = t.step("rec.ray", [Fp, O, Pp], f"{p} lies on the ray from {Fx} through O" if P.on_ray(t.coords[p], t.coords[Fx], t.coords["O"])
                    else f"{p} lies on O{Fx} produced beyond {Fx}")
        V = [n for n in (X, Y) if n != W][0]
        if r2.value == "same":
            q = t.step("fig.same_angle", [O, Fp, R[X], Pp], f"{p} is on {Fx}O: the angle {p}{Fx}{X} is the angle O{Fx}{X}")
            at_F = t.step("ax.trans", [q, gv], f"so the angle {p}{Fx}{X} is a right angle")
            if W == Y:
                s = t.step("I.13", [Pp, Fp, R[X], R[Y]], f"{p}{Fx} stands on {X}{Y}: the angles {p}{Fx}{X}, {p}{Fx}{Y} together are two right angles")
                s = t.step("ax.subst", [s, at_F], f"the angle {p}{Fx}{X} is a right angle", out=ang(p, Fx, X))
                at_F = t.step("ax.cancel", [s], f"so the angle {p}{Fx}{Y} is a right angle")
        else:
            # the side lies between O and p: the angle at the foot towards p is vertically opposite one towards O
            oV = gv
            if V == Y:
                s = t.step("I.13", [O, Fp, R[X], R[Y]], f"O{Fx} stands on {X}{Y}: the angles O{Fx}{X}, O{Fx}{Y} together are two right angles")
                s = t.step("ax.subst", [s, gv], f"the angle O{Fx}{X} is a right angle", out=ang("O", Fx, X))
                oV = t.step("ax.cancel", [s], f"so the angle O{Fx}{Y} is a right angle")
            vt = t.step("I.15", [O, Pp, R[V], R[W], Fp], f"O{p} and {X}{Y} cut at {Fx}: the vertical angles O{Fx}{V}, {p}{Fx}{W} are equal")
            at_F = t.step("ax.trans", [vt, oV], f"so the angle {p}{Fx}{W} is a right angle")
        s = t.step("ax.add", [at_p, at_F], f"the angles K{p}{Fx}, {p}{Fx}{W} are both right angles: together two right angles",
                   result=eq([ang("K", p, Fx), ang(p, Fx, W)], ["R", "R"]))
        t.step("I.28.int", [s, Pp, K, R[V], R[W], Pp, Fp],
               f"{p}{Fx} falls on {p}K and {X}{Y} making the interior angles K{p}{Fx}, {p}{Fx}{W} on one side together two "
               f"right angles: {p}K is parallel to {X}{Y}")
    return t


def solve():
    acute = ((0.752, 0.850), (0.197, 0.138), (0.908, 0.171))
    right_ = None
    obtuse = ((0.5, 0.62), (0.12, 0.3), (0.88, 0.34))
    # the right angle at A: A on the circle on BC as diameter
    B0, C0 = (0.12, 0.22), (0.9, 0.3)
    Mid = ((B0[0] + C0[0]) / 2, (B0[1] + C0[1]) / 2)
    rr = P.dist(B0, C0) / 2
    th = math.atan2(C0[1] - B0[1], C0[0] - B0[0]) + math.radians(180 - 2 * 34)
    right_ = ((Mid[0] + rr * math.cos(th), Mid[1] + rr * math.sin(th)), B0, C0)
    out, first = [], None
    for name, tri_, opening in (("acute", acute, ("acute", "every angle of the triangle is acute: O lies within it")),
                                ("right", right_, ("right", "the angle BAC is a right angle: O is the middle point of BC")),
                                ("obtuse", obtuse, ("obtuse", "the angle BAC is obtuse: O lies beyond BC from A"))):
        g, foot = _figure(*tri_)
        t = _trace(g, foot, opening)
        if first is None:
            first = g
        else:
            t.goal = g["goal"]
        out.append((name, t))
    return first, out
