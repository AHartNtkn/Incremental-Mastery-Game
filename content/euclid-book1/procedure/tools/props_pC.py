# The proofs of I.27-I.34 (Euclid's, as Heath translates them), exec'd in tools/props.py's namespace
# (proof, P, Ref, fresh, byfact, pick, pt_of and the term helpers). Where Euclid's proof has cases, or a case he
# leaves to "similarly", the proof reads the figure and writes that case's argument.
import math as _m

_par = P.par
import trace  # noqa: E402
from trace import pt  # noqa: E402


def _pc_names(inputs):
    return [x.value["pt"] for x in inputs]


def _pc_unit(u):
    n = _m.hypot(*u)
    return (u[0] / n, u[1] / n)


def _pc_fresh(t, avoid=()):
    """A name for a point the proof makes: props.fresh's, else any capital letter not in use."""
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(t.givens) | set(avoid)
    try:
        c = fresh(t)
        if c not in used:
            return c
    except AssertionError:
        pass
    return trace.fresh(t, 1, avoid=used, prefer="GHKLMNPQSTUVWXYZEFABCDIJO")[0]


def _pc_between(t, a, b, c):
    """b between a and c, as the figure shows it (the readings are the steps' own)."""
    m = t.coords
    log, P.READING["log"] = P.READING["log"], None
    try:
        return P.between(m[a], m[b], m[c])
    finally:
        P.READING["log"] = log


def _pc_place(t, at, line):
    """Whether the place `at` stands apart from the figure: from every point, and from every straight line
    through two points not both on the line `line` (two places) it is taken on, by a few times the margin."""
    m = t.coords
    s = t.scale
    for k, x in m.items():
        if P.gap_deg(P.dist(at, x), s) < 6:
            return False
    on = lambda x: abs(P.cross(P.sub(line[1], line[0]), P.sub(x, line[0]))) < 1e-7 * max(1.0, P.dist(*line))
    ks = sorted(m)
    for i, a in enumerate(ks):
        for b in ks[:i]:
            if P.dist(m[a], m[b]) < 1e-9 or (on(m[a]) and on(m[b])):
                continue
            if P.gap_deg(P._off_line(m[a], m[b], at), s) < 3:
                return False
    return True


def _pc_line_to(t, X, Y, at):
    """A drawn straight line of the line XY on which the place `at` lies: one already drawn there, else XY
    joined where `at` is between X and Y, else the drawn straight line of XY nearest `at` produced towards
    it (XY joined first where none of it is drawn). Only what is needed is drawn. A drawn line counts as
    XY's only where the trace knows its ends to be on XY: one that only looks to lie along it is another
    straight line as far as the proof knows."""
    m = t.coords
    known = lambda z: z in (X, Y) or any({X, Y, z} <= L for L in t.lines)
    for kind, a, b, ref in t.objs:
        if not (known(a) and known(b)):
            continue
        if (kind == "seg" and (P.between(m[a], at, m[b]))) or (kind == "ray" and P.on_ray(at, m[a], m[b])):
            return ref
    if P.between(m[X], at, m[Y]):
        if t.drawn(X, Y):
            # drawn along a line the trace does not know XY to be: that drawn line is XY's
            return t.on_drawn(X, Y, at)
        return t.step("g.join", [t.points[X], t.points[Y]], f"join {X}{Y}")
    best = None
    for kind, a, b, _ in t.objs:
        if kind != "seg" or not (known(a) and known(b)):
            continue
        for u, w in ((a, b), (b, a)):
            if P.on_ray(at, m[u], m[w]) and not P.between(m[u], at, m[w]):
                if best is None or P.dist(m[w], at) < P.dist(m[best[1]], at):
                    best = (u, w)
    if best is None:
        best = (X, Y) if P.on_ray(at, m[X], m[Y]) else (Y, X)
    u, w = best
    return t.produce(t.points[u], t.points[w], f"produce {u}{w} beyond {w}")


def _pc_known_on(t, a, b):
    """The points the trace knows to lie on the straight line ab (given, constructed or proved there)."""
    return [z for z in sorted(t.points) if z in (a, b) or any({a, b, z} <= L for L in t.lines)]


def _pc_beyond(t, X, Y, why):
    """A point on the straight line XY beyond Y (away from X): one the figure already has there, else one
    taken on XY produced beyond Y, apart from the figure. Returns its name."""
    m = t.coords
    have = [z for z in _pc_known_on(t, X, Y) if z not in (X, Y) and _pc_between(t, X, Y, z)]
    if have:
        return min(have, key=lambda z: abs(P.dist(m[Y], m[z]) - t.scale))
    u = _pc_unit(P.sub(m[Y], m[X]))
    name = _pc_fresh(t)
    at = None
    for k in (1.0, 1.5, 0.7, 2.0, 0.5, 2.5, 3.0, 0.35):
        c = (m[Y][0] + k * t.scale * u[0], m[Y][1] + k * t.scale * u[1])
        if _pc_place(t, c, (m[X], m[Y])):
            at = c
            break
    if at is None:
        at = (m[Y][0] + t.scale * u[0], m[Y][1] + t.scale * u[1])
    obj = _pc_line_to(t, X, Y, at)
    ends = obj.value.get("seg") or obj.value.get("ray")
    t.step("g.point", [obj] + [t.points[c] for c in ends], f"take a point {name} on {X}{Y} produced beyond {Y}{why}",
           result=pt(name, *at))
    return name


def _pc_mark(t, X1, Y1, X2, Y2, name, at, reason):
    """Draw the straight lines X1Y1 and X2Y2 as far as the place `at`, where they meet, and mark the point."""
    o1 = _pc_line_to(t, X1, Y1, at)
    o2 = _pc_line_to(t, X2, Y2, at)
    ends = [k for o in (o1, o2) for k in (o.value.get("seg") or o.value.get("ray"))]
    extra = [t.points[k] for k in dict.fromkeys(ends) if k not in (X1, Y1, X2, Y2)]
    return t.step("g.mark", [o1, o2, t.points[X1], t.points[Y1], t.points[X2], t.points[Y2]] + extra, reason,
                  result=pt(name, *at))


