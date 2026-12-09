"""Lemma: with the vertex Q beyond the side AB of the parallelogram ABYX (on the other side of the straight line AB
from XY), the triangle QXY on the far side equals the triangle QAB on the near side and the triangle ABX, half the
parallelogram, together. Proved from Book I: through Q the parallel to AB meets XA, YB produced at M, N; the
parallelogram on XY up to MN is double of QXY, the one on AB up to MN double of QAB (I.41), and it is made of that
one and ABYX, which the diameter BX halves (I.34)."""


def triangle_on_far_side_of_parallelogram_exceeds_one_on_near_side_by_half_of_it(t, pg, A, B, Y, X, Q, reason):
    """pg: ABYX is a parallelogram (corners in order); Q lies on the other side of the straight line AB from XY.
    Returns the step concluding the triangle QXY equal to the triangles QAB, ABX together."""
    a, b, y, x, q = (r.value["pt"] for r in (A, B, Y, X, Q))
    out = {}
    with t.use("lem:triangle_on_far_side_of_parallelogram_exceeds_one_on_near_side_by_half_of_it", reason,
               inputs=[pg, A, B, Y, X, Q]):
        mn = trace_fresh(t, 2, prefer="MN")
        pAB = t.step("def.parallelogram", [pg], f"the opposite sides {a}{b} and {x}{y} of the parallelogram are parallel", result=P.par(a + b, x + y))
        pAX = t.step("def.parallelogram", [pg], f"the opposite sides {a}{x} and {b}{y} of the parallelogram are parallel", result=P.par(a + x, b + y))
        M, fQM, line = parallel_meet(t, Q, A, B, X, A, mn[0], None, line_reason=f"through {q} draw a straight line parallel to {a}{b}",
                                     then=[(Y, B)])
        N = line_meet(t, Q, line["K"], Y, B, mn[1])
        m_, n_ = mn
        pMN = t.step("fig.par_on_line", [fQM, M, Q, N], f"{n_} is on {m_}{q} produced, so {m_}{n_} is parallel to {a}{b}")
        pXM = t.step("fig.par_on_line", [pAX, X, A, M], f"{m_} is on {x}{a} produced, so {x}{m_} is parallel to {b}{y}")
        pYN = t.step("fig.par_on_line", [pXM, Y, B, N], f"{n_} is on {y}{b} produced, so {y}{n_} is parallel to {x}{m_}")
        pAM = t.step("fig.par_on_line", [pAX, A, X, M], f"{m_} is on {x}{a} produced, so {a}{m_} is parallel to {b}{y}")
        pBN = t.step("fig.par_on_line", [pAM, B, Y, N], f"{n_} is on {y}{b} produced, so {b}{n_} is parallel to {a}{m_}")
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
        w = t.step("fig.area_split", [M, N, Y, X, A, B], f"{a}{b} cuts the parallelogram {m_}{n_}{y}{x} into {m_}{n_}{b}{a} and {a}{b}{y}{x}")
        if not t.drawn(b, x):
            t.step("g.join", [B, X], f"join {b}{x}")
        h = pick(t.step("I.34", [pg], f"the diameter {b}{x} bisects the parallelogram {a}{b}{y}{x}: the triangles {a}{b}{x}, {b}{y}{x} are equal"),
                 eq([tri(a, b, x)], [tri(b, y, x)]))
        s2 = t.step("fig.area_split", [A, B, Y, X, B, X], f"{b}{x} cuts the parallelogram {a}{b}{y}{x} into the triangles {a}{b}{x}, {b}{y}{x}")
        s2 = t.step("ax.subst", [s2, h], f"put {a}{b}{x} for its equal {b}{y}{x}: the parallelogram {a}{b}{y}{x} is double of the triangle {a}{b}{x}", out=tri(b, y, x))
        w = t.step("ax.subst", [w, d1], f"{a}{b}{n_}{m_} is double of {q}{a}{b}", out=P.quad(a, b, n_, m_))
        w = t.step("ax.subst", [w, s2], f"and {a}{b}{y}{x} double of {a}{b}{x}: the parallelogram {m_}{n_}{y}{x} is double of the triangles {q}{a}{b}, {a}{b}{x} together", out=P.quad(a, b, y, x))
        w = t.step("ax.trans", [d2, w], f"and it is double of the triangle {q}{x}{y}")
        out["s"] = t.step("ax.halves", [w], f"halves of equals are equal: the triangle {q}{x}{y} equals the triangles {q}{a}{b}, {a}{b}{x} together")
    return out["s"]
