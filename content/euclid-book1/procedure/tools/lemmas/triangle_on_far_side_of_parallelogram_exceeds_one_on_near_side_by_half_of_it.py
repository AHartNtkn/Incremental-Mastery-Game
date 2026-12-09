"""Lemma: with the vertex Q beyond the side AB of the parallelogram ABYX (on the other side of the straight line AB
from XY), the triangle QXY on the far side equals the triangle QAB on the near side and the triangle ABX, half the
parallelogram, together. Proved from Book I: through Q the parallel to AB meets XA, YB produced at M, N; the
parallelogram on XY up to MN is double of QXY, the one on AB up to MN double of QAB (I.41), and it is made of that
one and ABYX, which the diameter BX halves (I.34)."""


def triangle_on_far_side_of_parallelogram_exceeds_one_on_near_side_by_half_of_it(t, pg, A, B, Y, X, Q, reason):
    """pg: ABYX is a parallelogram (corners in order); Q lies on the other side of the straight line AB from XY.
    Returns the step concluding the triangle QXY equal to the triangles QAB, ABX together."""
    a, b, y, x, q = (r.value["pt"] for r in (A, B, Y, X, Q))
    with t.use("lem:triangle_on_far_side_of_parallelogram_exceeds_one_on_near_side_by_half_of_it", reason,
               inputs=[pg, A, B, Y, X, Q]):
        f = parallelogram_doubles_from_point(t, pg, A, B, Y, X, Q, beyond=True)
        M, N, m_, n_ = f["M"], f["N"], f["m"], f["n"]
        w = t.step("fig.area_split", [M, N, Y, X, A, B], f"{a}{b} cuts the parallelogram {m_}{n_}{y}{x} into {m_}{n_}{b}{a} and {a}{b}{y}{x}")
        s2 = parallelogram_double_of_triangle_on_diameter(t, pg, A, B, Y, X)
        w = t.step("ax.subst", [w, f["d1"]], f"{a}{b}{n_}{m_} is double of {q}{a}{b}", out=P.quad(a, b, n_, m_))
        w = t.step("ax.subst", [w, s2], f"and {a}{b}{y}{x} double of {a}{b}{x}: the parallelogram {m_}{n_}{y}{x} is double of the triangles {q}{a}{b}, {a}{b}{x} together", out=P.quad(a, b, y, x))
        w = t.step("ax.trans", [f["d2"], w], f"and it is double of the triangle {q}{x}{y}")
        return t.step("ax.halves", [w], f"halves of equals are equal: the triangle {q}{x}{y} equals the triangles {q}{a}{b}, {a}{b}{x} together")
