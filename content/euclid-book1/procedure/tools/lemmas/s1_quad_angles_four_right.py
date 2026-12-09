def quad_angles_four_right(t, A, B, C, D, reason):
    """The four angles of the four-sided figure ABCD, with no re-entrant angle, together equal four right
    angles. Book I proves it: the diameter AC cuts the figure into the triangles ABC, ACD, whose angles
    (I.32) make up its four. Returns the ref of the four angles DAB, ABC, BCD, CDA equal to four right angles."""
    with t.use("lem:quad_angles_four_right", reason):
        return quad_angle_sum(t, A, B, C, D)
