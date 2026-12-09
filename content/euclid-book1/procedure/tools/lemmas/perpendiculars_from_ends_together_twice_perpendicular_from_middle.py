"""Lemma: perpendiculars drawn to a straight line from the ends of a straight line on one side of it are
together double the perpendicular drawn to it from the middle point of that straight line. Proved from Book I:
the three perpendiculars are parallel (I.28); the parallel to the line through the middle point cuts off, from
the perpendiculars at the ends, two equal pieces (I.15, I.29, I.26), and what is left of each equals the
perpendicular from the middle point (I.34)."""


def perpendiculars_from_ends_together_twice_perpendicular_from_middle(t, X, Y, M, Xf, Yf, Mf, rX, rY, rM, eXM, reason):
    """X, Y on one side of the straight line through Xf, Yf; M the middle point of XY (eXM: XM equals MY);
    XXf, YYf, MMf perpendicular to it (rX: an angle X Xf Z right, Z on the ray from Xf through Yf; rY: an angle
    Y Yf Z right, Z on the ray from Yf through Xf; rM: an angle M Mf Z right, Z on the line through Xf, Yf), Mf
    between Xf and Yf, and XY not parallel to XfYf (where it is, the three perpendiculars are simply equal).
    Returns the step concluding that XXf, YYf together equal MMf, MMf together.

    The statement is the same for X and Y; the proof letters the end nearer the line X, so that the parallel
    through M meets XXf produced beyond X and cuts YYf between Y and Yf (the recognitions parallel_meet writes)."""
    m0 = t.coords
    if math.dist(m0[X.value["pt"]], m0[Xf.value["pt"]]) > math.dist(m0[Y.value["pt"]], m0[Yf.value["pt"]]):
        X, Y, Xf, Yf, rX, rY = Y, X, Yf, Xf, rY, rX
    x, y, m, xf, yf, mf = (r.value["pt"] for r in (X, Y, M, Xf, Yf, Mf))
    R = {x: X, y: Y, m: M, xf: Xf, yf: Yf, mf: Mf}
    with t.use("lem:perpendiculars_from_ends_together_twice_perpendicular_from_middle", reason,
               inputs=[X, Y, M, Xf, Yf, Mf, rX, rY, rM, eXM]):
        def right(fact, a, v, z):
            """The right angle a v z, from the right angle `fact` at v on the same ray."""
            if fact.value == eq([ang(a, v, z)], ["R"]):
                return fact
            term = next(u for side in fact.value[1:] for u in side if u.startswith("a:"))
            w = next(c for c in term[2:] if c not in (a, v))
            k = t.step("fig.same_angle", [t.points[w], R[v], R[a], R[z]],
                       f"{z} is on the straight line {v}{w}, on the same side of {v} as {w}: the angle {a}{v}{z} is the angle {a}{v}{w}")
            return t.step("ax.trans", [k, fact], f"so the angle {a}{v}{z} is a right angle")
        # the perpendicular from M makes right angles with the line on both sides of Mf
        term = next(u for side in rM.value[1:] for u in side if u.startswith("a:"))
        z0 = next(c for c in term[2:] if c not in (m, mf))
        s, o = (xf, yf) if P.on_ray(t.coords[z0], t.coords[mf], t.coords[xf]) else (yf, xf)
        rMs = right(rM, m, mf, s)
        b1 = t.step("I.13", [M, Mf, Xf, Yf], f"{m}{mf} stands on {xf}{yf}: the angles {m}{mf}{xf}, {m}{mf}{yf} together equal two right angles")
        b2 = t.step("ax.subst", [b1, rMs], f"the angle {m}{mf}{s} is a right angle", out=ang(m, mf, s))
        rMo = t.step("ax.cancel", [b2], f"take one right angle from both: the angle {m}{mf}{o} is a right angle")
        rMx, rMy = (rMs, rMo) if s == xf else (rMo, rMs)
        # the perpendiculars are parallel
        a2 = right(rX, x, xf, mf)
        rX = right(rX, x, xf, yf)
        rY = right(rY, y, yf, xf)
        a3 = t.step("ax.add", [a2, rMx], f"the interior angles {x}{xf}{mf}, {xf}{mf}{m} together make two right angles", side=["R", "R"])
        p1 = t.step("I.28", [a3, Xf, X, Mf, M, Xf, Mf], f"so {x}{xf} is parallel to {m}{mf}")
        b5 = right(rY, y, yf, mf)
        b6 = t.step("ax.add", [rMy, b5], f"the interior angles {m}{mf}{yf}, {mf}{yf}{y} together make two right angles", side=["R", "R"])
        p2 = t.step("I.28", [b6, Mf, M, Yf, Y, Mf, Yf], f"so {m}{mf} is parallel to {y}{yf}")
        c1 = t.step("ax.add", [rX, rY], f"the interior angles {x}{xf}{yf}, {xf}{yf}{y} together make two right angles", side=["R", "R"])
        p3 = t.step("I.28", [c1, Xf, X, Yf, Y, Xf, Yf], f"so {x}{xf} is parallel to {y}{yf}")
        # the parallel through M
        Pn, Qn = fresh_names(t, 2)
        Pp, fP, line = parallel_to_meet(t, M, Xf, Yf, X, Xf, f"through {m} draw a straight line parallel to {xf}{yf}",
                                        then=[(Y, Yf)], name=Pn, avoid=Qn)
        Qp, fQ, _ = parallel_to_meet(t, M, Xf, Yf, Y, Yf, None, line=line, name=Qn)
        v = t.step("I.15", [Pp, Qp, X, Y, M], f"{Pn}{Qn} and {x}{y} cut one another at {m}: the vertical angles {Pn}{m}{x}, {Qn}{m}{y} are equal")
        d1 = t.step("I.29.alt", [p3, X, Xf, Yf, Y, Pp, Qp], f"{Pn}{Qn} falls on the parallels {x}{xf}, {y}{yf}: the alternate angles {x}{Pn}{Qn}, {Pn}{Qn}{y} are equal")
        d2 = t.step("fig.same_angle", [Qp, Pp, X, M], f"{m} is on {Pn}{Qn}, so the angle {x}{Pn}{Qn} is the angle {x}{Pn}{m}")
        d3 = t.step("fig.same_angle", [Pp, Qp, Y, M], f"{m} is on {Qn}{Pn}, so the angle {y}{Qn}{Pn} is the angle {y}{Qn}{m}")
        d4 = t.step("ax.subst", [d1, d2], f"so the angle {x}{Pn}{m} equals the angle {Pn}{Qn}{y}", out=ang(x, Pn, Qn))
        d5 = t.step("ax.subst", [d4, d3], f"and so the angle {x}{Pn}{m} equals the angle {y}{Qn}{m}", out=ang(Pn, Qn, y))
        k = t.step("I.26.aas", [d5, v, eXM, X, Pp, M, Y, Qp, M],
                   f"the triangles {x}{Pn}{m}, {y}{Qn}{m} have the angles at {Pn}, {Qn} equal, the angles at {m} equal, and the sides "
                   f"{x}{m}, {m}{y} opposite equal angles equal: so {x}{Pn} equals {y}{Qn}")
        eXP = pick(k, eq([seg(x, Pn)], [seg(y, Qn)]))
        # the rest of each perpendicular equals MMf
        q1 = t.step("fig.par_on_line", [p1, Xf, X, Pp], f"{Pn} is on {x}{xf}, so {Pn}{xf} is parallel to {m}{mf}")
        g1 = t.step("def.parallelogram_from", [Pp, Xf, Mf, M, q1, fP], f"{Pn}{xf}{mf}{m} has its opposite sides parallel: it is a parallelogram")
        h1 = t.step("I.34", [g1], f"the opposite sides {Pn}{xf}, {m}{mf} of the parallelogram {Pn}{xf}{mf}{m} are equal")
        q2 = t.step("fig.par_on_line", [p2, Yf, Y, Qp], f"{Qn} is on {y}{yf}, so {Qn}{yf} is parallel to {m}{mf}")
        fQM = t.step("fig.par_on_line", [fP, M, Pp, Qp], f"{Qn} is on {m}{Pn}, so {m}{Qn} is parallel to {xf}{yf}")
        g2 = t.step("def.parallelogram_from", [M, Mf, Yf, Qp, q2, fQM], f"{m}{mf}{yf}{Qn} has its opposite sides parallel: it is a parallelogram")
        h2 = t.step("I.34", [g2], f"the opposite sides {m}{mf}, {Qn}{yf} of the parallelogram {m}{mf}{yf}{Qn} are equal")
        e1 = pick(h1, eq([seg(Pn, xf)], [seg(m, mf)]))
        e2 = pick(h2, eq([seg(m, mf)], [seg(Qn, yf)]))
        s1 = t.step("fig.seg_sum", [Pp, X, Xf], f"{x} is on {Pn}{xf}: {Pn}{xf} is {Pn}{x}, {x}{xf} together")
        s2 = t.step("ax.trans", [e1, s1], f"so {m}{mf} equals {Pn}{x}, {x}{xf} together")
        s3 = t.step("fig.seg_sum", [Y, Qp, Yf], f"{Qn} is on {y}{yf}: {y}{yf} is {y}{Qn}, {Qn}{yf} together")
        s4 = t.step("ax.subst", [s3, e2], f"{Qn}{yf} equals {m}{mf}: so {y}{yf} equals {y}{Qn}, {m}{mf} together", out=seg(Qn, yf))
        s5 = t.step("ax.subst", [s4, eXP], f"{y}{Qn} equals {x}{Pn}: so {y}{yf} equals {x}{Pn}, {m}{mf} together", out=seg(y, Qn))
        s6 = t.step("ax.add", [s2, s5], f"add: {m}{mf}, {x}{Pn}, {m}{mf} together equal {Pn}{x}, {x}{xf}, {y}{yf} together",
                    result=eq([seg(m, mf), seg(x, Pn), seg(m, mf)], [seg(Pn, x), seg(x, xf), seg(y, yf)]))
        return t.step("ax.cancel", [s6], f"take {x}{Pn} from both: {x}{xf}, {y}{yf} together equal twice {m}{mf}")
