# Two perpendiculars from the ends of the sides at a vertex V of a triangle VPQ (from P on VQ at Fp, from Q on
# VP at Fq) cut off at V equal rectangles: the rectangle VQ, VFp equals the rectangle VP, VFq. Proved from Book
# I as Euclid proves I.47: squares on VP and VQ described outwards, the triangles cut off at V by joining each
# far corner to the opposite vertex are equal (I.4), and each is half of the parallelogram the perpendicular
# produced cuts off at V (I.41), which is the rectangle (Book II Def. 1). The angle at V acute, the feet lie on
# the sides or the sides produced beyond P and Q, and the parallelograms lie on the squares' side of V; the angle
# at V obtuse, the feet lie on the sides produced beyond V, and so do the parallelograms.


def s2_square_out(t, a, b, other):
    """Describe the square on ab on the side away from `other` (c.I46). Returns the step, the square's name (its
    corners in order round it), the corner next to a and the corner next to b."""
    m = t.coords
    n1, n2 = fresh_names(t, 2)
    # c.I46 puts the square on the left of the direction from its first point to its second
    x, y = (a, b) if P.cross(P.sub(m[b], m[a]), P.sub(m[other], m[a])) < 0 else (b, a)
    sq = t.tool("c.I46", [t.points[x], t.points[y]], n1 + n2,
                f"on {x}{y} describe the square {x}{y}{n1}{n2}, on the side away from {other}")
    for u, w in ((y, n1), (n1, n2), (n2, x)):
        t.step("g.join", [t.points[u], t.points[w]], f"join {u}{w}, a side of the square")
    return (sq, x + y + n1 + n2) + ((n2, n1) if x == a else (n1, n2))