def _pc_meet_at(p, q, a, b):
    u, w = P.sub(q, p), P.sub(b, a)
    s = P.cross(P.sub(a, p), w) / P.cross(u, w)
    return (p[0] + s * u[0], p[1] + s * u[1])


def _pc_meets(t, X1, Y1, X2, Y2, name, reason):
    """Where the straight line X1Y1 meets X2Y2 (a recognition, its options every place on each), the lines
    drawn as far as that, and the point marked. Returns the point's ref (a drawn point where they meet at one)."""
    where = t.step("rec.meets", [t.points[X1], t.points[Y1], t.points[X2], t.points[Y2]], "",
                   decision=(P.meets_options(X1, Y1, X2, Y2),
                             f"where the straight line {X1}{Y1} meets the straight line {X2}{Y2}: between {X1} and {Y1}, "
                             f"beyond {Y1}, beyond {X1} or at either, and between {X2} and {Y2}, beyond either end or at either"))
    t.steps[-1]["reason"] = f"the straight line {X1}{Y1} meets {X2}{Y2} {where.value}"
    old = next((x[3:] for x in where.value.split(", ") if x.startswith("at ")), None)
    if old is not None:
        return t.points[old]
    m = t.coords
    at = _pc_meet_at(m[X1], m[Y1], m[X2], m[Y2])
    # a point of the figure the trace holds on both straight lines is where they meet: it is taken, not marked
    on = lambda k, X, Y: k in (X, Y) or any({X, Y, k} <= set(L) for L in t.lines)
    have = next((k for k, v in m.items() if P.dist(v, at) < 1e-9 and on(k, X1, Y1) and on(k, X2, Y2)), None)
    if have is not None:
        return t.points[have]
    return _pc_mark(t, X1, Y1, X2, Y2, name, at, reason)


def _pc_segs(fig, pts_on_line):
    """The drawn straight line through the points of one line in a supposed figure, from end to end, and
    the points on it, in order (the supposition states them on one straight line)."""
    m = {k: tuple(v["at"]) for k, v in fig.items() if P.is_point(v)}
    ns = P.order_on_line(list(dict.fromkeys(pts_on_line)), m)
    fig[f"s{len(fig)}"] = {"seg": "".join(sorted(ns[0] + ns[-1]))}
    if len(ns) > 2:
        fig[f"l{len(fig)}"] = ["line", ns]


def _pc_turned(t, ab, cd, E, F, u):
    """A supposed figure in which the straight line through the points `cd` (F among them) is turned about F
    so that it meets the line through the points `ab` (E among them) at a point G from E in the direction u
    along ab. The points keep their names; each point of cd keeps its distance from F, and a point of cd on
    G's side of EF stays on it. G is taken where no two of the figure's points fall at one place. Returns the
    figure's points (name -> place) and G's place."""
    m = t.coords
    e, f = m[E], m[F]
    base = max(P.dist(e, f), t.scale)
    ref = next(x for x in cd if x != F)
    d0 = _pc_unit(P.sub(m[ref], f))
    for k in (2.0, 2.6, 1.6, 3.3, 1.3, 4.1):
        g = (e[0] + k * base * u[0], e[1] + k * base * u[1])
        w = _pc_unit(P.sub(g, f))
        # the reference point of cd stays on its side of EF
        if not P.same_side(m[ref], g, e, f):
            w = (-w[0], -w[1])
        out = {x: m[x] for x in ab}
        for x in cd:
            s_ = P.dot(P.sub(m[x], f), d0)
            out[x] = (f[0] + s_ * w[0], f[1] + s_ * w[1])
        pts_ = list(out.values()) + [g]
        if all(P.dist(a, b) > 1e-3 * base for i, a in enumerate(pts_) for b in pts_[:i]):
            return out, g
    raise AssertionError("no supposed figure keeps the points apart")


def _pc_figure(places, lines, extra=()):
    fig = {k: pt(k, *v) for k, v in places.items()}
    for L in lines:
        _pc_segs(fig, L)
    for a, b in extra:
        fig[f"s{len(fig)}"] = {"seg": "".join(sorted(a + b))}
    return fig


# ---------------------------------------------------------------- I.27

@proof("I.27")
def i27(t, inputs, result):
    """The straight line EF falling on AB and CD makes the alternate angles AEF, EFD equal: AB is parallel to
    CD. If not, AB and CD produced meet, towards D or towards A, at G; in the triangle GEF the exterior angle
    is then equal to the interior and opposite angle, which is impossible (I.16). They meet in neither
    direction, so they are parallel (Def. 23)."""
    h = inputs[0]
    A, B, C, D, E, F = _pc_names(inputs[1:7])
    L1, L2 = "".join(sorted(A + B)), "".join(sorted(C + D))
    ab, cd = list(dict.fromkeys([A, B, E])), list(dict.fromkeys([C, D, F]))
    G = _pc_fresh(t)
    denials = []
    for toward in (D, A):
        # towards D: G on AB produced beyond E away from A; towards A: G on the ray from E through A
        u = _pc_unit(P.sub(t.coords[E], t.coords[A]))
        places, g = _pc_turned(t, ab, cd, E, F, u if toward == D else (-u[0], -u[1]))
        places[G] = g
        fig = _pc_figure(places, [ab + [G], cd + [G]], [(E, F)])
        sup = ["meet", L1, L2, G, E + F, toward]

        def argue(sub, s_, args, toward=toward):
            p = sub.points
            if toward == D:
                ext = sub.step("I.16", [p[F], p[G], p[E], p[A]],
                               f"in the triangle {G}{E}{F} the side {G}{E} is produced to {A}: the exterior angle {A}{E}{F} "
                               f"is greater than the interior and opposite angle {E}{F}{G}")
                big = pick(ext, gt([ang(F, E, A)], [ang(G, F, E)]))
                same = sub.step("fig.same_angle", [p[D], p[F], p[E], p[G]],
                                f"{G} is on {F}{D}: the angle {E}{F}{G} is the angle {E}{F}{D}")
                e = sub.step("ax.trans", [args[0], same],
                             f"the angle {A}{E}{F} equals {E}{F}{D}, which is {E}{F}{G}: so {A}{E}{F} equals {E}{F}{G}")
            else:
                ext = sub.step("I.16", [p[E], p[G], p[F], p[D]],
                               f"in the triangle {G}{E}{F} the side {G}{F} is produced to {D}: the exterior angle {E}{F}{D} "
                               f"is greater than the interior and opposite angle {G}{E}{F}")
                big = pick(ext, gt([ang(E, F, D)], [ang(G, E, F)]))
                same = sub.step("fig.same_angle", [p[A], p[E], p[F], p[G]],
                                f"{G} is on {E}{A}: the angle {G}{E}{F} is the angle {A}{E}{F}")
                e = sub.step("ax.trans", [args[0], same],
                             f"the angle {E}{F}{D} equals {A}{E}{F}, which is {G}{E}{F}: so {E}{F}{D} equals {G}{E}{F}")
            sub.step("ax.absurd", [e, big], "the exterior angle would be both equal to the interior and opposite angle "
                                            "and greater than it, which is impossible")
        where = f"towards {D}, on the side of {E}{F} where {D} is" if toward == D else f"towards {A}, on the side of {E}{F} where {A} is"
        denials.append(t.suppose(sup, fig, [h], f"suppose {A}{B} and {C}{D}, produced, met {where}, at {G}", argue))
    want = list(dict.fromkeys(L1 + L2 + E + F + D + A))
    return [t.step("def.I.23.from", denials + [t.points[x] for x in want],
                   f"{A}{B} and {C}{D}, produced, meet in neither direction: they are parallel (Def. 23)")]



