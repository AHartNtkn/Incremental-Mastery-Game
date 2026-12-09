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
