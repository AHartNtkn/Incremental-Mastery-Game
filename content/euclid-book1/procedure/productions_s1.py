# Primitives added by the Book I solving job, worker s1 (exec'd in productions.py's namespace).


def _beyond(v):
    """The order of points on a straight line (Euclid uses it without stating it; Common Notion 5 is its face
    for lengths): of two points D, E on one straight line from C, on the same side of C, the one farther
    from C lies beyond the other. Inputs C, E, D, then the fact that CD is greater than CE, then the two
    given straight lines that put E and D between C and one point X (E and D on the finite straight line CX);
    result: E lies between C and D."""
    c, e, d = v[:3]
    f = one_fact(v[3])
    C, E_, D = names(v[:3])
    assert f == gt([seg(C, D)], [seg(C, E_)]), "not CD greater than CE"
    l1, l2 = one_fact(v[4]), one_fact(v[5])
    assert l1[0] == "line" and l2[0] == "line", "not two straight lines"
    ends = []
    for L, X in ((l1, E_), (l2, D)):
        s = L[1]
        assert len(s) == 3 and s[1] == X and C in (s[0], s[2]), "the point is not between C and the other end"
        ends.append(s[0] if s[2] == C else s[2])
    assert ends[0] == ends[1], "not on one straight line from C on one side of it"
    return norm(["line", C + E_ + D])


reg("ord.beyond", "infer", arity=6, run=_beyond)
