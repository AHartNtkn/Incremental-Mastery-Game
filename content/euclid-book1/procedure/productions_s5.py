# Primitive steps added for the Book I solving job, tag s5 (exec'd in productions.py's namespace). Each is a
# reading of what the drawn figure shows, as fig.area_split is.


def _area_split_reentrant(v):
    """A four-sided figure with a re-entrant angle is divided by the straight line from that angle to the opposite
    corner into two triangles: the reading fig.area_split makes of a figure without re-entrant angles, where the
    figure has one. Inputs A, B, C, D, the corners in order, D the re-entrant one (D falls within the triangle
    ABC, which the figure shows). Result: the figure ABCD is the triangles ABD, BCD together."""
    assert len(v) == 4 and all(is_point(p) for p in v), "not the four corners"
    a, b, c, d = (xy(p) for p in v)
    assert triangle(a, b, c), "A, B, C are on one straight line"
    assert same_side(d, a, b, c) and same_side(d, b, c, a) and same_side(d, c, a, b), \
        "the corner D does not fall within the triangle ABC: the angle at D is not re-entrant"
    A, B, C, D = names(v)
    return eq([quad(A, B, C, D)], [tri(A, B, D), tri(B, C, D)])


reg("fig.area_split_reentrant", "recognize", arity=4, run=_held("fig.area_split_reentrant", _area_split_reentrant))
PRODUCTIONS["fig.area_split_reentrant"].update(ports=[_P4], concludes=frozenset({"=:qt"}))
