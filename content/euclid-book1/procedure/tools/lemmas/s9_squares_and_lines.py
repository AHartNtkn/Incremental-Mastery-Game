"""Lemmas on squares and their sides, proved from Book I (Book I never states them).

s9_greater_square(t, fact, reason, at=None, avoid=""): `fact` says the straight line BA is greater than CD. Writes
the proof beneath one step named "lem:greater_line_has_greater_square" and returns the step concluding the
square on BA greater than the square on CD. The proof: from BA cut off BE equal to CD (I.3); at E draw EK at
right angles to BA (I.11); the circle with centre B through A meets EK at P, so BP equals BA; the triangle BEP is
right-angled at E, so the square on BP is the squares on BE, EP (I.47), greater than the square on BE (the whole
than its part). `at` names B (default an end the two lines share); the new points' names avoid `avoid` too.

s9_greater_line(t, fact, reason): `fact` says the square on BA is greater than the square on CD. Writes the proof
beneath one step named "lem:greater_square_on_greater_line" and returns the step concluding BA greater than CD:
BA is not equal to CD, else the squares on them would be equal; nor less, else its square would be the less
(the lemma above, in the supposed figure); so it is greater (trichotomy).

These are tools/solve.py's greater_square and greater_line, with one change: the points a supposed figure adds
are named apart from every point of the whole figure, so a letter never names two different points in one
solution."""


def s9_greater_square(t, fact, reason, at=None, avoid=""):
    with t.use("lem:greater_line_has_greater_square", reason):
        return _s9_greater_square(t, fact, at, avoid)


def _s9_greater_square(t, fact, at=None, avoid=""):
    f = fact.value
    (x,), (y,) = f[1], f[2]
    big, small = P.letters(x), P.letters(y)
    b = at or next((c for c in big if c in small), big[0])
    a = big.replace(b, "", 1)
    c, d = (b, small.replace(b, "", 1)) if b in small else (small[0], small[1])
    B, A, C, D = (t.points[n] for n in (b, a, c, d))
    nE = s9_letters(t, 1, avoid)[0]
    Ee = t.tool("c.I3.on", [A, B, C, D, fact], nE, f"from {b}{a} cut off {b}{nE} equal to {c}{d}")
    m = t.coords
    BA, BE = math.dist(m[b], m[a]), math.dist(m[b], m[nE])
    nK = s9_letters(t, 1, avoid)[0]
    at0 = P.WANT["c.I11"]([Ee.value, B.value, A.value], nK)[0]
    u = P.sub(at0, m[nE])
    h = math.sqrt(BA * BA - BE * BE) / math.hypot(*u)
    P0 = (m[nE][0] + h * u[0], m[nE][1] + h * u[1])
    K = free_point(t, "c.I11", [Ee, B, A], nK, f"at {nE} draw {nE}{nK} at right angles to {b}{a}", avoid=[P0], past=[P0])
    jK = t.step("g.join", [Ee, K], f"join {nE}{nK}")
    circ = t.step("g.circle", [B, A], f"with centre {b} and distance {b}{a} describe a circle")
    nP = s9_letters(t, 1, avoid)[0]
    Pp = t.step("g.mark", [circ, jK, B, A, Ee, K], f"mark {nP} where the circle meets {nE}{nK}", result=pt(nP, *P0))
    eP = t.step("def.circle", [circ, B, A, Pp], f"{b}{nP} is drawn from the centre to the circle, so it equals {b}{a}")
    t.step("g.join", [B, Pp], f"join {b}{nP}")
    s = t.step("fig.same_angle", [K, Ee, B, Pp], f"{nP} is on {nE}{nK}, so the angle {b}{nE}{nP} is the angle {b}{nE}{nK}")
    r = t.step("ax.trans", [s, pick(K, eq([ang(b, nE, nK)], ["R"]))], f"so the angle {b}{nE}{nP} is a right angle")
    q = t.step("I.47", [r], f"{b}{nE}{nP} is right-angled at {nE}: the square on {b}{nP} equals the squares on {b}{nE} and {nE}{nP}")
    w = t.step("ax.whole_part_sum", [q], f"so the square on {b}{nP} is greater than the square on {b}{nE}, the whole than its part")
    w = pick(w, gt([P.sq(b, nP)], [P.sq(b, nE)]))
    s1 = t.step("lem.sq_of_equal", [eP], f"{b}{nP} equals {b}{a}, so the squares on them are equal")
    s2 = t.step("lem.sq_of_equal", [pick(Ee, P.facts_of(Ee.value)[0])], f"{b}{nE} equals {c}{d}, so the squares on them are equal")
    w = t.step("ax.subst", [w, s1], f"put the square on {b}{a} for the square on {b}{nP}", out=P.sq(b, nP))
    return t.step("ax.subst", [w, s2], f"and the square on {c}{d} for the square on {b}{nE}: the square on {b}{a} is greater than the square on {c}{d}",
                  out=P.sq(b, nE))


def s9_greater_line(t, fact, reason):
    f = fact.value
    (x,), (y,) = f[1], f[2]
    big, small = P.letters(x), P.letters(y)
    ns = list(dict.fromkeys(big + small))
    m = t.coords
    outer = "".join(t.coords)

    def figure(greater):
        # the supposed figure (note 51): the same points, the line supposed the greater or equal drawn so, its end
        # apart from the other line moved
        lo, sh = (big, small) if greater is None else (small, big)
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
        w = _s9_greater_square(sub, s_, avoid=outer)
        sub.step("ax.absurd", [w, args[0]], f"but the square on {big} is greater than the square on {small}: impossible")

    with t.use("lem:greater_square_on_greater_line", reason):
        n1 = t.suppose(eq([seg(*big)], [seg(*small)]), figure(None), [fact], f"suppose {big} were equal to {small}", equal)
        n2 = t.suppose(gt([seg(*small)], [seg(*big)]), figure("small"), [fact], f"suppose {big} were less than {small}", less)
        return t.step("ax.trichotomy", [n1, n2], f"{big} is neither equal to {small} nor less than it: so {big} is greater than {small}")
