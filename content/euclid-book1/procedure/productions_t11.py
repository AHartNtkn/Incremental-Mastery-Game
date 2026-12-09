# Primitive steps added for the Book I solving job, tag t11 (exec'd in productions.py's namespace).
#
# def.orthogonal: the definition of circles cutting one another orthogonally, a notion collected problems use and
# no book of the Elements defines. Two circles cut one another orthogonally at a point common to both when the
# straight lines touching them there (III Def. 2) are at right angles. A definition is a first principle (DOMAIN.md,
# "The trace test": a notion a later book defines enters by its definition, one production per definition), so this
# is a primitive; every property of orthogonal circles a solution needs (the radii to the common point at right
# angles, and so on) is proved from it. Two readings, as the other definitions read both ways:
# - the circles cut orthogonally at P, a straight line PU touching the one at P and a straight line PV touching the
#   other at P: the angle UPV is a right angle;
# - a straight line PU touching one circle at P, a straight line PV touching another at P, and the angle UPV a right
#   angle: the circles cut orthogonally at P.
# The fact is ["orth", c1, c2, P], each circle named as the circle facts name it (its centre and the point it was
# drawn through), the two in sorted order, P the point at which they cut.


def _orth_fact(c1, c2, p):
    a, b = sorted([c1, c2])
    return ["orth", a, b, p]


def _def_orthogonal(v):
    fs = [one_fact(x) for x in v]
    assert len(fs) == 3 and all(f is not None for f in fs), "not three facts"
    if fs[0][0] == "orth":
        o, t1, t2 = fs
        assert t1[0] == "touch" and t2[0] == "touch", "not two touching straight lines"
        P_ = o[3]
        assert t1[1] != t2[1] and {t1[1], t2[1]} == {o[1], o[2]}, "not straight lines touching the two circles"
        assert t1[2][0] == P_ and t2[2][0] == P_, "not touching at the point where the circles cut"
        return eq([ang(t1[2][1], P_, t2[2][1])], ["R"])
    t1, t2, r = fs
    assert t1[0] == "touch" and t2[0] == "touch" and t1[1] != t2[1], "not straight lines touching two circles"
    P_ = t1[2][0]
    assert t2[2][0] == P_, "not touching at one point"
    assert t1[2][1] != t2[2][1], "one straight line"
    assert r == eq([ang(t1[2][1], P_, t2[2][1])], ["R"]), "not the angle of the touching straight lines a right angle"
    return _orth_fact(t1[1], t2[1], P_)


reg("def.orthogonal", "infer", arity=3, run=_def_orthogonal)
PRODUCTIONS["def.orthogonal"]["ports"] = [[F, F, F]]
PRODUCTIONS["def.orthogonal"]["concludes"] = frozenset({"=:a", "orth"})
PRODUCTIONS["def.orthogonal"]["run"] = _held("def.orthogonal", PRODUCTIONS["def.orthogonal"]["run"])

CIRCLE_KINDS = CIRCLE_KINDS + ("orth",)
_circle_numeric_before_t11 = circle_numeric


def circle_numeric(f, m):
    """The circle statements, with circles cutting orthogonally: the point on both, the radii to it at right
    angles (the touching lines are at right angles to the radii, so this is the definition's figure)."""
    if f[0] == "orth":
        c1, c2, P_ = f[1], f[2], f[3]
        on = _num_on(m, P_, c1) and _num_on(m, P_, c2)
        u, w = sub(m[c1[0]], m[P_]), sub(m[c2[0]], m[P_])
        return on and abs(dot(u, w)) < 1e-6 * math.hypot(*u) * math.hypot(*w)
    return _circle_numeric_before_t11(f, m)
