"""Lemma: a triangle right-angled at H is half the rectangle contained by the two sides about the right angle (or by
straight lines equal to them; half the square on them when they are equal), proved from Book I."""


def right_triangle_half_rectangle_on_sides_about_right_angle(t, X, H, Y, rH, eqs, reason):
    """The triangle XHY has the angle XHY right (rH). eqs: equalities of HX, of HY, or of each with another straight
    line (none, one or two). Book I proves it: through X and Y the parallels to HY and HX (I.31) meet at Z, HXZY is a
    parallelogram, right-angled at H, so it is the rectangle contained by HX, HY (Book II Def. 1), or by the lines
    equal to them; its diameter XY halves it (I.34), so it is twice the triangle HXY. Where the two lines are one,
    the parallelogram is a square (I.34, I.29; its sides and angles) and it is the square on that line. Returns the
    ref of the rectangle (or square) equal to the triangle HXY twice."""
    xn, h, yn = (v.value["pt"] for v in (X, H, Y))
    with t.use("lem:right_triangle_half_rectangle_on_sides_about_right_angle", reason, inputs=[X, H, Y, rH] + list(eqs)):
        m = t.coords
        zn, aux = fresh_names(t, 2)
        zat = (m[xn][0] + m[yn][0] - m[h][0], m[xn][1] + m[yn][1] - m[h][1])
        KX = free_point(t, "c.I31.line", [X, H, Y], aux, f"through {xn} draw a straight line parallel to {h}{yn}", avoid=[zat])
        fX = pick(KX, P.par(xn + aux, h + yn))
        Z, fY, _ = parallel_meet(t, Y, H, X, X, KX, zn, None, line_reason=f"through {yn} draw a straight line parallel to {h}{xn}")
        fXZ = t.step("fig.par_on_line", [fX, X, KX, Z], f"{zn} is on the parallel through {xn}, so {xn}{zn} is parallel to {h}{yn}")
        pg = t.step("def.parallelogram_from", [H, X, Z, Y, fXZ, fY],
                    f"{h}{xn} is parallel to {yn}{zn} and {h}{yn} to {xn}{zn}: {h}{xn}{zn}{yn} is a parallelogram")
        # the straight lines the rectangle is contained by: each side about the right angle, or the line equal to it
        sides, by = [P.seg(h, xn), P.seg(h, yn)], [None, None]
        for e in eqs:
            (p,), (q,) = e.value[1], e.value[2]
            i = next(i for i in (0, 1) if by[i] is None and sides[i] in (p, q))
            sides[i], by[i] = (q if sides[i] == p else p), e
        nm = [s.split(":")[1] for s in sides]
        if sides[0] != sides[1]:
            whole = t.step("def.II.1", [pg, rH] + list(eqs),
                           f"{h}{xn}{zn}{yn} is right-angled at {h}: it is the rectangle contained by {h}{xn}, {h}{yn}" +
                           "".join(f", and {s} equals {n}" for s, n, e in zip((h + xn, h + yn), nm, by) if e is not None) +
                           (f": by {nm[0]}, {nm[1]}" if any(by) else ""),
                           result=P.eq([P.quad(*P.one_fact(pg.value)[1])], [P.rect(*nm[0], *nm[1])]))
            what = f"the rectangle contained by {nm[0]}, {nm[1]}"
        else:
            # the two sides are equal to one straight line: the parallelogram is the square on it
            L = nm[0]
            o34 = t.step("I.34", [pg], f"the opposite sides and angles of the parallelogram {h}{xn}{zn}{yn} are equal")
            e1 = t.step("ax.trans", list(eqs), f"{h}{xn} and {h}{yn} both equal {L}")
            facts = P.facts_of(o34.value)
            e2 = pick(o34, next(f for f in facts if f == P.eq([P.seg(h, xn)], [P.seg(yn, zn)])))
            e3 = pick(o34, next(f for f in facts if f == P.eq([P.seg(h, yn)], [P.seg(xn, zn)])))
            a1 = pick(o34, next(f for f in facts if f == P.eq([P.ang(xn, h, yn)], [P.ang(xn, zn, yn)])))
            a2 = pick(o34, next(f for f in facts if f == P.eq([P.ang(h, xn, zn)], [P.ang(h, yn, zn)])))
            rZ = t.step("ax.trans", [rH, a1], f"so the angle {xn}{zn}{yn} is a right angle")
            x = t.step("I.29.int", [fXZ, X, Z, H, Y, X, H],
                       f"{h}{xn} falls on the parallels {xn}{zn}, {h}{yn}: the interior angles {zn}{xn}{h}, {xn}{h}{yn} together equal two right angles")
            x = t.step("ax.subst", [x, rH], f"the angle {xn}{h}{yn} is a right angle", out=P.ang(xn, h, yn))
            rX = t.step("ax.cancel", [x], f"take a right angle from both: the angle {h}{xn}{zn} is a right angle")
            rY = t.step("ax.trans", [rX, a2], f"so the angle {h}{yn}{zn} is a right angle")
            sqf = t.step("def.square_from", [H, X, Z, Y, e1, e2, e3, rH, rX, rZ, rY],
                         f"{h}{xn}{zn}{yn} has its four sides equal and its four angles right: it is a square")
            whole = t.step("lem.square_figure", [sqf, H, X], f"the square {h}{xn}{zn}{yn} is the square on {h}{xn}")
            whole = t.step("ax.subst", [whole, t.step("lem.sq_of_equal", [by[0]], f"{h}{xn} equals {L}, so the squares on them are equal")],
                           f"so it is the square on {L}", out=P.sq(h, xn))
            what = f"the square on {L}"
        if not t.drawn(xn, yn):
            t.step("g.join", [X, Y], f"join {xn}{yn}")
        o34 = t.step("I.34", [pg], f"the diameter {xn}{yn} bisects the parallelogram: the triangles {h}{xn}{yn} and {xn}{zn}{yn} are equal")
        hh = pick(o34, next(f for f in P.facts_of(o34.value) if P.tri(h, xn, yn) in f[1] + f[2]))
        w = t.step("fig.area_split", [H, X, Z, Y, X, Y], f"{xn}{yn} cuts {h}{xn}{zn}{yn} into the triangles {h}{xn}{yn} and {xn}{zn}{yn}")
        w = t.step("ax.subst", [w, hh], f"put the triangle {h}{xn}{yn} for its equal {xn}{zn}{yn}: {h}{xn}{zn}{yn} is twice the triangle {h}{xn}{yn}",
                   out=P.tri(xn, zn, yn))
        return t.step("ax.trans", [whole, w], f"so twice the triangle {h}{xn}{yn} is {what}")