def s2_rectangles_at_vertex(t, V, Pv, Qv, Fp, Fq, rP, rQ, sqP, sqQ, reason):
    """Fp on the straight line VQ with the angle V Fp P right (rP), Fq on VP with the angle V Fq Q right (rQ); sqP, sqQ the squares described outwards on VP and VQ (s2_square_out: the step, its
    name, the corner next to V, the corner next to the other end). Returns the step concluding that the rectangle
    VQ, VFp equals the rectangle VP, VFq."""
    v, p, q, fp, fq = (r.value["pt"] for r in (V, Pv, Qv, Fp, Fq))
    m = t.coords
    with t.use("lem:rectangles_cut_off_by_perpendiculars", reason):
        side = t.step("rec.ray", [V, Qv, Fp], "",
                      decision=(["same", "opposite"], f"whether the angle at {v} is acute (the perpendiculars fall on the "
                                f"rays from {v} through {p} and {q}) or obtuse (on the sides produced beyond {v})")).value
        obtuse = side == "opposite"
        t.steps[-1]["reason"] = (f"the perpendicular from {p} falls on {q}{v} produced beyond {v}: the angle at {v} is obtuse"
                                 if obtuse else f"the perpendicular from {p} falls on the ray from {v} through {q}: the angle at {v} is acute")
        def half(sq, nm, near, far, side, foot, apex, rfoot):
            """The square on V side, with corners near V (`near`) and near the side's other end (`far`):
            its part cut off at V by the perpendicular from `apex` produced is double the triangle
            near-V-apex, and is the rectangle V side, V foot."""
            sqf = pick(sq, ["sq", P.fig_name("sq", nm)])
            Nr, Fr, S, Ft, Ap = (t.points[x] for x in (near, far, side, foot, apex))
            e = t.step("def.square", [sqf], f"{nm} is a square: {v}{near} equals {v}{side}",
                       result=eq([seg(v, near)], [seg(v, side)]))
            r1 = t.step("def.square", [sqf], f"{nm} is a square: its angle {near}{v}{side} is a right angle",
                        result=eq([ang(near, v, side)], ["R"]))
            r2 = t.step("def.square", [sqf], f"{nm} is a square: its angle {v}{near}{far} is a right angle",
                        result=eq([ang(v, near, far)], ["R"]))
            a1 = t.step("ax.add", [r1, r2], f"the interior angles {side}{v}{near}, {v}{near}{far} together make two right angles",
                        side=["R", "R"])
            p1 = t.step("I.28", [a1, V, S, Nr, Fr, V, Nr], f"so {v}{side} is parallel to {near}{far}")
            if obtuse:
                x1 = t.step("I.13", [Nr, V, S, Ft], f"{near}{v} stands on the straight line {side}{foot}: the angles "
                            f"{near}{v}{side}, {near}{v}{foot} together equal two right angles")
                x1 = t.step("ax.subst", [x1, r1], f"the angle {near}{v}{side} is a right angle", out=ang(near, v, side))
                x2 = t.step("ax.cancel", [x1], f"take one right angle from both: the angle {near}{v}{foot} is a right angle")
            else:
                x1 = t.step("fig.same_angle", [S, V, Nr, Ft], f"{foot} is on {v}{side}, so the angle {near}{v}{foot} is the angle {near}{v}{side}")
                x2 = t.step("ax.trans", [x1, r1], f"so the angle {near}{v}{foot} is a right angle")
            x3 = t.step("ax.trans", [x2, rfoot], f"both are right angles: the alternate angles {near}{v}{foot}, {v}{foot}{apex} are equal")
            p2 = t.step("I.27", [x3, Nr, V, Ft, Ap, V, Ft],
                        f"{v}{foot} falls on {near}{v} and {foot}{apex} making the alternate angles equal: {near}{v} is parallel to {foot}{apex}")
            at = _line_meet(m[apex], m[foot], m[near], m[far])[0]
            old = P.place_of(at, m)
            if old is not None:
                # the perpendicular produced already meets the far side of this square (drawn for its other corner)
                K, kn = t.points[old], old
            else:
                kn = fresh_names(t, 1)[0]
                K = line_meet(t, Ap, Ft, Nr, Fr, kn)
            pg = t.step("def.parallelogram_from", [V, Ft, K, Nr, p1, p2],
                        f"{v}{foot}{kn}{near} has its opposite sides parallel: it is a parallelogram")
            d = t.step("I.41", [p2, pg, Nr, V, Ft, K, Ap],
                       f"the parallelogram {near}{v}{foot}{kn} and the triangle {near}{v}{apex} stand on the base {near}{v} "
                       f"between the parallels {near}{v}, {foot}{apex}: the parallelogram is double the triangle")
            rc = t.step("def.II.1", [pg, x2, e],
                        f"the parallelogram {v}{foot}{kn}{near} has a right angle at {v}, and {v}{near} equals {v}{side}: "
                        f"it is the rectangle contained by {v}{side}, {v}{foot}")
            return e, r1, d, rc

        sq1, nm1, E, D = sqP       # E next to V
        sq2, nm2, G, F = sqQ       # G next to V
        t.step("g.join", [Qv, t.points[E]], f"join {q}{E}")
        t.step("g.join", [Pv, t.points[G]], f"join {p}{G}")
        eE, rE, d1, rc1 = half(sq1, nm1, E, D, p, fq, q, rQ)
        eG, rG, d2, rc2 = half(sq2, nm2, G, F, q, fp, p, rP)
        if obtuse:
            w1 = t.step("fig.ang_sum", [t.points[E], V, Qv, t.points[G]], f"{v}{G} falls within the angle {E}{v}{q}: it is the angles {E}{v}{G}, {G}{v}{q} together")
            w2 = t.step("fig.ang_sum", [Pv, V, t.points[G], t.points[E]], f"{v}{E} falls within the angle {p}{v}{G}: it is the angles {p}{v}{E}, {E}{v}{G} together")
            w3 = t.step("ax.subst", [w1, rG], f"the angle {G}{v}{q} is a right angle", out=ang(G, v, q))
            w4 = t.step("ax.subst", [w2, rE], f"the angle {p}{v}{E} is a right angle", out=ang(p, v, E))
            w5 = t.step("ax.trans", [w3, w4], f"each is a right angle and the angle {E}{v}{G}: the angles {E}{v}{q}, {p}{v}{G} are equal")
        else:
            w1 = t.step("fig.ang_sum", [t.points[E], V, Qv, Pv], f"{v}{p} falls within the angle {E}{v}{q}: it is the angles {E}{v}{p}, {p}{v}{q} together")
            w2 = t.step("fig.ang_sum", [Pv, V, t.points[G], Qv], f"{v}{q} falls within the angle {p}{v}{G}: it is the angles {p}{v}{q}, {q}{v}{G} together")
            w3 = t.step("ax.subst", [w1, rE], f"the angle {E}{v}{p} is a right angle", out=ang(E, v, p))
            w4 = t.step("ax.subst", [w2, rG], f"the angle {q}{v}{G} is a right angle", out=ang(q, v, G))
            w5 = t.step("ax.trans", [w3, w4], f"each is a right angle and the angle {p}{v}{q}: the angles {E}{v}{q}, {p}{v}{G} are equal")
        k = t.step("I.4", [eE, eG, w5],
                   f"{E}{v}, {v}{q} equal {p}{v}, {v}{G} and contain equal angles: the triangles {E}{v}{q}, {p}{v}{G} are equal")
        tq = pick(k, eq([tri(E, v, q)], [tri(p, v, G)]))
        dd = t.step("ax.doubles", [tq], f"doubles of equals are equal: twice the triangle {E}{v}{q} equals twice the triangle {p}{v}{G}")
        s1 = t.step("ax.trans", [d1, dd], f"so the parallelogram at {v} in the square on {v}{p} equals twice the triangle {p}{v}{G}")
        s2 = t.step("ax.trans", [s1, d2], f"which is the parallelogram at {v} in the square on {v}{q}: the two parallelograms are equal")
        s3 = t.step("ax.subst", [s2, rc1], f"the first is the rectangle {v}{p}, {v}{fq}", out=rc1.value[1][0] if rc1.value[1][0].startswith("q:") else rc1.value[2][0])
        return t.step("ax.subst", [s3, rc2], f"and the second the rectangle {v}{q}, {v}{fp}: the rectangles are equal",
                      out=rc2.value[1][0] if rc2.value[1][0].startswith("q:") else rc2.value[2][0])