# ---------------------------------------------------------------- I.28

def _pc_opposite(t, A, B, E, why):
    """A point of the straight line AB on the other side of E from B: A itself where E is between A and B,
    else a point taken on BE produced beyond E."""
    if _pc_between(t, A, E, B):
        return A
    return _pc_beyond(t, B, E, why)


@proof("I.28.int")
def i28_int(t, inputs, result):
    """The interior angles BEF, EFD on the same side together equal two right angles: AB is parallel to CD.
    The angles AEF, BEF together equal two right angles (I.13), so AEF, BEF equal BEF, EFD; take BEF away:
    the alternate angles AEF, EFD are equal, and AB is parallel to CD (I.27)."""
    h = inputs[0]
    A, B, C, D, E, F = _pc_names(inputs[1:7])
    H = _pc_opposite(t, A, B, E, ", on the other side of the falling straight line")
    p = t.points
    i13 = t.step("I.13", [p[F], p[E], p[B], p[H]],
                 f"{F}{E} stands on the straight line {B}{H}: the angles {F}{E}{B}, {F}{E}{H} together equal two right angles")
    tr = t.step("ax.trans", [h, i13],
                f"the angles {B}{E}{F}, {E}{F}{D} and the angles {B}{E}{F}, {H}{E}{F} each equal two right angles, so they are equal")
    c = t.step("ax.cancel", [tr], f"take the common angle {B}{E}{F} away: the alternate angles {H}{E}{F}, {E}{F}{D} are equal")
    r = t.step("I.27", [c, p[H], p[B], p[C], p[D], p[E], p[F]],
               f"{E}{F} falls on {H}{B} and {C}{D} making the alternate angles {H}{E}{F}, {E}{F}{D} equal: {H}{B} is parallel to {C}{D}")
    return [_pc_restate(t, r, (A, B))]


@proof("I.28.ext")
def i28_ext(t, inputs, result):
    """The exterior angle GEB equals the interior and opposite angle EFD: AB is parallel to CD. GEB equals
    its vertical angle AEF (I.15), so the alternate angles AEF, EFD are equal, and AB is parallel to CD
    (I.27)."""
    h = inputs[0]
    A, B, C, D, E, F, G = _pc_names(inputs[1:8])
    H = _pc_opposite(t, A, B, E, ", on the other side of the falling straight line")
    p = t.points
    v = t.step("I.15", [p[G], p[F], p[B], p[H], p[E]],
               f"{G}{F} and {B}{H} cut one another at {E}: the vertical angles {G}{E}{B}, {F}{E}{H} are equal")
    tr = t.step("ax.trans", [h, v],
                f"the angle {G}{E}{B} equals both {E}{F}{D} and {H}{E}{F}: so the alternate angles {H}{E}{F}, {E}{F}{D} are equal")
    r = t.step("I.27", [tr, p[H], p[B], p[C], p[D], p[E], p[F]],
               f"{E}{F} falls on {H}{B} and {C}{D} making the alternate angles {H}{E}{F}, {E}{F}{D} equal: {H}{B} is parallel to {C}{D}")
    return [_pc_restate(t, r, (A, B))]


# ---------------------------------------------------------------- I.29 (one proof: the alternate angles, then the
# exterior and the interior angles from them; the three productions are its three conclusions, and a proof
# never cites its own proposition, so each writes the first part out)

def _pc_line_pts(t, par_value, near):
    """The points the parallel is written with that lie on the straight line through the points `near`."""
    m = t.coords
    a, b = near[0], near[1]
    return [x for x in par_value[1] + par_value[2]
            if x in near or P.collinear(m[a], m[b], m[x])]


