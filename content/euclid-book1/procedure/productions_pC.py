# Primitives added by the proofs of I.27-I.34 (tools/props_pC.py). Exec'd in productions.py's namespace.

# ---- Def. 23 read the other way (Euclid's last step of I.27)
#
# The supposition of I.27's indirect proof is that the two straight lines, produced, meet at a point on one
# side of the straight line falling on them; it is written as the fact
#   ["meet", "AB", "CD", "G", "EF", "X"]   the straight lines AB and CD, produced, meet at G, on the side of
#                                          the straight line EF where X is
# (the two lines named as a parallel names them). It is only ever supposed, and denied by the argument.

def _def_I23_from(v):
    """Def. 23, read the other way: straight lines in one plane which, produced indefinitely in both
    directions, meet in neither direction are parallel. Inputs: the denial that AB and CD meet on the side
    of EF where X is, the denial that they meet on the side where Y is, then the points those facts name
    other than the meeting point, in the order written, each once. E is on AB and F on CD, so the two
    straight lines can meet only off EF, on one side of it or the other: X and Y must be on opposite sides
    of EF, and neither line may be EF itself. Result: AB parallel to CD."""
    f, g = v[0], v[1]
    assert is_fact(f) and is_fact(g) and f[0] == "not" and g[0] == "not", "not two denials"
    m1, m2 = f[1], g[1]
    assert is_fact(m1) and is_fact(m2) and m1[0] == "meet" and m2[0] == "meet", "not two denied meetings"
    assert m1[1:3] == m2[1:3] and m1[4] == m2[4], "not the same two straight lines and the same falling line"
    L1, L2, EF = m1[1], m1[2], m1[4]
    X, Y = m1[5], m2[5]
    want = list(dict.fromkeys(L1 + L2 + EF + X + Y))
    assert len(v) == 2 + len(want), "the points the denials name, each once"
    for k, p in zip(want, v[2:]):
        assert is_point(p) and p["pt"] == k
    m = coords(v[2:])
    E_, F_ = EF[0], EF[1]
    e, ff = m[E_], m[F_]
    assert dist(e, ff) > EPS
    # E on the one straight line and F on the other, neither line the falling one
    assert collinear(m[L1[0]], m[L1[1]], e, ask=2) and collinear(m[L2[0]], m[L2[1]], ff, ask=2), \
        "the falling straight line does not meet both"
    assert not (collinear(e, ff, m[L1[0]]) and collinear(e, ff, m[L1[1]])), "a straight line is the falling one"
    assert not (collinear(e, ff, m[L2[0]]) and collinear(e, ff, m[L2[1]])), "a straight line is the falling one"
    assert opposite_sides(m[X], m[Y], e, ff), "the two denials are not of the two sides"
    return par(L1, L2)


reg("def.I.23.from", "infer", arity=None, run=_def_I23_from)
DECL["def.I.23.from"] = ([["fact:not:meet", "fact:not:meet", "pt{4,None}"]], {"par"})
# held to its ports as productions.py holds every declared production (this file runs after that loop)
_p = PRODUCTIONS["def.I.23.from"]
_p["ports"], _p["concludes"] = DECL["def.I.23.from"][0], frozenset(DECL["def.I.23.from"][1])
_p["run"] = _held("def.I.23.from", _p["run"])
