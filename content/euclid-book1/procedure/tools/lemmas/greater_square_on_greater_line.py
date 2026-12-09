"""Lemma: the greater square stands on the greater straight line, proved from Book I: `fact` says the square on BA
is greater than the square on CD. BA is not equal to CD, else the squares on them would be equal; nor less, else
its square would be the less (lem:greater_line_has_greater_square, in the supposed figure); so it is greater
(trichotomy). Returns the step concluding BA greater than CD."""


def greater_square_on_greater_line(t, fact, reason):
    f = fact.value
    (x,), (y,) = f[1], f[2]
    big, small = P.letters(x), P.letters(y)
    ns = list(dict.fromkeys(big + small))

    def figure(greater):
        # the supposed figure (note 51): the same points, the line supposed the greater or equal drawn so, its end
        # apart from the other line moved
        lo, sh = (big, small) if greater is None else (small, big)
        m = t.coords
        f_ = {n: pt(n, *m[n]) for n in ns}
        p, q = (sh[0], sh[1]) if sh[0] in lo or sh[1] not in lo else (sh[1], sh[0])
        L = math.dist(m[lo[0]], m[lo[1]]) * (1.0 if greater is None else 0.6)
        d = P.sub(m[q], m[p])
        u = L / math.hypot(*d)
        f_[q] = pt(q, m[p][0] + u * d[0], m[p][1] + u * d[1])
        f_.update(segs(big, small))
        return f_

    def equal(sub, s_, args):
        e = sub.step("lem.sq_of_equal", [s_], f"then the squares on {big} and {small} would be equal")
        sub.step("ax.absurd", [e, args[0]], f"but the square on {big} is greater than the square on {small}: impossible")

    def less(sub, s_, args):
        w = greater_line_has_greater_square(sub, s_, f"{small} would be greater than {big}, so the square on {small} would be greater than the square on {big}")
        sub.step("ax.absurd", [w, args[0]], f"but the square on {big} is greater than the square on {small}: impossible")

    with t.use("lem:greater_square_on_greater_line", reason, inputs=[fact]):
        n1 = t.suppose(eq([seg(*big)], [seg(*small)]), figure(None), [fact], f"suppose {big} were equal to {small}", equal)
        n2 = t.suppose(gt([seg(*small)], [seg(*big)]), figure("small"), [fact], f"suppose {big} were less than {small}", less)
        return t.step("ax.trichotomy", [n1, n2], f"{big} is neither equal to {small} nor less than it: so {big} is greater than {small}")