def _pc_i29_alt(t, hp, A, B, C, D, E, F):
    """EF falls on the parallels AB, CD (A and D on opposite sides of EF): the alternate angles AEF, EFD are
    equal. If they were unequal, one would be greater. Were AEF greater, add BEF to each: AEF, BEF, which are
    two right angles (I.13), would be greater than BEF, EFD, and AB, CD produced would meet on the side of B
    and D (Post. 5); but parallels do not meet (Def. 23). Were EFD greater, the same on the side of A and C.
    So neither is greater: they are equal. B and C are taken beyond E and F where the figure's B or C is not
    there."""
    Bx = B if _pc_between(t, A, E, B) else _pc_beyond(t, A, E, ", on the other side of the falling straight line from " + A)
    Cx = C if (C != F and _pc_between(t, D, F, C)) else _pc_beyond(t, D, F, ", on the other side of the falling straight line from " + D)
    pv = P.one_fact(hp.value)
    ab = list(dict.fromkeys([A, Bx, E] + _pc_line_pts(t, pv, (A, E))))
    cd = list(dict.fromkeys([C, Cx, D, F] + _pc_line_pts(t, pv, (D, F))))
    m = t.coords
    G = _pc_fresh(t)
    nots = []
    for big, small, near, far_, say in ((ang(A, E, F), ang(E, F, D), Bx, D, (A + E + F, E + F + D)),
                                        (ang(E, F, D), ang(A, E, F), A, Cx, (E + F + D, A + E + F))):
        # the supposed figure: CD turned about F to meet AB on the side the argument draws it to
        u = _pc_unit(P.sub(m[near], m[E]))
        places, g = _pc_turned(t, ab, cd, E, F, u)
        fig = _pc_figure(places, [ab, cd], [(E, F)])

        def argue(sub, s_, args, near=near, far_=far_):
            p = sub.points
            if near == Bx:
                # the angle AEF greater than EFD: add BEF
                i13 = sub.step("I.13", [p[F], p[E], p[A], p[Bx]],
                               f"{F}{E} stands on {A}{Bx}: the angles {A}{E}{F}, {Bx}{E}{F} together equal two right angles")
                c = sub.step("ax.common", [p[Bx], p[E], p[F]], f"the angle {Bx}{E}{F} is common")
                s1 = sub.step("ax.add_unequal", [s_, c],
                              f"add the angle {Bx}{E}{F} to each: {A}{E}{F}, {Bx}{E}{F} would be greater than {Bx}{E}{F}, {E}{F}{D}")
                s2 = sub.step("ax.subst", [s1, i13],
                              f"{A}{E}{F}, {Bx}{E}{F} are two right angles: two right angles would be greater than {Bx}{E}{F}, {E}{F}{D}")
                X1, X2 = Bx, D
            else:
                # the angle EFD greater than AEF: add EFC
                i13 = sub.step("I.13", [p[E], p[F], p[D], p[Cx]],
                               f"{E}{F} stands on {D}{Cx}: the angles {E}{F}{D}, {E}{F}{Cx} together equal two right angles")
                c = sub.step("ax.common", [p[Cx], p[F], p[E]], f"the angle {E}{F}{Cx} is common")
                s1 = sub.step("ax.add_unequal", [s_, c],
                              f"add the angle {E}{F}{Cx} to each: {E}{F}{D}, {E}{F}{Cx} would be greater than {A}{E}{F}, {E}{F}{Cx}")
                s2 = sub.step("ax.subst", [s1, i13],
                              f"{E}{F}{D}, {E}{F}{Cx} are two right angles: two right angles would be greater than {A}{E}{F}, {E}{F}{Cx}")
                X1, X2 = A, Cx
            pm = sub.coords
            at = _pc_meet_at(pm[E], pm[X1], pm[F], pm[X2])
            w = sub.step("post.5", [s2, p[X1], p[X2], p[E], p[F]], "",
                         decision=(P.meets_options(E, X1, F, X2),
                                   f"where the straight lines {E}{X1} and {F}{X2}, which Postulate 5 says meet on the side of "
                                   f"{X1} and {X2}, meet: between {E} and {X1}, at {X1} or beyond it, and between {F} and {X2}, at {X2} or beyond it"))
            sub.steps[-1]["reason"] = (f"{E}{F} falls on {E}{X1} and {F}{X2} making the interior angles on the side of {X1} and {X2} "
                                       f"less than two right angles: produced, they would meet on that side, {w.value}")
            g_ = _pc_mark(sub, E, X1, F, X2, G, at, f"produce them and mark {G} where they would meet")
            pv_ = P.one_fact(args[0].value)
            ends = [p[x] for L in (pv_[1], pv_[2]) for x in L]
            sub.step("def.I.23", [args[0], g_] + ends,
                     f"{G} would be on both {pv_[1]} and {pv_[2]}, which are parallel and never meet: impossible")
        nots.append(t.suppose(gt([big], [small]), fig, [hp],
                              f"suppose the angle {say[0]} were greater than the angle {say[1]}", argue))
    return t.step("ax.trichotomy.eq", nots, f"the angle {A}{E}{F} is neither greater nor less than {E}{F}{D}: they are equal")


@proof("I.29.alt")
def i29_alt(t, inputs, result):
    A, B, C, D, E, F = _pc_names(inputs[1:7])
    return [_pc_i29_alt(t, inputs[0], A, B, C, D, E, F)]


@proof("I.29.ext")
def i29_ext(t, inputs, result):
    """The exterior angle GEB equals the interior and opposite angle EFD: the alternate angles AEF, EFD are
    equal (the first part), and AEF equals its vertical angle GEB (I.15)."""
    A, B, C, D, E, F, G = _pc_names(inputs[1:8])
    H = _pc_opposite(t, A, B, E, ", on the other side of the falling straight line")
    alt = _pc_i29_alt(t, inputs[0], H, B, C, D, E, F)
    p = t.points
    v = t.step("I.15", [p[G], p[F], p[B], p[H], p[E]],
               f"{G}{F} and {B}{H} cut one another at {E}: the vertical angles {G}{E}{B}, {F}{E}{H} are equal")
    return [t.step("ax.trans", [v, alt], f"the angle {H}{E}{F} equals both {G}{E}{B} and {E}{F}{D}: so {G}{E}{B} equals {E}{F}{D}")]


@proof("I.29.int")
def i29_int(t, inputs, result):
    """The interior angles BEF, EFD on the same side together equal two right angles: the alternate angles
    AEF, EFD are equal (the first part); add BEF to each, and AEF, BEF are two right angles (I.13)."""
    A, B, C, D, E, F = _pc_names(inputs[1:7])
    H = _pc_opposite(t, A, B, E, ", on the other side of the falling straight line")
    alt = _pc_i29_alt(t, inputs[0], H, B, C, D, E, F)
    p = t.points
    c = t.step("ax.common", [p[B], p[E], p[F]], f"the angle {B}{E}{F} is common")
    s = t.step("ax.add", [alt, c], f"add the angle {B}{E}{F} to each: {H}{E}{F}, {B}{E}{F} equal {B}{E}{F}, {E}{F}{D}",
               result=eq([ang(H, E, F), ang(B, E, F)], [ang(E, F, D), ang(B, E, F)]))
    i13 = t.step("I.13", [p[F], p[E], p[H], p[B]],
                 f"{F}{E} stands on {H}{B}: the angles {F}{E}{H}, {F}{E}{B} together equal two right angles")
    return [t.step("ax.trans", [s, i13], f"so the angles {B}{E}{F}, {E}{F}{D} together equal two right angles")]


