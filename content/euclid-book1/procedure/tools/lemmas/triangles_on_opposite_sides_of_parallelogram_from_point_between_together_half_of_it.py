"""Lemma: the triangles on two opposite sides AB, XY of the parallelogram ABYX with their common vertex Q between
the straight lines AB, XY together equal the triangle ABX, half the parallelogram. Proved from Book I: through Q the
parallel to AB cuts the parallelogram into two parallelograms on AB and XY, each double of the triangle on its base
with the vertex Q (I.41); the diameter BX halves ABYX (I.34)."""


def triangles_on_opposite_sides_of_parallelogram_from_point_between_together_half_of_it(t, pg, A, B, Y, X, Q, reason):
    """pg: ABYX is a parallelogram (corners in order); Q lies between the straight lines AB and XY. Returns the step
    concluding the triangles QAB, QXY together equal to the triangle ABX."""
    a, b, y, x, q = (r.value["pt"] for r in (A, B, Y, X, Q))
    with t.use("lem:triangles_on_opposite_sides_of_parallelogram_from_point_between_together_half_of_it", reason,
               inputs=[pg, A, B, Y, X, Q]):
        f = parallelogram_doubles_from_point(t, pg, A, B, Y, X, Q, beyond=False)
        M, N, m_, n_ = f["M"], f["N"], f["m"], f["n"]
        s = t.step("ax.add", [f["d1"], f["d2"]], f"add the equals: the parallelograms {a}{b}{n_}{m_}, {m_}{n_}{y}{x} together are double of the triangles {q}{a}{b}, {q}{x}{y} together",
                   result=eq([P.quad(a, b, n_, m_), P.quad(m_, n_, y, x)], [tri(q, a, b)] * 2 + [tri(q, x, y)] * 2))
        w = t.step("fig.area_split", [A, B, Y, X, M, N], f"{m_}{n_} cuts the parallelogram {a}{b}{y}{x} into {a}{b}{n_}{m_} and {m_}{n_}{y}{x}")
        w = t.step("ax.trans", [w, s], f"so the parallelogram {a}{b}{y}{x} is double of the triangles {q}{a}{b}, {q}{x}{y} together")
        s2 = parallelogram_double_of_triangle_on_diameter(t, pg, A, B, Y, X)
        w = t.step("ax.trans", [w, s2], f"so the triangles {q}{a}{b}, {q}{x}{y} together, taken twice, equal the triangle {a}{b}{x} taken twice")
        return t.step("ax.halves", [w], f"halves of equals are equal: the triangles {q}{a}{b}, {q}{x}{y} together equal the triangle {a}{b}{x}")
