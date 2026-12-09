# Primitive productions of the s6 solutions (exec'd in productions.py's namespace): definitions read the other
# way, as productions.py reads Def. 30 (def.square_from). Each is a first principle, never a result that needs
# proof.


def _is_rhombus(v):
    """Def. 22 (a rhombus is equilateral; the library's def.rhombus reads the sides off a rhombus), read the
    other way: a four-sided figure whose four sides are equal is a rhombus. Inputs: the four vertices in order,
    then facts giving equalities of its sides that link all four. Read as def.rhombus reads the term "rh" (all
    sides equal; a square is one too)."""
    ps, fs = v[:4], v[4:]
    assert len(ps) == 4 and all(is_point(p) for p in ps), "not the four corners"
    A, B, C, D = names(ps)
    P_ = [xy(p) for p in ps]
    sgn = {side(P_[(i + 2) % 4], P_[i], P_[(i + 1) % 4]) for i in range(4)}
    assert sgn in ({1}, {-1}), "not the corners of a four-sided figure in order"
    sides, _ = _square_parts(A + B + C + D)
    have = []
    for x in fs:
        have += facts_of(x)
    assert have, "no equalities of the sides"
    groups = {s: {s} for s in sides}
    for f in have:
        e = eq_sides(f)
        assert e and single(e[0]) in groups and single(e[1]) in groups, "a fact that is not an equality of two sides"
        u = groups[single(e[0])] | groups[single(e[1])]
        for s in u:
            groups[s] = u
    assert all(len(groups[s]) == 4 for s in sides), "the equalities do not make all four sides equal"
    return ["rh", fig_name("rh", A + B + C + D)]


reg("def.rhombus_from", "infer", arity=None, run=_held("def.rhombus_from", _is_rhombus))
PRODUCTIONS["def.rhombus_from"].update(ports=[_P4 + ["fact*"]], concludes=frozenset({"rh"}))


def _same_angle_on_line(v):
    """The reading fig.same_angle makes (E on the ray BA: the angle EBC is the angle ABC), where the straight
    line through B, A and E is one a proposition proved (I.14, or a supposition denied), cited as the last input,
    as fig.par_on_line and I.13 take one (a step reads a proved line only by citing it, note 61 F2). Inputs A, B,
    C, E, then the fact that A, B, E are in one straight line."""
    a, b, c, e, f = v
    f = one_fact(f)
    assert f is not None and f[0] == "line", "not a straight line"
    A, B, C, Ee = names(v[:4])
    assert {A, B, Ee} <= set(f[1]), "not the straight line through B, A and E"
    assert on_ray(xy(e), xy(b), xy(a)) and triangle(xy(a), xy(b), xy(c))
    return eq([ang(A, B, C)], [ang(Ee, B, C)])


reg("fig.same_angle_on_line", "recognize", arity=5, run=_held("fig.same_angle_on_line", _same_angle_on_line))
PRODUCTIONS["fig.same_angle_on_line"].update(ports=[_P4 + ["fact:line"]], concludes=frozenset({"=:a"}))