# ---------------------------------------------------------------- I.30

def _pc_side_pt(t, L, X0, T1, T2, side_of, want_same, why):
    """A point of the straight line L (its two letters), other than X0 where L crosses the straight line
    T1T2, on the side of T1T2 where the point `side_of` is (want_same) or on the other side: one of L's
    letters where one lies there, else a point taken on L produced beyond X0."""
    m = t.coords
    for x in list(L) + _pc_known_on(t, L[0], L[1]):
        if x != X0 and not P.collinear(m[T1], m[T2], m[x]) and P.same_side(m[x], m[side_of], m[T1], m[T2]) == want_same:
            return x
    other = next(x for x in L if x != X0)
    return _pc_beyond(t, other, X0, why)


def _pc_restate(t, ref, letters_):
    """The parallel `ref`, written with two points P, Q of a straight line whose letters are `letters_`,
    restated with those letters (fig.par_on_line: the same straight line)."""
    f = P.one_fact(ref.value)
    m = t.coords
    on = lambda L: all(P.collinear(m[letters_[0]], m[letters_[1]], m[x]) for x in L)
    PQ, other = (f[1], f[2]) if on(f[1]) else (f[2], f[1])
    if set(PQ) == set(letters_):
        return ref
    p = t.points
    k = next((x for x in PQ if x in letters_), None)
    if k is not None:
        new = next(x for x in PQ if x != k)
        want = next(x for x in letters_ if x != k)
        return t.step("fig.par_on_line", [ref, p[k], p[new], p[want]],
                      f"{want} is on the straight line {k}{new}, so {k}{want} is parallel to {other}")
    a, b = letters_
    r1 = t.step("fig.par_on_line", [ref, p[PQ[0]], p[PQ[1]], p[a]],
                f"{a} is on the straight line {PQ}, so {PQ[0]}{a} is parallel to {other}")
    return t.step("fig.par_on_line", [r1, p[a], p[PQ[0]], p[b]],
                  f"{b} is on the straight line {PQ[0]}{a}, so {a}{b} is parallel to {other}")


