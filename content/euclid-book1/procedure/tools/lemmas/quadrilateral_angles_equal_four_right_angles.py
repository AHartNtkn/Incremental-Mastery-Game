"""Lemma: the four angles of a four-sided figure with no re-entrant angle together equal four right angles. Book I
states this for no figure but the triangle (the corollaries printed after I.32 are not Euclid's): the diameter AC
cuts the figure into the triangles ABC, ACD, whose angles (I.32) make up its four (solve.quad_angle_sum)."""


def quadrilateral_angles_equal_four_right_angles(t, A, B, C, D, reason):
    """Returns the ref of the four angles DAB, ABC, BCD, CDA of ABCD together equal to four right angles."""
    with t.use("lem:quadrilateral_angles_equal_four_right_angles", reason, inputs=[A, B, C, D]):
        return quad_angle_sum(t, A, B, C, D)
