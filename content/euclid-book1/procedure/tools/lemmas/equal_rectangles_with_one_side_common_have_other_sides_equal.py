"""Lemma: equal rectangles with one side common have their other sides equal: if the rectangle contained by P, Q
equals the rectangle contained by P, R, then Q equals R. Proved from Book I by trichotomy. Were Q greater than R,
cut off from Q a part equal to R (I.3); the rectangle Q, P is greater than the rectangle on that part and P
(lem:rectangle_on_greater_straight_line_greater), which is the rectangle R, P
(lem:rectangles_contained_by_equal_straight_lines_equal): the rectangle P, Q would be greater than the rectangle P, R,
which it equals. Likewise R is not greater than Q. So they are equal."""


def equal_rectangles_with_one_side_common_have_other_sides_equal(t, fact, p, q, r, reason):
    """`fact` states the rectangle contained by p, q equal to the rectangle contained by p, r (p, q, r straight lines
    named by their ends, e.g. "AB"). Returns the step concluding q equal to r."""
    assert P.one_fact(fact.value) == eq([P.rect(p[0], p[1], q[0], q[1])], [P.rect(p[0], p[1], r[0], r[1])]), \
        "not the rectangle p, q equal to the rectangle p, r"
    ns = list(dict.fromkeys(p + q + r))

    def ends(big, small):
        """The end of `big` the supposed figure moves (one no other straight line has), and its other end."""
        far = next(c for c in (big[1], big[0]) if c not in p + small)
        return big.replace(far, "", 1), far

    def figure(big, small):
        # the supposed figure (note 51): the same points, `big` drawn half as long again as `small` from its fixed end
        m = t.coords
        near, far = ends(big, small)
        f_ = {n: pt(n, *m[n]) for n in ns}
        k = 1.5 * math.dist(m[small[0]], m[small[1]]) / math.dist(m[near], m[far])
        f_[far] = pt(far, m[near][0] + k * (m[far][0] - m[near][0]), m[near][1] + k * (m[far][1] - m[near][1]))
        f_.update(segs(p, q, r))
        return f_

    def greater(sub, s_, args, big, small):
        near, far = ends(big, small)
        Pa, Pb, Bn, Bf, Sa, Sb = (sub.points[c] for c in (p[0], p[1], near, far, small[0], small[1]))
        n_ = fresh_names(sub, 1)[0]
        S = sub.tool("c.I3.on", [Bf, Bn, Sa, Sb, s_], n_, f"from {near}{far} cut off {near}{n_} equal to {small}")
        eS = pick(S, P.facts_of(S.value)[0])
        g1 = rectangle_on_greater_straight_line_greater(
            sub, Bn, S, Bf, Pa, Pb, f"{n_} is between {near} and {far}: the rectangle {near}{far}, {p} is greater than the rectangle {near}{n_}, {p}")
        e1 = rectangles_contained_by_equal_straight_lines_equal(
            sub, Bn, S, Pa, Pb, eS, None, f"{near}{n_} equals {small}, so the rectangle {near}{n_}, {p} equals the rectangle {small}, {p}")
        g = sub.step("ax.subst", [g1, e1], f"put the rectangle {small}, {p} for the rectangle {near}{n_}, {p}: the rectangle {p}, {big} "
                     f"would be greater than the rectangle {p}, {small}", out=P.rect(near, n_, p[0], p[1]))
        sub.step("ax.absurd", [g, args[0]], f"but the rectangles {p}, {q} and {p}, {r} are equal: impossible")

    with t.use("lem:equal_rectangles_with_one_side_common_have_other_sides_equal", reason, inputs=[fact]):
        out = [t.suppose(gt([seg(*big)], [seg(*small)]), figure(big, small), [fact], f"suppose {big} were greater than {small}",
                         lambda sub, s_, args, big=big, small=small: greater(sub, s_, args, big, small))
               for big, small in ((q, r), (r, q))]
        return t.step("ax.trichotomy.eq", out, f"{q} is neither greater nor less than {r}: they are equal")
