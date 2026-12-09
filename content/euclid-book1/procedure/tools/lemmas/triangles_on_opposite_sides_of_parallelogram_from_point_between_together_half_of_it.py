"""Lemma: the triangles on two opposite sides AB, XY of the parallelogram ABYX with their common vertex Q between
the straight lines AB, XY together equal the triangle ABX, half the parallelogram. Proved from Book I: through Q the
parallel to AB cuts the parallelogram into two parallelograms on AB and XY, each double of the triangle on its base
with the vertex Q (I.41); the diameter BX halves ABYX (I.34)."""


def triangles_on_opposite_sides_of_parallelogram_from_point_between_together_half_of_it(t, pg, A, B, Y, X, Q, reason):
    """pg: ABYX is a parallelogram (corners in order); Q lies between the straight lines AB and XY. Returns the step
    concluding the triangles QAB, QXY together equal to the triangle ABX."""
    a, b, y, x, q = (r.value["pt"] for r in (A, B, Y, X, Q))
    out = {}
    with t.use("lem:triangles_on_opposite_sides_of_parallelogram_from_point_between_together_half_of_it", reason,
               inputs=[pg, A, B, Y, X, Q]):
        mn = trace_fresh(t, 2, prefer="MN")
        pAB = t.step("def.parallelogram", [pg], f"the opposite sides {a}{b} and {x}{y} of the parallelogram are parallel", result=P.par(a + b, x + y))
        pAX = t.step("def.parallelogram", [pg], f"the opposite sides {a}{x} and {b}{y} of the parallelogram are parallel", result=P.par(a + x, b + y))
        M, fQM, line = parallel_meet(t, Q, A, B, A, X, mn[0], None, line_reason=f"through {q} draw a straight line parallel to {a}{b}",
                                     then=[(B, Y)])
        N = line_meet(t, Q, line["K"], B, Y, mn[1])
        m_, n_ = mn
        pMN = t.step("fig.par_on_line", [fQM, M, Q, N], f"{n_} is on {m_}{q} produced, so {m_}{n_} is parallel to {a}{b}")
        pAM = t.step("fig.par_on_line", [pAX, A, X, M], f"{m_} is on {a}{x}, so {a}{m_} is parallel to {b}{y}")
        pBN = t.step("fig.par_on_line", [pAM, B, Y, N], f"{n_} is on {b}{y}, so {b}{n_} is parallel to {a}{m_}")
        pXM = t.step("fig.par_on_line", [pAX, X, A, M], f"{m_} is on {x}{a}, so {x}{m_} is parallel to {b}{y}")
        pYN = t.step("fig.par_on_line", [pXM, Y, B, N], f"{n_} is on {y}{b}, so {y}{n_} is parallel to {x}{m_}")
        pMNXY = t.step("I.30", i30(t, pMN, pAB), f"{m_}{n_} and {x}{y} are both parallel to {a}{b}, so they are parallel to one another")
        q1 = t.step("def.parallelogram_from", [A, B, N, M, pMN, pBN], f"{a}{b} is parallel to {m_}{n_} and {b}{n_} to {a}{m_}: {a}{b}{n_}{m_} is a parallelogram")
        q2 = t.step("def.parallelogram_from", [M, N, Y, X, pMNXY, pYN], f"{m_}{n_} is parallel to {x}{y} and {y}{n_} to {x}{m_}: {m_}{n_}{y}{x} is a parallelogram")
        for p_ in (a, b, x, y):
            if not t.drawn(q, p_):
                t.step("g.join", [Q, t.points[p_]], f"join {q}{p_}")
        d1 = t.step("I.41", [pMN, q1, A, B, N, M, Q],
                    f"the parallelogram {a}{b}{n_}{m_} and the triangle {q}{a}{b} are on the same base {a}{b} and between the same parallels {a}{b}, {m_}{n_}: the parallelogram is double of the triangle")
        d2 = t.step("I.41", [pMNXY, q2, X, Y, N, M, Q],
                    f"the parallelogram {x}{y}{n_}{m_} and the triangle {q}{x}{y} are on the same base {x}{y} and between the same parallels {x}{y}, {m_}{n_}: the parallelogram is double of the triangle")
        s = t.step("ax.add", [d1, d2], f"add the equals: the parallelograms {a}{b}{n_}{m_}, {m_}{n_}{y}{x} together are double of the triangles {q}{a}{b}, {q}{x}{y} together",
                   result=eq([P.quad(a, b, n_, m_), P.quad(m_, n_, y, x)], [tri(q, a, b)] * 2 + [tri(q, x, y)] * 2))
        w = t.step("fig.area_split", [A, B, Y, X, M, N], f"{m_}{n_} cuts the parallelogram {a}{b}{y}{x} into {a}{b}{n_}{m_} and {m_}{n_}{y}{x}")
        w = t.step("ax.trans", [w, s], f"so the parallelogram {a}{b}{y}{x} is double of the triangles {q}{a}{b}, {q}{x}{y} together")
        if not t.drawn(b, x):
            t.step("g.join", [B, X], f"join {b}{x}")
        h = pick(t.step("I.34", [pg], f"the diameter {b}{x} bisects the parallelogram: the triangles {a}{b}{x}, {b}{y}{x} are equal"),
                 eq([tri(a, b, x)], [tri(b, y, x)]))
        s2 = t.step("fig.area_split", [A, B, Y, X, B, X], f"{b}{x} cuts the parallelogram {a}{b}{y}{x} into the triangles {a}{b}{x}, {b}{y}{x}")
        s2 = t.step("ax.subst", [s2, h], f"put {a}{b}{x} for its equal {b}{y}{x}: the parallelogram is double of the triangle {a}{b}{x}", out=tri(b, y, x))
        w = t.step("ax.trans", [w, s2], f"so the triangles {q}{a}{b}, {q}{x}{y} together, taken twice, equal the triangle {a}{b}{x} taken twice")
        out["s"] = t.step("ax.halves", [w], f"halves of equals are equal: the triangles {q}{a}{b}, {q}{x}{y} together equal the triangle {a}{b}{x}")
    return out["s"]
