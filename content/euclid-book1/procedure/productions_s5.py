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


def _area_split_tri_on_line(v):
    """The reading fig.area_split_tri makes (D on the side BC of the triangle ABC: the triangle is the triangles
    ABD, ADC), where the straight line through B, D and C is one a proposition proved (I.14), cited as the last
    input, as fig.same_angle_on_line and fig.par_on_line take one (a step reads a proved line only by citing it,
    note 61 F2). Inputs A, B, C, D, then the fact that B, D, C are in one straight line."""
    a, b, c, d, f = v
    f = one_fact(f)
    assert f is not None and f[0] == "line", "not a straight line"
    A, B, C, D = names(v[:4])
    assert {B, C, D} <= set(f[1]), "not the straight line through B, D and C"
    assert between(xy(b), xy(d), xy(c)) and triangle(xy(a), xy(b), xy(c))
    return eq([tri(A, B, C)], [tri(A, B, D), tri(A, D, C)])


reg("fig.area_split_tri_on_line", "recognize", arity=5, run=_held("fig.area_split_tri_on_line", _area_split_tri_on_line))
PRODUCTIONS["fig.area_split_tri_on_line"].update(ports=[_P4 + ["fact:line"]], concludes=frozenset({"=:t"}))