@proof("I.30")
def i30(t, inputs, result):
    """Straight lines parallel to the same straight line are parallel to one another. Let a straight line fall
    on the three: the angles it makes with the parallels (I.29) give the alternate angles it makes with the
    two lines equal, and they are parallel (I.27). Euclid draws the common straight line between the other
    two; where it is not between them, the angles are carried through the line that is."""
    f, g = P.one_fact(inputs[0].value), P.one_fact(inputs[1].value)
    m = t.coords

    def same_line(L, M):
        return all(P.collinear(m[L[0]], m[L[1]], m[k]) for k in M)
    L1 = L0 = L2 = None
    for x, y in ((f[1], f[2]), (f[2], f[1])):
        for z, w in ((g[1], g[2]), (g[2], g[1])):
            if L1 is None and same_line(y, z) and not same_line(x, w):
                L1, L0, L2 = x, y, w
    # the outer lines' parallels to the common one, as given
    R = {"L1": inputs[0], "L2": inputs[1]}
    lines = {"L1": L1, "L0": L0, "L2": L2}
    # which line lies between the other two: by the signed distance from L1
    a, b = m[L1[0]], m[L1[1]]
    off = lambda L: P.cross(P.sub(b, a), P.sub(m[L[0]], a))
    d0, d2 = off(L0), off(L2)
    middle = "L1" if d0 * d2 < 0 else ("L0" if abs(d0) < abs(d2) else "L2")
    outer = [k for k in ("L1", "L0", "L2") if k != middle]
    # the falling straight line joins a letter of each outer line, the pair farthest from the other letters;
    # it meets the middle line between them
    def cost(uw):
        """Points to be taken on the far side of the falling line uw (fewer is better), then the nearest
        letter's distance from it (farther is better)."""
        u, w = uw
        cr = {outer[0]: u, outer[1]: w}
        far = "L1" if middle == "L0" else next(k for k in outer if k != "L0")
        a_ = next(k for k in lines[far] if k != cr[far])
        need = [k for k in ("L1", "L0", "L2") if k != far]
        miss = sum(1 for k in need if not any(x != cr.get(k) and P.opposite_sides(m[x], m[a_], m[u], m[w]) for x in lines[k]))
        gap = min(P.gap_deg(P._off_line(m[u], m[w], m[c]), t.scale) for c in L1 + L0 + L2 if c not in uw)
        return (gap < 3, miss, -gap)
    u, w = min(((u, w) for u in lines[outer[0]] for w in lines[outer[1]]), key=cost)
    p = t.points
    if not t.drawn(u, w):
        t.step("g.join", [p[u], p[w]], f"join {u}{w}, a straight line falling on the three")
    V = lines[middle]
    c = _pc_meets(t, u, w, V[0], V[1], _pc_fresh(t), f"mark where {u}{w} meets {V}").value["pt"]
    X = {outer[0]: u, outer[1]: w, middle: c}
    why = lambda k: f", on the other side of {u}{w} from {k}"
    if middle == "L0":
        # Euclid's figure: the common line between. a1 on L1; a0, a2 on L0, L2 on the other side of the falling line
        x1, x0, x2 = X["L1"], X["L0"], X["L2"]
        a1 = next(k for k in L1 if k != x1)
        a0 = _pc_side_pt(t, L0, x0, u, w, a1, False, why(a1))
        a2 = _pc_side_pt(t, L2, x2, u, w, a1, False, why(a1))
        s1 = t.step("I.29.alt", [R["L1"], p[a1], p[x1], p[x0], p[a0], p[x1], p[x0]],
                    f"{x1}{x0} falls on the parallels {L1}, {L0}: the alternate angles {a1}{x1}{x0}, {x1}{x0}{a0} are equal")
        s2 = t.step("I.29.ext", [R["L2"], p[x0], p[a0], p[x2], p[a2], p[x0], p[x2], p[x1]],
                    f"{x0}{x2} falls on the parallels {L0}, {L2}: the exterior angle {x1}{x0}{a0} equals the interior "
                    f"and opposite angle {x0}{x2}{a2}")
        e = t.step("ax.trans", [s1, s2], f"so the angle {a1}{x1}{x0} equals the angle {x0}{x2}{a2}")
        q1 = t.step("fig.same_angle", [p[x0], p[x1], p[a1], p[x2]],
                    f"{x2} is on {x1}{x0}: the angle {a1}{x1}{x0} is the angle {a1}{x1}{x2}")
        e = t.step("ax.trans", [q1, e], f"so the angle {a1}{x1}{x2} equals the angle {x0}{x2}{a2}")
        q2 = t.step("fig.same_angle", [p[x0], p[x2], p[a2], p[x1]],
                    f"{x1} is on {x2}{x0}: the angle {x0}{x2}{a2} is the angle {x1}{x2}{a2}")
        e = t.step("ax.trans", [e, q2], f"so the alternate angles {a1}{x1}{x2}, {x1}{x2}{a2} are equal")
        F_, N_ = "L1", "L2"
        xf, xn, af, an = x1, x2, a1, a2
    else:
        # the common line outside: the falling line meets the far line at xf, the middle one at xn, the common
        # one at x0, xn between xf and x0. af on the far line; an, b0 on the other side of the falling line
        F_, N_ = ("L2", "L1") if middle == "L1" else ("L1", "L2")
        xf, xn, x0 = X[F_], X[N_], X["L0"]
        af = next(k for k in lines[F_] if k != xf)
        an = _pc_side_pt(t, lines[N_], xn, u, w, af, False, why(af))
        b0 = _pc_side_pt(t, L0, x0, u, w, af, False, why(af))
        s1 = t.step("I.29.alt", [R[F_], p[af], p[xf], p[x0], p[b0], p[xf], p[x0]],
                    f"{xf}{x0} falls on the parallels {lines[F_]}, {L0}: the alternate angles {af}{xf}{x0}, {xf}{x0}{b0} are equal")
        s2 = t.step("I.29.ext", [R[N_], p[xn], p[an], p[x0], p[b0], p[xn], p[x0], p[xf]],
                    f"{xn}{x0} falls on the parallels {lines[N_]}, {L0}: the exterior angle {xf}{xn}{an} equals the "
                    f"interior and opposite angle {xn}{x0}{b0}")
        q0 = t.step("fig.same_angle", [p[xf], p[x0], p[b0], p[xn]],
                    f"{xn} is on {x0}{xf}: the angle {xf}{x0}{b0} is the angle {xn}{x0}{b0}")
        e = t.step("ax.trans", [s1, q0], f"so the angle {af}{xf}{x0} equals the angle {xn}{x0}{b0}")
        e = t.step("ax.trans", [e, s2], f"which equals {xf}{xn}{an}: so the angle {af}{xf}{x0} equals the angle {xf}{xn}{an}")
        q1 = t.step("fig.same_angle", [p[x0], p[xf], p[af], p[xn]],
                    f"{xn} is on {xf}{x0}: the angle {af}{xf}{x0} is the angle {af}{xf}{xn}")
        e = t.step("ax.trans", [q1, e], f"so the alternate angles {af}{xf}{xn}, {xf}{xn}{an} are equal")
    r = t.step("I.27", [e, p[af], p[xf], p[xn], p[an], p[xf], p[xn]],
               f"{xf}{xn} falls on {af}{xf} and {xn}{an} making the alternate angles equal: they are parallel")
    # the parallel written with the two lines' own letters
    return [_pc_restate(t, _pc_restate(t, r, lines[N_]), lines[F_])]


# ---------------------------------------------------------------- I.31

@proof("c.I31.line")
def c_i31_line(t, inputs, result):
    """Through the point P to draw a straight line parallel to AB. Take a point D of AB (A or B), join PD, and
    on PD at P construct the angle DPE equal to PDX (X the other end), on the other side of PD from X (I.23);
    the straight line EP, drawn as far as the point named, is parallel to AB, since PD falling on it and AB
    makes the alternate angles EPD, PDX equal (I.27). Euclid takes D anywhere on the line: the end is the one
    whose arm is not already drawn in the figure, so that the line through P and E is drawn by this proof."""
    Pp, A, B = _pc_names(inputs)
    N = result["pt"]
    n_at = tuple(result["at"])
    p = t.points
    E = _pc_fresh(t, avoid=(N,))
    m = t.coords
    choice = None
    for D, X in ((A, B), (B, A)):
        vals = [p[Pp].value, p[D].value, p[X].value, p[D].value, p[Pp].value]
        at0 = P.WANT["c.I23"](vals, E)[0]
        u = P.sub(at0, m[Pp])
        cands = [(m[Pp][0] + k * u[0], m[Pp][1] + k * u[1]) for k in (1, 1.5, 0.7, 2, 0.5, 3, 4, 6)]
        # the arm's point is free on it: apart from the figure and from the point to be named, and with the
        # straight line from P to it not drawn already
        ok = lambda c: (not P._covered(dict(m, **{E: c}), [o[:3] for o in t.objs], Pp, E)
                        and P.place_of(c, dict(m, **{N: n_at})) is None)
        good = [c for c in cands if ok(c) and _pc_place(t, c, (m[Pp], at0)) and P.dist(c, n_at) > 0.2 * t.scale]
        if good or any(ok(c) for c in cands):
            choice = (D, X, good[0] if good else next(c for c in cands if ok(c)))
            break
    assert choice is not None, "the parallel through the point is drawn already along a line the trace does not know"
    D, X, at = choice
    if not t.drawn(Pp, D):
        t.step("g.join", [p[Pp], p[D]], f"join {Pp}{D}")
    e = t.tool("c.I23", [p[Pp], p[D], p[X], p[D], p[Pp]], E,
               f"on the straight line {Pp}{D}, at its point {Pp}, construct the angle {D}{Pp}{E} equal to the angle "
               f"{Pp}{D}{X}, on the other side of {Pp}{D} from {X}", at=at)
    fe = pick(e, eq([ang(E, Pp, D)], [ang(X, D, Pp)]))
    if P.between(m[Pp], n_at, m[E]):
        line = t.step("g.join", [e, p[Pp]], f"join {E}{Pp}")
        n = t.step("g.point", [line, e, p[Pp]], f"take the point {N} on {E}{Pp}",
                   result={"pt": N, "at": list(n_at)})
    else:
        if not t.drawn(E, Pp):
            t.step("g.join", [e, p[Pp]], f"join {E}{Pp}")
        far, near = (e, p[Pp]) if P.between(m[E], m[Pp], n_at) else (p[Pp], e)
        line = t.produce(far, near, f"produce {far.value['pt']}{near.value['pt']} beyond {near.value['pt']}")
        n = t.step("g.point", [line, far, near], f"take the point {N} on {far.value['pt']}{near.value['pt']} produced",
                   result={"pt": N, "at": list(n_at)})
    r = t.step("I.27", [fe, e, n, p[D], p[X], p[Pp], p[D]],
               f"{Pp}{D} falls on {E}{N} and {A}{B} making the alternate angles {E}{Pp}{D}, {Pp}{D}{X} equal: "
               f"{E}{N} is parallel to {A}{B}")
    return [t.step("fig.par_on_line", [r, n, e, p[Pp]], f"{Pp} is on {E}{N}, so {Pp}{N} is parallel to {A}{B}")]


