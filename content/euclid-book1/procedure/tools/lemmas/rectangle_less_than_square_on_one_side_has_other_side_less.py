"""Lemma: if the rectangle contained by two straight lines U, V is less than the square on U, then V is less than U.
Proved from Book I by trichotomy. V is not equal to U: the rectangle U, V would then be the rectangle U, U
(lem:rectangles_contained_by_equal_straight_lines_equal), which is the square on U
(lem:rectangle_contained_by_straight_line_and_itself_is_square_on_it). Nor is V greater than U: cut off from V a
part equal to U (I.3); the rectangle V, U is greater than the rectangle on that part and U
(lem:rectangle_on_greater_straight_line_greater), which is again the rectangle U, U, the square on U. So V is less."""


def rectangle_less_than_square_on_one_side_has_other_side_less(t, fact, reason):
    """`fact` states the square on U greater than the rectangle contained by U, V (U, V straight lines named by their
    ends). Returns the step concluding U greater than V."""
    f = P.one_fact(fact.value)
    (s_,), (r_,) = f[1], f[2]
    u = s_[2:]
    w = r_[2:]
    v = w[2:] if w[:2] == u else w[:2]
    assert sorted(w[:2]) == sorted(u) or sorted(w[2:]) == sorted(u), "the square is not on a side of the rectangle"
    # V's ends: the end it shares with U first, if any
    v0 = next((c for c in v if c in u), v[0])
    v1 = v.replace(v0, "", 1)
    U_, V_ = f"{u[0]}{u[1]}", f"{v0}{v1}"
    ns = list(dict.fromkeys(u + v))

    def figure(k):
        # the supposed figure (note 51): the same points, V drawn k times U from its first end
        m = t.coords
        f_ = {n: pt(n, *m[n]) for n in ns}
        L = math.dist(m[u[0]], m[u[1]]) * k
        d = P.sub(m[v1], m[v0])
        s = L / math.hypot(*d)
        f_[v1] = pt(v1, m[v0][0] + s * d[0], m[v0][1] + s * d[1])
        f_.update(segs(u, v0 + v1))
        return f_

    def equal(sub, s_, args):
        Ua, Ub, Va, Vb = (sub.points[c] for c in (u[0], u[1], v0, v1))
        e1 = rectangles_contained_by_equal_straight_lines_equal(sub, Ua, Ub, Va, Vb, None, s_,
                                                                f"{V_} would equal {U_}, so the rectangle {U_}, {V_} would equal the rectangle {U_}, {U_}")
        e2 = rectangle_contained_by_straight_line_and_itself_is_square_on_it(sub, Ua, Ub, f"the rectangle {U_}, {U_} is the square on {U_}")
        e = sub.step("ax.trans", [e1, e2], f"so the rectangle {U_}, {V_} would equal the square on {U_}")
        sub.step("ax.absurd", [e, args[0]], f"but the rectangle {U_}, {V_} is less than the square on {U_}: impossible")

    def greater(sub, s_, args):
        Ua, Ub, Va, Vb = (sub.points[c] for c in (u[0], u[1], v0, v1))
        n_ = fresh_names(sub, 1)[0]
        S = sub.tool("c.I3.on", [Vb, Va, Ua, Ub, s_], n_, f"from {V_} cut off {v0}{n_} equal to {U_}")
        eS = pick(S, P.facts_of(S.value)[0])
        g1 = rectangle_on_greater_straight_line_greater(sub, Va, S, Vb, Ua, Ub,
                                                        f"{n_} is between {v0} and {v1}: the rectangle {V_}, {U_} is greater than the rectangle {v0}{n_}, {U_}")
        e1 = rectangles_contained_by_equal_straight_lines_equal(sub, Va, S, Ua, Ub, eS, None,
                                                                f"{v0}{n_} equals {U_}, so the rectangle {v0}{n_}, {U_} equals the rectangle {U_}, {U_}")
        e2 = rectangle_contained_by_straight_line_and_itself_is_square_on_it(sub, Ua, Ub, f"the rectangle {U_}, {U_} is the square on {U_}")
        g = sub.step("ax.subst", [g1, e1], f"put the rectangle {U_}, {U_} for the rectangle {v0}{n_}, {U_}", out=P.rect(v0, n_, u[0], u[1]))
        g = sub.step("ax.subst", [g, e2], f"and the square on {U_} for the rectangle {U_}, {U_}: the rectangle {U_}, {V_} would be greater "
                     f"than the square on {U_}", out=P.rect(u[0], u[1], u[0], u[1]))
        sub.step("ax.absurd", [g, args[0]], f"but it is less than the square on {U_}: impossible")

    with t.use("lem:rectangle_less_than_square_on_one_side_has_other_side_less", reason, inputs=[fact]):
        n1 = t.suppose(eq([seg(*V_)], [seg(*U_)]), figure(1.0), [fact], f"suppose {V_} were equal to {U_}", equal)
        n2 = t.suppose(gt([seg(*V_)], [seg(*U_)]), figure(1.5), [fact], f"suppose {V_} were greater than {U_}", greater)
        return t.step("ax.trichotomy", [n1, n2], f"{V_} is neither equal to {U_} nor greater than it: so {U_} is greater than {V_}")
