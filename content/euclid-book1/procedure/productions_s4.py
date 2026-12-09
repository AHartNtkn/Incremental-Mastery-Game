# Primitives added by the Book I solving job, worker s4 (exec'd in productions.py's namespace).


def _one_line(v):
    """Two straight lines cannot enclose a space (the uniqueness Postulate 1 assumes, which I.4's proof uses as
    sup.join does): through two points there is one straight line. Inputs: the fact that X, O, Y lie on one
    straight line (proved, I.14), then X and Y, then A and C, which the trace knows to lie on the straight
    line through X and Y, then O. The straight line XY and the straight line through A, X, Y, C are one, so
    O lies on AC: the result is the straight line of A, O and C, in the order they lie. Further inputs, after
    O, are other proved straight lines the step reads A or C on (a step reads a proved line only by citing
    it, note 61 F2): Q proved on the straight line EX, with E and X on XY, is on XY."""
    f = one_fact(v[0])
    assert f is not None and f[0] == "line" and len(f[1]) == 3, "not three points on one straight line"
    x, y, a, c, o = v[1:6]
    assert all(is_point(p) for p in (x, y, a, c, o))
    assert all((one_fact(g) or [None])[0] == "line" for g in v[6:]), "a further input that is not a straight line"
    X, Y, A, C, O = names(v[1:6])
    assert X != Y and set(f[1]) == {X, Y, O}, "not the straight line's points"
    assert len({A, C, O}) == 3, "O is A or C"
    assert dist(xy(x), xy(y)) > EPS
    # A and C on the straight line XY: an exact incidence, read only where the trace knows it (a datum or a
    # construction's), never off the figure alone (collinear's reading)
    assert collinear(xy(a), xy(x), xy(y), ask=0) and collinear(xy(c), xy(x), xy(y), ask=0), "A or C is not on XY"
    return norm(["line", order_on_line([A, O, C], coords(v[1:6]))])


reg("post.1.one_line", "infer", arity=None, run=_one_line)
DECL["post.1.one_line"] = ([["fact:line"] + _P5 + ["fact*"]], {"line"})
PRODUCTIONS["post.1.one_line"].update(ports=DECL["post.1.one_line"][0], concludes=frozenset({"line"}))
PRODUCTIONS["post.1.one_line"]["run"] = _held("post.1.one_line", PRODUCTIONS["post.1.one_line"]["run"])
