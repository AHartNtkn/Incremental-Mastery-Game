# Primitive steps added for the proofs of I.46-I.48 and the lemmas on squares (tools/props_pD.py). Run in
# productions.py's namespace.


def _pd_square_on(v):
    """What "the square on AB" names: the square described on AB (I.46). A definition of the phrase, which
    Euclid uses from I.47 on: the figure the construction of I.46 makes on AB is the square on AB. Inputs: the
    construction's result (its two new points and the square it states), then A and B, the ends of the straight
    line it was made on, in the order it took them. Any other square on AB is shown equal to this one
    (lem.square_figure)."""
    r = v[0]
    assert isinstance(r, dict) and isinstance(r.get("points"), dict) and len(r["points"]) == 2, \
        "not the square a construction described"
    A, B = names(v[1:3])
    X, Y = list(r["points"])
    assert facts_of(r) == [["sq", fig_name("sq", A + B + X + Y)]], "not the square described on AB"
    return eq([quad(A, B, X, Y)], [sq(A, B)])


def _pd_common_square(v):
    """A thing equals itself (as ax.common for a straight line or an angle, ax.common_figure for a figure): the
    square on the straight line XY is common. Inputs X, Y."""
    assert len(v) == 2 and all(is_point(p) for p in v)
    X, Y = names(v)
    assert X != Y
    return ["=", [sq(X, Y)], [sq(X, Y)]]


reg("def.square_on", "infer", arity=3, run=_pd_square_on)
reg("ax.common_square", "infer", arity=2, run=_pd_common_square)
