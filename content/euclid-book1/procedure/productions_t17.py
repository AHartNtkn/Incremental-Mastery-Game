# Primitive productions of the t17 solutions (exec'd in productions.py's namespace): readings of the figure where
# the straight line they read along is one a proposition proved, cited as an input (a step reads a proved line only
# by citing it, note 61 F2). Each is a first principle, never a result that needs proof.


def _seg_sum_on_line(v):
    """The reading fig.seg_sum makes (B between A and C: AC is AB, BC together), where the straight line through A,
    B and C is one a proposition proved (I.14, or a supposition denied), cited as the last input, as
    fig.same_angle_on_line and I.13 take one. Inputs A, B, C, then the fact that A, B, C are in one straight
    line."""
    a, b, c, f = v
    f = one_fact(f)
    assert f is not None and f[0] == "line", "not a straight line"
    A, B, C = names(v[:3])
    assert {A, B, C} <= set(f[1]), "not the straight line through A, B and C"
    assert between(xy(a), xy(b), xy(c))
    return eq([seg(A, C)], [seg(A, B), seg(B, C)])


reg("fig.seg_sum_on_line", "recognize", arity=4, run=_held("fig.seg_sum_on_line", _seg_sum_on_line))
PRODUCTIONS["fig.seg_sum_on_line"].update(ports=[_P3 + ["fact:line"]], concludes=frozenset({"=:s"}))
