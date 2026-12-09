"""Lemma: in a triangle VQW right-angled at Q, with F the foot of the perpendicular from Q on VW, the square on VQ
equals the rectangle VW, VF. Proved from Book I as Euclid proves I.47, one half of it: squares on VQ and VW
described outwards, the triangles EVW and QVG are equal (I.4; E the corner of the square on VQ next to V, G that of
the square on VW). The perpendicular QF produced cuts off at V a parallelogram of the square on VW, double the
triangle QVG (I.41), and it is the rectangle VW, VF (Book II Def. 1). The square on VQ is double the triangle EVQ,
its diameter EQ bisecting it (I.34), and EVQ equals EVW, on the same base EV between the parallels EV, QW (I.37)."""


def square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment(t, V, Q, W, F, rQ, rF, sqQ, sqW, reason):
    """The angle VQW right (rQ); F on VW with the angle VFQ right (rF); sqQ, sqW the squares described outwards on
    VQ and VW (_helpers.square_out: the step, its name, the corner next to V, the corner next to the other end).
    Returns the step concluding that the square on VQ equals the rectangle VW, VF."""
    v, q, w, f = (r.value["pt"] for r in (V, Q, W, F))
    with t.use("lem:square_on_side_equals_rectangle_on_hypotenuse_and_adjacent_segment", reason,
               inputs=[V, Q, W, F, rQ, rF, sqQ[0], sqW[0]]):
        s1, nm1, e, d = sqQ        # the square on VQ: e next to V, d next to Q
        s2, nm2, g, h = sqW        # the square on VW: g next to V, h next to W
        E, D, G, H = (t.points[x] for x in (e, d, g, h))
        if not t.drawn(w, e):
            t.step("g.join", [W, E], f"join {w}{e}")
        if not t.drawn(q, g):
            t.step("g.join", [Q, G], f"join {q}{g}")
        # the square on VW: the part QF produced cuts off at V is double the triangle QVG, and is the rectangle VW, VF
        sqf2 = pick(s2, ["sq", P.fig_name("sq", nm2)])
        eG = t.step("def.square", [sqf2], f"{nm2} is a square: {v}{g} equals {v}{w}", result=eq([seg(v, g)], [seg(v, w)]))
        rG = t.step("def.square", [sqf2], f"{nm2} is a square: its angle {g}{v}{w} is a right angle",
                    result=eq([ang(g, v, w)], ["R"]))
        r2 = t.step("def.square", [sqf2], f"{nm2} is a square: its angle {v}{g}{h} is a right angle",
                    result=eq([ang(v, g, h)], ["R"]))
        a1 = t.step("ax.add", [rG, r2], f"the interior angles {w}{v}{g}, {v}{g}{h} together make two right angles",
                    side=["R", "R"])
        p1 = t.step("I.28", [a1, V, W, G, H, V, G], f"so {v}{w} is parallel to {g}{h}")
        x1 = t.step("fig.same_angle", [W, V, G, F], f"{f} is on {v}{w}, so the angle {g}{v}{f} is the angle {g}{v}{w}")
        x2 = t.step("ax.trans", [x1, rG], f"so the angle {g}{v}{f} is a right angle")
        x3 = t.step("ax.trans", [x2, rF], f"both are right angles: the alternate angles {g}{v}{f}, {v}{f}{q} are equal")
        p2 = t.step("I.27", [x3, G, V, F, Q, V, F],
                    f"{v}{f} falls on {g}{v} and {f}{q} making the alternate angles equal: {g}{v} is parallel to {f}{q}")
        kn = fresh_names(t, 1)[0]
        K = line_meet(t, Q, F, G, H, kn)
        pg = t.step("def.parallelogram_from", [V, F, K, G, p1, p2],
                    f"{v}{f}{kn}{g} has its opposite sides parallel: it is a parallelogram")
        dG = t.step("I.41", [p2, pg, G, V, F, K, Q],
                    f"the parallelogram {g}{v}{f}{kn} and the triangle {g}{v}{q} stand on the base {g}{v} between the "
                    f"parallels {g}{v}, {f}{q}: the parallelogram is double the triangle")
        rc = t.step("def.II.1", [pg, x2, eG],
                    f"the parallelogram {v}{f}{kn}{g} has a right angle at {v}, and {v}{g} equals {v}{w}: it is the "
                    f"rectangle contained by {v}{w}, {v}{f}")
        # the square on VQ: its diameter EQ bisects it, and the triangle EVQ equals EVW between the parallels EV, QW
        sqf1 = pick(s1, ["sq", P.fig_name("sq", nm1)])
        eE = t.step("def.square", [sqf1], f"{nm1} is a square: {v}{e} equals {v}{q}", result=eq([seg(v, e)], [seg(v, q)]))
        R_ = {x: t.points[x] for x in nm1}
        pgS, right = square_is_pg(t, sqf1, nm1, R_)
        rE = right[ang(e, v, q)]    # V is a corner next to the square's first: its angle there is among those read
        y = t.step("ax.trans", [rE, rQ], f"both are right angles: the alternate angles {e}{v}{q}, {v}{q}{w} are equal")
        p3 = t.step("I.27", [y, E, V, Q, W, V, Q],
                    f"{v}{q} falls on {e}{v} and {q}{w} making the alternate angles equal: {e}{v} is parallel to {q}{w}")
        i34 = t.step("I.34", [pgS], f"{nm1} is a parallelogram: its diameter {e}{q} bisects it")
        a, b, c, dd_ = nm1
        # the diameter from e to q joins opposite corners: name the two triangles it cuts off as I.34 states them
        if frozenset((e, q)) == frozenset((a, c)):
            half_eq = eq([tri(a, b, c)], [tri(a, c, dd_)])
            t1, t2 = (a, b, c), (c, dd_, a)
        else:
            half_eq = eq([tri(a, b, dd_)], [tri(b, c, dd_)])
            t1, t2 = (dd_, a, b), (b, c, dd_)
        hq = pick(i34, half_eq)
        if not t.drawn(e, q):
            t.step("g.join", [E, Q], f"join the diameter {e}{q}")
        sp = t.step("fig.area_split", [R_[x] for x in nm1] + [E, Q],
                    f"the diameter {e}{q} cuts {nm1} into the triangles {''.join(t1)}, {''.join(t2)}")
        other = t2 if v in t1 else t1
        sq_ = t.step("ax.subst", [sp, hq], f"put the triangle {e}{v}{q} for its equal {''.join(other)}: "
                     f"{nm1} is double the triangle {e}{v}{q}", out=tri(*other))
        k37 = t.step("I.37", [p3, E, V, Q, W] + parallel_extras(t, p3, (e, v, q, w)),
                     f"the triangles {e}{v}{q}, {e}{v}{w} stand on the base {e}{v} between the parallels {e}{v}, {q}{w}: "
                     f"they are equal")
        sq_ = t.step("ax.subst", [sq_, k37], f"put the triangle {e}{v}{w} for its equal {e}{v}{q}", out=tri(e, v, q))
        sq_ = t.step("ax.subst", [sq_, k37], f"and again: {nm1} is double the triangle {e}{v}{w}", out=tri(e, v, q))
        # the triangles EVW and QVG: two sides and the angle between them
        w1 = t.step("fig.ang_sum", [E, V, W, Q], f"{v}{q} falls within the angle {e}{v}{w}: it is the angles {e}{v}{q}, {q}{v}{w} together")
        w2 = t.step("fig.ang_sum", [Q, V, G, W], f"{v}{w} falls within the angle {q}{v}{g}: it is the angles {q}{v}{w}, {w}{v}{g} together")
        w3 = t.step("ax.subst", [w1, rE], f"the angle {e}{v}{q} is a right angle", out=ang(e, v, q))
        w4 = t.step("ax.subst", [w2, rG], f"the angle {w}{v}{g} is a right angle", out=ang(g, v, w))
        w5 = t.step("ax.trans", [w3, w4], f"each is a right angle and the angle {q}{v}{w}: the angles {e}{v}{w}, {q}{v}{g} are equal")
        k = t.step("I.4", [eE, eG, w5],
                   f"{e}{v}, {v}{w} equal {q}{v}, {v}{g} and contain equal angles: the triangles {e}{v}{w}, {q}{v}{g} are equal")
        tq = pick(k, eq([tri(e, v, w)], [tri(q, v, g)]))
        dd = t.step("ax.doubles", [tq], f"doubles of equals are equal: twice the triangle {e}{v}{w} equals twice the triangle {q}{v}{g}")
        s = t.step("ax.trans", [sq_, dd], f"so the square {nm1} equals twice the triangle {q}{v}{g}")
        s = t.step("ax.trans", [s, dG], f"which is the parallelogram {v}{f}{kn}{g}")
        s = t.step("ax.subst", [s, rc], f"which is the rectangle {v}{w}, {v}{f}", out=P.quad(v, f, kn, g))
        on = t.step("def.square_on", [s1, t.points[nm1[0]], t.points[nm1[1]]],
                    f"the square described on {nm1[0]}{nm1[1]} is the square on {v}{q}")
        return t.step("ax.subst", [s, on], f"and {nm1} is the square on {v}{q}: the square on {v}{q} equals the rectangle "
                      f"{v}{w}, {v}{f}", out=P.quad(*nm1))
