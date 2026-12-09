# Primitives added by the Book I solving job, worker s3 (exec'd in productions.py's namespace).


def _on_line_through(v):
    """Two straight lines cannot enclose a space (the uniqueness Postulate 1 assumes): through two points there
    is one straight line. Inputs: the fact that X, O, Y lie on one straight line (proved, I.14), then X and Y,
    then A, which the trace knows to lie on the straight line through X and Y, then O. The straight line XOY and
    the straight line through A, X, Y are one, so O lies on it: the result is the straight line of A, O and X, in
    the order they lie. Further inputs, after O, are other proved straight lines the step reads A on (a step
    reads a proved line only by citing it, note 61 F2). (post.1.one_line is the same principle where two known
    points other than X and Y are wanted on the result.)"""
    f = one_fact(v[0])
    assert f is not None and f[0] == "line" and len(f[1]) == 3, "not three points on one straight line"
    x, y, a, o = v[1:5]
    assert all(is_point(p) for p in (x, y, a, o))
    assert all((one_fact(g) or [None])[0] == "line" for g in v[5:]), "a further input that is not a straight line"
    X, Y, A, O = names(v[1:5])
    assert X != Y and set(f[1]) == {X, Y, O}, "not the straight line's points"
    assert len({A, O, X, Y}) == 4
    assert dist(xy(x), xy(y)) > EPS
    # A on the straight line XY: an exact incidence, read only where the trace knows it
    assert collinear(xy(a), xy(x), xy(y), ask=0), "A is not on XY"
    return norm(["line", order_on_line([A, O, X], coords(v[1:5]))])


reg("post.1.on_line", "infer", arity=None, run=_on_line_through)
DECL["post.1.on_line"] = ([["fact:line"] + _P4 + ["fact*"]], {"line"})
PRODUCTIONS["post.1.on_line"].update(ports=DECL["post.1.on_line"][0], concludes=frozenset({"line"}))
PRODUCTIONS["post.1.on_line"]["run"] = _held("post.1.on_line", PRODUCTIONS["post.1.on_line"]["run"])
