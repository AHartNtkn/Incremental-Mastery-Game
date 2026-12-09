"""Lemma: the straight line drawn through the middle point of one side of a triangle parallel to a second side
bisects the third side. Proved from Book I (I.31, I.29, I.34, I.26)."""


def s4_mid_parallel(t, A, B, D, K, F, hK, pKF, reason):
    """The triangle ABD; K on AB with AK equal to KB (hK); KF parallel to BD (pKF) with F marked on AD. Writes
    the proof beneath one step named "lem:mid_parallel_bisects" and returns the ref of AF equal to FD."""
    a, b, d, k, f = (x.value["pt"] for x in (A, B, D, K, F))
    with t.use("lem:mid_parallel_bisects", reason):
        m = t.coords
        x = trace_fresh(t, 1)[0]
        hit = _line_meet(m[f], P.add_at(m[f], P.sub(m[b], m[a]), 1.0), m[b], m[d])[0]
        X = free_point(t, "c.I31.line", [F, A, B], x, f"through {f} draw {f}{x} parallel to {a}{b}", avoid=[hit],
                       avoid_lines=[(m[b], m[d])])
        gname = trace_fresh(t, 1)[0]
        G = line_meet(t, F, X, B, D, gname)
        g = gname
        pFG = t.step("fig.par_on_line", [pick(X, P.par(f + x, a + b)), F, X, G], f"{g} is on the parallel through {f}, so {f}{g} is parallel to {a}{b}")
        pg = t.step("def.parallelogram_from", [K, B, G, F, pFG, pKF],
                    f"{k}{b} is parallel to {f}{g} and {k}{f} to {b}{g}: {k}{b}{g}{f} is a parallelogram")
        o = t.step("I.34", [pg], f"the opposite sides of the parallelogram {k}{b}{g}{f} are equal: {f}{g} equals {k}{b}")
        e1 = t.step("ax.trans", [hK, pick(o, eq([seg(b, k)], [seg(f, g)]))], f"{a}{k} and {f}{g} both equal {k}{b}, so {a}{k} equals {f}{g}")
        a1 = t.step("I.29.ext", [pFG, F, G, A, K, F, A, D],
                    f"{f}{g} is parallel to {a}{b} and {a}{d} falls on them: the exterior angle {d}{f}{g} equals the interior "
                    f"opposite angle {f}{a}{k}")
        a2 = t.step("I.29.ext", [pKF, K, F, B, D, K, B, A],
                    f"{k}{f} is parallel to {b}{d} and {a}{b} falls on them: the exterior angle {a}{k}{f} equals the interior "
                    f"opposite angle {k}{b}{d}")
        a3 = t.step("I.29.ext", [pFG, G, F, B, K, G, B, D],
                    f"{f}{g} is parallel to {a}{b} and {b}{d} falls on them: the exterior angle {d}{g}{f} equals the interior "
                    f"opposite angle {g}{b}{k}")
        a4 = t.step("fig.same_angle", [D, B, K, G], f"{g} is on {b}{d}, so the angle {k}{b}{d} is the angle {k}{b}{g}")
        w = t.step("ax.trans", [a2, a4], f"so the angle {a}{k}{f} equals the angle {k}{b}{g}")
        w = t.step("ax.trans", [w, a3], f"which equals the angle {d}{g}{f}")
        k_ = t.step("I.26", [a1, w, e1, A, K, F, F, G, D],
                    f"the triangles {a}{k}{f}, {f}{g}{d} have the angles at {a}, {k} equal to those at {f}, {g} and the sides "
                    f"{a}{k}, {f}{g} between them equal: they are equal in every respect, so {a}{f} equals {f}{d}")
        return pick(k_, eq([seg(a, f)], [seg(d, f)]))