# ---------------------------------------------------------------- I.32 (one proof: the exterior angle, then the
# three angles; the second conclusion is not cited from the first, since a proof never cites its own
# proposition, so both write the first part out)

def _pc_i32_ext(t, A, B, C, D):
    """BC produced to D: the exterior angle ACD equals the angles CAB, ABC. Through C draw CE parallel to AB
    (I.31): AC falling on the parallels makes the alternate angles BAC, ACE equal, and BD falling on them makes
    the exterior angle ECD equal to the interior and opposite ABC (I.29); and ACD is ACE, ECD together."""
    p = t.points
    E = _pc_fresh(t)
    at0 = P.WANT["c.I31.line"]([p[C].value, p[B].value, p[A].value], E)[0]
    # the point naming the parallel is free on it, on the side of BD where A is: taken apart from the figure
    u = P.sub(at0, t.coords[C])
    at = next((x for x in ((t.coords[C][0] + k * u[0], t.coords[C][1] + k * u[1]) for k in (1, 1.5, 0.7, 2, 0.5, 2.5, 0.35))
               if _pc_place(t, x, (t.coords[C], at0))), at0)
    e = t.tool("c.I31.line", [p[C], p[B], p[A]], E, f"through {C} draw {C}{E} parallel to {B}{A}", at=at)
    pe = pick(e, _par(C + E, B + A))
    s1 = t.step("I.29.alt", [pe, p[B], p[A], p[C], e, p[A], p[C]],
                f"{A}{C} falls on the parallels {A}{B}, {C}{E}: the alternate angles {B}{A}{C}, {A}{C}{E} are equal")
    s2 = t.step("I.29.ext", [pe, p[C], e, p[B], p[A], p[C], p[B], p[D]],
                f"{B}{D} falls on the parallels {C}{E}, {A}{B}: the exterior angle {E}{C}{D} equals the interior and "
                f"opposite angle {A}{B}{C}")
    s = t.step("ax.add", [s1, s2], f"so the angles {A}{C}{E}, {E}{C}{D} together equal {B}{A}{C}, {A}{B}{C}",
               result=eq([ang(A, C, E), ang(D, C, E)], [ang(B, A, C), ang(A, B, C)]))
    w = t.step("fig.ang_sum", [p[A], p[C], p[D], e], f"{C}{E} lies within the angle {A}{C}{D}: it is {A}{C}{E}, {E}{C}{D} together")
    return t.step("ax.trans", [w, s], f"so the exterior angle {A}{C}{D} equals the two interior and opposite angles {C}{A}{B}, {A}{B}{C}")


@proof("I.32.ext")
def i32_ext(t, inputs, result):
    return [_pc_i32_ext(t, *_pc_names(inputs))]


@proof("I.32.sum")
def i32_sum(t, inputs, result):
    """The three angles of the triangle ABC together equal two right angles: produce BC to D; the exterior
    angle ACD equals CAB, ABC (the first part); add ACB to each: ACD, ACB, which are two right angles (I.13),
    equal the three angles."""
    A, B, C = _pc_names(inputs)
    D = _pc_beyond(t, B, C, "")
    ext = _pc_i32_ext(t, A, B, C, D)
    p = t.points
    c = t.step("ax.common", [p[A], p[C], p[B]], f"the angle {A}{C}{B} is common")
    s = t.step("ax.add", [ext, c], f"add the angle {A}{C}{B} to each: {A}{C}{D}, {A}{C}{B} equal the three angles {C}{A}{B}, {A}{B}{C}, {B}{C}{A}",
               result=eq([ang(A, C, D), ang(A, C, B)], [ang(B, A, C), ang(A, B, C), ang(A, C, B)]))
    i13 = t.step("I.13", [p[A], p[C], p[B], p[D]],
                 f"{A}{C} stands on {B}{D}: the angles {A}{C}{B}, {A}{C}{D} together equal two right angles")
    return [t.step("ax.trans", [s, i13], f"so the three angles {C}{A}{B}, {A}{B}{C}, {B}{C}{A} together equal two right angles")]


# ---------------------------------------------------------------- I.33

