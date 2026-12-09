"""Lemma (IV.5): about a given triangle to describe a circle. Euclid's construction and
proof: the straight lines at right angles to two sides at their middle points meet at F;
F is equally distant from the ends of each of those sides (I.4), so the circle about F
through one angle passes through the other two (IV Def. 6)."""


def s0_equal_from_bisector(t, F, M, a, b, K, rK, eM):
    """M bisects ab (eM: aM equals Mb), MK is at right angles to ab at M (rK: the angle a M K is right),
    F is on MK: Fa equals Fb (I.4). Returns the step."""
    R = t.points
    Fn, Mn, an, bn, Kn = (x.value["pt"] for x in (F, M, a, b, K))
    rA = _right_transfer(t, R, Mn, an, Kn, an, Fn, rK)
    s1 = t.step("I.13", [F, M, a, b], f"{Fn}{Mn} stands on {an}{bn}: the angles {Fn}{Mn}{an} and {Fn}{Mn}{bn} together equal two right angles")
    s2 = t.step("ax.subst", [s1, rA], f"the angle {Fn}{Mn}{an} is a right angle", out=ang(an, Mn, Fn))
    rB = t.step("ax.cancel", [s2], f"take one right angle from both: the angle {Fn}{Mn}{bn} is a right angle")
    s4 = t.step("ax.trans", [rA, rB], f"both are right angles, so the angles {Fn}{Mn}{an} and {Fn}{Mn}{bn} are equal")
    s5 = t.step("ax.common", [F, M], f"{Fn}{Mn} is common to the triangles {Fn}{Mn}{an} and {Fn}{Mn}{bn}")
    k = t.step("I.4", [eM, s5, s4], f"{an}{Mn}, {Mn}{Fn} equal {bn}{Mn}, {Mn}{Fn} and contain equal angles: so {Fn}{an} equals {Fn}{bn}")
    return pick(k, eq([seg(Fn, an)], [seg(Fn, bn)]))


def s0_circle_described_about_triangle(t, A, B, C, reason=None):
    """Describe a circle about the triangle ABC. Returns (the circle, its centre, the step concluding it
    is described about the triangle, and name -> the step saying B, C are on it)."""
    An, Bn, Cn = (x.value["pt"] for x in (A, B, C))
    with t.use("lem:circle_described_about_triangle", reason or f"describe a circle about the triangle {An}{Bn}{Cn}"):
        D_, E_, K_, L_, F_ = s0_fresh(t, 5)
        m = t.coords
        D = t.tool("c.I10", [A, B], D_, f"bisect {An}{Bn} at {D_}")
        E = t.tool("c.I10", [A, C], E_, f"bisect {An}{Cn} at {E_}")
        m = t.coords
        k0 = P.WANT["c.I11"]([D.value, A.value, B.value], K_)[0]
        l0 = P.WANT["c.I11"]([E.value, A.value, C.value], L_)[0]
        hit = _line_meet(m[D_], k0, m[E_], l0)[0]
        K = free_point(t, "c.I11", [D, A, B], K_, f"at {D_} draw {D_}{K_} at right angles to {An}{Bn}", avoid=[hit],
                       avoid_lines=[(m[E_], l0)])
        L = free_point(t, "c.I11", [E, A, C], L_, f"at {E_} draw {E_}{L_} at right angles to {An}{Cn}", avoid=[hit],
                       avoid_lines=[(m[D_], k0)])
        F = line_meet(t, D, K, E, L, F_)
        for x in (A, B, C):
            t.step("g.join", [F, x], f"join {F_}{x.value['pt']}")
        rK = pick(K, P.facts_of(K.value)[0])
        rL = pick(L, P.facts_of(L.value)[0])
        eB = s0_equal_from_bisector(t, F, D, A, B, K, rK, pick(D, eq([seg(An, D_)], [seg(D_, Bn)])))
        eC = s0_equal_from_bisector(t, F, E, A, C, L, rL, pick(E, eq([seg(An, E_)], [seg(E_, Cn)])))
        k = t.step("g.circle", [F, A], f"with centre {F_} and distance {F_}{An} describe a circle")
        oB = t.step("def.circle", [k, F, A, B, eB], f"{F_}{Bn} equals {F_}{An}, the radius: so {Bn} is on the circle")
        oC = t.step("def.circle", [k, F, A, C, eC], f"{F_}{Cn} equals {F_}{An}, the radius: so {Cn} is on the circle")
        about = t.step("def.IV.6", [k, A, B, C, oB, oC],
                       f"the circumference passes through each angle {An}, {Bn}, {Cn} of the triangle: the circle is described about it")
        return k, F, about, {Bn: oB, Cn: oC}