@proof("I.33")
def i33(t, inputs, result):
    """AB and CD equal and parallel, AC and BD joining them towards the same parts: AC and BD are equal and
    parallel. Join BC: it falls on the parallels, so the alternate angles ABC, BCD are equal (I.29); AB equals
    CD and BC is common, so the base AC equals BD and the angle ACB equals CBD (I.4); and BC falling on AC, BD
    makes those alternate angles equal, so AC is parallel to BD (I.27)."""
    he, hp = inputs[0], inputs[1]
    A, B, C, D = _pc_names(inputs[2:6])
    p = t.points
    for x, y in ((A, C), (B, D), (B, C)):
        if not t.drawn(x, y):
            t.step("g.join", [p[x], p[y]], f"join {x}{y}")
    alt = t.step("I.29.alt", [hp, p[A], p[B], p[C], p[D], p[B], p[C]],
                 f"{B}{C} falls on the parallels {A}{B}, {C}{D}: the alternate angles {A}{B}{C}, {B}{C}{D} are equal")
    cm = t.step("ax.common", [p[B], p[C]], f"{B}{C} is common to the triangles {A}{B}{C}, {D}{C}{B}")
    i4 = t.step("I.4", [he, cm, alt],
                f"{A}{B}, {B}{C} equal {D}{C}, {C}{B} and the angles they contain are equal: the base {A}{C} equals "
                f"{D}{B}, and the remaining angles equal the remaining angles")
    base = pick(i4, eq([seg(A, C)], [seg(B, D)]))
    a2 = pick(i4, eq([ang(A, C, B)], [ang(C, B, D)]))
    pr = t.step("I.27", [a2, p[A], p[C], p[B], p[D], p[C], p[B]],
                f"{B}{C} falls on {A}{C} and {B}{D} making the alternate angles {A}{C}{B}, {C}{B}{D} equal: {A}{C} is parallel to {B}{D}")
    return [base, pr]


# ---------------------------------------------------------------- I.34

@proof("I.34")
def i34(t, inputs, result):
    """In the parallelogram ABCD the opposite sides and angles are equal and each diameter bisects it. Join
    AC: falling on the parallels AB, CD and AD, BC it makes the alternate angles BAC, ACD and DAC, ACB equal
    (I.29); the triangles ABC, CDA have two angles equal to two angles and the side AC between them common, so
    AB equals CD, BC equals DA and the angle ABC equals CDA (I.26); the angles at A and C are the equal angles
    added together. Then the triangles ABC, CDA have two sides and the angle between them equal, so they are
    equal (I.4): AC bisects the parallelogram, and BD likewise, by the angles at A and C."""
    f = P.one_fact(inputs[0].value)
    A, B, C, D = f[1]
    p = t.points
    if not t.drawn(A, C):
        t.step("g.join", [p[A], p[C]], f"join the diameter {A}{C}")
    p1 = t.step("def.parallelogram", [inputs[0]], f"{A}{B}{C}{D} is a parallelogram: {A}{B} is parallel to {C}{D}",
                result=_par(A + B, C + D))
    p2 = t.step("def.parallelogram", [inputs[0]], f"and {A}{D} is parallel to {B}{C}", result=_par(A + D, B + C))
    a1 = t.step("I.29.alt", [p1, p[B], p[A], p[C], p[D], p[A], p[C]],
                f"{A}{C} falls on the parallels {A}{B}, {C}{D}: the alternate angles {B}{A}{C}, {A}{C}{D} are equal")
    a2 = t.step("I.29.alt", [p2, p[D], p[A], p[C], p[B], p[A], p[C]],
                f"{A}{C} falls on the parallels {A}{D}, {B}{C}: the alternate angles {D}{A}{C}, {A}{C}{B} are equal")
    cm = t.step("ax.common", [p[A], p[C]], f"{A}{C} is common to the triangles {A}{B}{C}, {C}{D}{A}")
    i26 = t.step("I.26.asa", [a1, a2, cm, p[A], p[B], p[C], p[C], p[D], p[A]],
                 f"the triangles {A}{B}{C}, {C}{D}{A} have the angles at {A} and {C} equal each to each and the side {A}{C} "
                 f"between them common: the remaining sides and the remaining angle are equal")
    sAB = pick(i26, eq([seg(A, B)], [seg(C, D)]))
    sBC = pick(i26, eq([seg(B, C)], [seg(A, D)]))
    aB = pick(i26, eq([ang(A, B, C)], [ang(C, D, A)]))
    s = t.step("ax.add", [a1, a2], f"add: the angles {B}{A}{C}, {C}{A}{D} equal {A}{C}{D}, {B}{C}{A}",
               result=eq([ang(B, A, C), ang(C, A, D)], [ang(A, C, D), ang(B, C, A)]))
    w1 = t.step("fig.ang_sum", [p[B], p[A], p[D], p[C]], f"{A}{C} lies within the angle {B}{A}{D}: it is {B}{A}{C}, {C}{A}{D} together")
    w2 = t.step("fig.ang_sum", [p[B], p[C], p[D], p[A]], f"{C}{A} lies within the angle {B}{C}{D}: it is {B}{C}{A}, {A}{C}{D} together")
    e = t.step("ax.trans", [w1, s], f"so the whole angle {D}{A}{B} equals {A}{C}{D}, {B}{C}{A} together")
    aA = t.step("ax.trans", [e, w2], f"which is the whole angle {B}{C}{D}: so the angle {D}{A}{B} equals {B}{C}{D}")
    i4 = t.step("I.4", [sAB, sBC, aB],
                f"{A}{B}, {B}{C} equal {C}{D}, {D}{A} and contain equal angles: the triangle {A}{B}{C} equals {C}{D}{A}")
    t1 = pick(i4, eq([tri(A, B, C)], [tri(A, C, D)]))
    if not t.drawn(B, D):
        t.step("g.join", [p[B], p[D]], f"join the other diameter {B}{D}")
    i4b = t.step("I.4", [sAB, sBC, aA],
                 f"{B}{A}, {A}{D} equal {D}{C}, {C}{B} and contain equal angles: the triangle {A}{B}{D} equals {C}{D}{B}")
    t2 = pick(i4b, eq([tri(A, B, D)], [tri(B, C, D)]))
    return [sAB, sBC, aA, aB, t1, t2]
