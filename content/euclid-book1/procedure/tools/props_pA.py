# The proofs of I.2, I.3, I.5-I.15 (Euclid's, in Heath's translation), written beneath every step that cites
# one (tools/props.py). This file runs in props.py's namespace: proof, P, Ref, fresh, byfact, pick, pt_of and
# the term helpers eq, gt, seg, ang, tri.
import math as _pa_m
import trace as _pa_trace
from trace import pt as _pa_pt


# ---------------------------------------------------------------- helpers

def _pa_names_of(t, k, avoid=()):
    """k letters that name no point of the trace, nor any in `avoid`, nor the point of any construction
    whose proof is being written (named by the step that cites it, it is not in the figure yet)."""
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(t.givens) | set(avoid) | {n for n, _ in t.__dict__.get("_pending", [])}
    out = _pa_trace.fresh(t, k, avoid=used, prefer="WZTVUNSLMYXQKHPGFEOJDCBA")
    return out if k > 1 else out[0]


def _pa_clear(t, at, others=()):
    """The place `at` is apart from every point of the figure, from the point of every construction whose
    proof is being written and from `others` by the margin, measured as every reading is (P.gap_deg at the
    figure's scale)."""
    for q in list(t.coords.values()) + [at_ for _, at_ in t.__dict__.get("_pending", [])] + list(others):
        # a supposition's figure is not read (note 51): there only one name, one place holds
        if (P.dist(at, q) < 1e-4 * t.scale) if t.scope else P.within_margin(P.gap_deg(P.dist(at, q), t.scale)):
            return False
    return True


def _pa_unit(p, q):
    d = P.sub(q, p)
    n = _pa_m.hypot(*d)
    return (d[0] / n, d[1] / n)


def _pa_along(p, u, k):
    return (p[0] + k * u[0], p[1] + k * u[1])


def _pa_obj_names(o):
    v = o.value
    return list(v.get("seg") or v.get("ray") or v.get("circle"))


def _pa_drawn(t, X, Y, at):
    """A drawn straight line of the line XY on which the place `at` lies, drawing only what is needed: one
    already drawn there; else XY joined, when `at` lies between X and Y; else the drawn straight line of
    that line nearest to `at` produced beyond its end towards it (XY joined first if none is drawn)."""
    m = t.coords
    o = t.on_drawn(X, Y, at)
    if o is not None:
        return o
    if P.between(m[X], at, m[Y]):
        return t.step("g.join", [t.points[X], t.points[Y]], f"join {X}{Y}")
    best = None
    for kind, a, b, _ in t.objs:
        if kind != "seg" or not (P.collinear(m[X], m[Y], m[a]) and P.collinear(m[X], m[Y], m[b])):
            continue
        for u, w in ((a, b), (b, a)):
            if P.on_ray(at, m[u], m[w]) and not P.between(m[u], at, m[w]):
                if best is None or P.dist(m[w], at) < P.dist(m[best[1]], at):
                    best = (u, w)
    if best is None:
        best = (X, Y) if P.on_ray(at, m[X], m[Y]) else (Y, X)
    u, w = best
    return t.produce(t.points[u], t.points[w], f"produce {u}{w} beyond {w}")


def _pa_covered(t, p, q):
    """Whether the straight line from the place p to the place q lies within one drawn straight line."""
    m = t.coords
    for kind, a, b, _ in t.objs:
        x, y = m[a], m[b]
        if not (P.collinear(x, y, p) and P.collinear(x, y, q)):
            continue
        inside = (lambda z: P.same_place(z, x) or P.same_place(z, y) or P.between(x, z, y)) if kind == "seg" else \
            (lambda z: P.same_place(z, x) or P.on_ray(z, x, y))
        if inside(p) and inside(q):
            return True
    return False


def _pa_join(t, X, Y):
    """The straight line XY, joined unless it is drawn already."""
    if t.drawn(X, Y):
        return None
    return t.step("g.join", [t.points[X], t.points[Y]], f"join {X}{Y}")


def _pa_mark(t, o1, o2, name, at, reason):
    ns = list(dict.fromkeys(_pa_obj_names(o1) + _pa_obj_names(o2)))
    return t.step("g.mark", [o1, o2] + [t.points[n] for n in ns], reason, result=_pa_pt(name, *at))


def _pa_take(t, o, name, at, reason):
    return t.step("g.point", [o] + [t.points[n] for n in _pa_obj_names(o)], reason, result=_pa_pt(name, *at))


def _pa_part(ref, fact):
    """The conclusion `fact` of a step or a cited proposition."""
    return pick(ref, fact)


def _pa_first_fit(t, cands, places, others=()):
    """The first candidate k whose places (a function of k, a list of places) are each apart from the figure,
    from `others` and from one another."""
    for k in cands:
        ps = places(k)
        if all(_pa_clear(t, p, [q for q in ps if q is not p] + list(others)) for p in ps):
            return k, ps
    raise AssertionError("no place for the construction apart from the figure")


def _pa_construction(*rules):
    """Register the proof of a construction: while it is written, the name its point will take is kept
    from every point its steps make (`_pa_names_of`)."""
    def deco(fn):
        def run(t, inputs, result):
            pend = t.__dict__.setdefault("_pending", [])
            pend.append((result["pt"], tuple(result["at"])))
            try:
                return fn(t, inputs, result)
            finally:
                pend.pop()
        return proof(*rules)(run)
    return deco


# ---------------------------------------------------------------- I.2

@_pa_construction("c.I2")
def c_i2(t, inputs, result):
    a, b, c = inputs
    A, B, C, N = a.value["pt"], b.value["pt"], c.value["pt"], result["pt"]
    _pa_join(t, A, B)
    D = _pa_names_of(t, 1, [N])
    d = t.tool("c.I1", [a, b], D, f"on {A}{B} construct the equilateral triangle {D}{A}{B}")
    rA = t.produce(d, a, f"produce {D}{A} beyond {A}")
    rB = t.produce(d, b, f"produce {D}{B} beyond {B}")
    cB = t.step("g.circle", [b, c], f"with centre {B} and distance {B}{C} describe a circle")
    G = _pa_names_of(t, 1, [N])
    m = t.coords
    at_g = _pa_along(m[B], _pa_unit(m[D], m[B]), P.dist(m[B], m[C]))
    g = _pa_mark(t, cB, rB, G, at_g, f"mark {G}, where the circle cuts {D}{B} produced")
    cD = t.step("g.circle", [d, g], f"with centre {D} and distance {D}{G} describe a circle")
    n = _pa_mark(t, cD, rA, N, result["at"], f"mark {N}, where that circle cuts {D}{A} produced")
    r1 = t.step("def.circle", [cB, b, c, g], f"{B} is the centre of the circle through {C} and {G}: {B}{C} equals {B}{G}")
    r2 = t.step("def.circle", [cD, d, g, n], f"{D} is the centre of the circle through {G} and {N}: {D}{G} equals {D}{N}")
    s1 = t.step("fig.seg_sum", [d, a, n], f"{A} is on {D}{N}: {D}{N} is {D}{A} and {A}{N} together")
    s2 = t.step("fig.seg_sum", [d, b, g], f"{B} is on {D}{G}: {D}{G} is {D}{B} and {B}{G} together")
    e1 = t.step("ax.trans", [_pa_part(d, eq([seg(A, D)], [seg(A, B)])), _pa_part(d, eq([seg(B, D)], [seg(A, B)]))],
                f"{D}{A} and {D}{B} both equal {A}{B}, so {D}{A} equals {D}{B}")
    t1 = t.step("ax.trans", [s1, r2], f"so {D}{A} and {A}{N} together equal {D}{G}")
    t2 = t.step("ax.trans", [t1, s2], f"and so equal {D}{B} and {B}{G} together")
    t3 = t.step("ax.subtract", [t2, e1], f"take the equals {D}{A}, {D}{B} away: the remainder {A}{N} equals the remainder {B}{G}")
    t4 = t.step("ax.trans", [t3, r1], f"{A}{N} and {B}{C} both equal {B}{G}: {A}{N} equals {B}{C}")
    return [t4]


# ---------------------------------------------------------------- I.3

def _pa_cut_off(t, b, c, d, line, name, at):
    """From the point B, on the drawn straight line `line`, cut off B`name` equal to CD (I.3): place at B a
    straight line equal to CD (I.2), unless CD already has its end at B, and describe the circle with centre
    B through its other end; it cuts the line at the place `at`."""
    B, C, D = b.value["pt"], c.value["pt"], d.value["pt"]
    if B in (C, D):
        o = d if B == C else c
        O = o.value["pt"]
        circ = t.step("g.circle", [b, o], f"{B}{O} already has its end at {B}: with centre {B} and distance {B}{O} describe a circle")
        x = _pa_mark(t, circ, line, name, at, f"mark {name}, where the circle cuts the straight line")
        return t.step("def.circle", [circ, b, o, x], f"{B} is the centre of the circle through {O} and {name}: {B}{name} equals {C}{D}")
    E = _pa_names_of(t, 1, [name])
    e = t.tool("c.I2", [b, c, d], E, f"at the point {B} place the straight line {B}{E} equal to {C}{D}")
    circ = t.step("g.circle", [b, e], f"with centre {B} and distance {B}{E} describe a circle")
    x = _pa_mark(t, circ, line, name, at, f"mark {name}, where the circle cuts the straight line")
    r = t.step("def.circle", [circ, b, e, x], f"{B} is the centre of the circle through {E} and {name}: {B}{name} equals {B}{E}")
    return t.step("ax.trans", [r, _pa_part(e, eq([seg(B, E)], [seg(C, D)]))], f"{B}{name} and {C}{D} both equal {B}{E}: {B}{name} equals {C}{D}")


@_pa_construction("c.I3")
def c_i3(t, inputs, result):
    ray, a, b, c, d = inputs
    return [_pa_cut_off(t, b, c, d, ray, result["pt"], result["at"])]


@_pa_construction("c.I3.on")
def c_i3_on(t, inputs, result):
    a, b, c, d, _f = inputs
    line = _pa_drawn(t, b.value["pt"], a.value["pt"], tuple(result["at"]))
    return [_pa_cut_off(t, b, c, d, line, result["pt"], result["at"])]


# ---------------------------------------------------------------- I.5

def _pa_i5_parts(f):
    x, y = P._match_sides(f)
    A = (set(P.letters(x)) & set(P.letters(y))).pop()
    return A, P.letters(x).replace(A, ""), P.letters(y).replace(A, "")


def _pa_i5_core(t, fref, A, B, C, avoid=()):
    """Euclid's construction and first two applications of I.4 in I.5, on the triangle ABC with AB equal to
    AC: returns (F, G, the refs of the angles ABG = ACF, and FBC = GCB, FCB = GBC as I.4 gave them)."""
    m = t.coords
    uB, uC = _pa_unit(m[A], m[B]), _pa_unit(m[A], m[C])
    ab, ac = P.dist(m[A], m[B]), P.dist(m[A], m[C])
    bf = lambda k: k * ab + max(0.0, ac - ab)
    # BF long enough that AF is longer than AC in a supposed figure too, where AB and AC need not be drawn
    # equal; G where the circle with centre A through F cuts AC produced
    k, (fat, gat) = _pa_first_fit(t, [0.5, 0.4, 0.65, 0.3, 0.8, 0.45, 0.55, 1.0, 0.25],
                               lambda k: [_pa_along(m[B], uB, bf(k)), _pa_along(m[A], uC, P.dist(m[A], _pa_along(m[B], uB, bf(k))))], avoid)
    F, G = _pa_names_of(t, 2)
    oF = _pa_drawn(t, A, B, fat)
    f = _pa_take(t, oF, F, fat, f"take any point {F} on {A}{B} produced beyond {B}")
    oG = _pa_drawn(t, A, C, gat)
    circ = t.step("g.circle", [t.points[A], f], f"from {A}{C} produced cut off {A}{G} equal to {A}{F} (I.3): with centre {A} and distance {A}{F} describe a circle")
    g = _pa_mark(t, circ, oG, G, gat, f"mark {G}, where the circle cuts {A}{C} produced")
    eFG = t.step("def.circle", [circ, t.points[A], f, g], f"{A} is the centre of the circle through {F} and {G}: {A}{F} equals {A}{G}")
    _pa_join(t, F, C)
    _pa_join(t, G, B)
    p = t.points
    a1 = t.step("fig.same_angle", [p[B], p[A], p[C], f], f"{F} is on {A}{B}, so the angle {F}{A}{C} is the angle {B}{A}{C}")
    a2 = t.step("fig.same_angle", [p[C], p[A], p[B], g], f"{G} is on {A}{C}, so the angle {G}{A}{B} is the angle {C}{A}{B}")
    a3 = t.step("ax.trans", [a1, a2], f"the angle {F}{A}{C} is the angle {G}{A}{B}, common to the triangles {A}{F}{C} and {A}{G}{B}")
    k1 = t.step("I.4", [eFG, fref, a3],
                f"{F}{A}, {A}{C} equal {G}{A}, {A}{B} and contain the common angle at {A}: the base {F}{C} equals {G}{B}, and the remaining angles are equal")
    s1 = t.step("fig.seg_sum", [p[A], p[B], f], f"{B} is on {A}{F}: {A}{F} is {A}{B} and {B}{F} together")
    s2 = t.step("fig.seg_sum", [p[A], p[C], g], f"{C} is on {A}{G}: {A}{G} is {A}{C} and {C}{G} together")
    b1 = t.step("ax.trans", [s1, eFG], f"so {A}{B} and {B}{F} together equal {A}{G}")
    b2 = t.step("ax.trans", [b1, s2], f"and so equal {A}{C} and {C}{G} together")
    b3 = t.step("ax.subtract", [b2, fref], f"take the equals {A}{B}, {A}{C} away: the remainder {B}{F} equals the remainder {C}{G}")
    c1 = t.step("fig.same_angle", [p[A], f, p[C], p[B]], f"{B} is on {F}{A}, so the angle {B}{F}{C} is the angle {A}{F}{C}")
    c2 = t.step("fig.same_angle", [p[A], g, p[B], p[C]], f"{C} is on {G}{A}, so the angle {C}{G}{B} is the angle {A}{G}{B}")
    c3 = t.step("ax.trans", [c1, _pa_part(k1, eq([ang(A, F, C)], [ang(A, G, B)]))], f"so the angle {B}{F}{C} equals the angle {A}{G}{B}")
    c4 = t.step("ax.trans", [c3, c2], f"and so equals the angle {C}{G}{B}")
    k2 = t.step("I.4", [b3, _pa_part(k1, eq([seg(F, C)], [seg(G, B)])), c4],
                f"{B}{F}, {F}{C} equal {C}{G}, {G}{B} and contain equal angles: the triangles {B}{F}{C} and {C}{G}{B} are equal, and their remaining angles")
    return F, G, k1, k2


@proof("I.5")
def i5(t, inputs, result):
    fref = inputs[0]
    A, B, C = _pa_i5_parts(P.one_fact(fref.value))
    F, G, k1, k2 = _pa_i5_core(t, fref, A, B, C)
    p = t.points
    d1 = t.step("fig.ang_sum", [p[A], p[B], p[G], p[C]], f"{B}{C} lies inside the angle {A}{B}{G}: that angle is {A}{B}{C} and {C}{B}{G} together")
    d2 = t.step("fig.ang_sum", [p[A], p[C], p[F], p[B]], f"{C}{B} lies inside the angle {A}{C}{F}: that angle is {A}{C}{B} and {B}{C}{F} together")
    e1 = t.step("ax.trans", [d1, _pa_part(k1, eq([ang(A, C, F)], [ang(A, B, G)]))], f"the whole angle {A}{B}{G} was proved equal to the whole angle {A}{C}{F}")
    e2 = t.step("ax.trans", [e1, d2], f"so {A}{B}{C} and {C}{B}{G} together equal {A}{C}{B} and {B}{C}{F} together")
    e3 = t.step("ax.subtract", [e2, _pa_part(k2, eq([ang(F, C, B)], [ang(G, B, C)]))],
                f"take away the equal parts {C}{B}{G}, {B}{C}{F}: the remaining angle {A}{B}{C} equals the remaining angle {A}{C}{B}")
    return [e3]


@proof("I.5.under")
def i5_under(t, inputs, result):
    fref, d, e = inputs[:3]
    A, B, C = _pa_i5_parts(P.one_fact(fref.value))
    m = t.coords
    D, E = d.value["pt"], e.value["pt"]
    if not P.between(m[A], m[B], m[D]):
        D, E = E, D
    F, G, k1, k2 = _pa_i5_core(t, fref, A, B, C)
    p = t.points
    u1 = t.step("fig.same_angle", [p[F], p[B], p[C], p[D]], f"{D} is on {B}{F}, so the angle {C}{B}{D} is the angle {C}{B}{F}")
    u2 = t.step("fig.same_angle", [p[G], p[C], p[B], p[E]], f"{E} is on {C}{G}, so the angle {B}{C}{E} is the angle {B}{C}{G}")
    v1 = t.step("ax.trans", [u1, _pa_part(k2, eq([ang(F, B, C)], [ang(G, C, B)]))], f"so the angle {C}{B}{D} equals the angle {B}{C}{G}")
    v2 = t.step("ax.trans", [v1, u2], f"and so equals the angle {B}{C}{E}: the angles under the base are equal")
    return [v2]


# ---------------------------------------------------------------- I.6

def _pa_i6_parts(f):
    x, y = P._match_sides(f)
    for p_ in (x, y):
        q = y if p_ == x else x
        P0, B, P2 = P.letters(p_)
        Q0, C, Q2 = P.letters(q)
        if B != C and C in (P0, P2) and B in (Q0, Q2):
            A = ({P0, P2} - {C}).pop()
            if A in (Q0, Q2) and A not in (B, C):
                return A, B, C
    raise AssertionError("not two angles at the base")


@proof("I.6")
def i6(t, inputs, result):
    hyp = inputs[0]
    A, B, C = _pa_i6_parts(P.one_fact(hyp.value))
    out = []
    for big, small in ((B, C), (C, B)):
        # the supposed figure: A{big} drawn the longer
        fig = {A: _pa_pt(A, 0.5, 0.85), big: _pa_pt(big, 0.1, 0.15), small: _pa_pt(small, 0.75, 0.3),
               "s1": {"seg": "".join(sorted(A + big))}, "s2": {"seg": "".join(sorted(big + small))},
               "s3": {"seg": "".join(sorted(small + A))}}
        sup = gt([seg(A, big)], [seg(A, small)])

        def argue(sub, s_, args, big=big, small=small):
            a_, b_, c_ = sub.g(A), sub.g(big), sub.g(small)
            D = _pa_names_of(sub, 1)
            d = sub.tool("c.I3.on", [a_, b_, c_, a_, s_], D,
                         f"from {big}{A}, the greater, cut off {big}{D} equal to {small}{A}, the less")
            sub.step("g.join", [d, c_], f"join {D}{small}")
            a1 = sub.step("fig.same_angle", [a_, b_, c_, d], f"{D} is on {big}{A}, so the angle {D}{big}{small} is the angle {A}{big}{small}")
            a2 = sub.step("ax.trans", [a1, args[0]], f"and so equals the angle {A}{small}{big}")
            c1 = sub.step("ax.common", [b_, c_], f"{big}{small} is common to the triangles {D}{big}{small} and {A}{small}{big}")
            k = sub.step("I.4", [_pa_part(d, eq([seg(big, D)], [seg(small, A)])), c1, a2],
                         f"{D}{big}, {big}{small} equal {A}{small}, {small}{big} and contain equal angles: the triangle {D}{big}{small} equals the triangle {A}{small}{big}")
            w = sub.step("fig.area_split_tri", [c_, a_, b_, d], f"{D} is on {A}{big}: the triangle {A}{big}{small} is made up of {small}{A}{D} and {small}{D}{big}")
            w2 = sub.step("ax.whole_part_sum", [w], f"the whole triangle {A}{big}{small} is greater than its part {D}{big}{small}")
            sub.step("ax.absurd", [_pa_part(k, eq([tri(D, big, small)], [tri(A, small, big)])),
                                   _pa_part(w2, gt([tri(A, big, small)], [tri(small, D, big)]))],
                     "the less equal to the greater, which is impossible")
        out.append(t.suppose(sup, fig, [hyp], f"suppose {A}{big} were greater than {A}{small}", argue))
    return [t.step("ax.trichotomy", out, f"{A}{B} is neither greater nor less than {A}{C}: they are equal")]


# ---------------------------------------------------------------- I.7

@proof("I.7")
def i7(t, inputs, result):
    f1, f2, a, b, c, d = inputs
    A, B, C, D = (x.value["pt"] for x in (a, b, c, d))
    m = t.coords
    p = t.points
    fs = {A: f1, B: f2}
    # D on the straight line of a side: the whole equal to its part
    for V in (A, B):
        if P.collinear(m[V], m[C], m[D]):
            if P.between(m[V], m[D], m[C]):
                w = t.step("ax.whole_part_seg", [p[V], p[D], p[C]], f"{D} is on {V}{C}: the whole {V}{C} is greater than its part {V}{D}")
            else:
                w = t.step("ax.whole_part_seg", [p[V], p[C], p[D]], f"{C} is on {V}{D}: the whole {V}{D} is greater than its part {V}{C}")
            return [t.step("ax.absurd", [fs[V], w], f"but {V}{C} equals {V}{D}: the whole equal to its part, which is impossible")]
    s1 = t.step("rec.side", [a, c, b, d], "", decision=(["same", "opposite"], f"whether {D} lies on the same side of {A}{C} as {B}"))
    s2 = t.step("rec.side", [b, c, a, d], "", decision=(["same", "opposite"], f"whether {D} lies on the same side of {B}{C} as {A}"))
    inB, inA = s1.value == "same", s2.value == "same"
    t.steps[-2]["reason"] = f"{D} lies on {'the same side of' if inB else 'the other side of'} {A}{C} {'as' if inB else 'from'} {B}"
    t.steps[-1]["reason"] = f"{D} lies on {'the same side of' if inA else 'the other side of'} {B}{C} {'as' if inA else 'from'} {A}"
    if inA != inB:
        # one vertex outside the other triangle: the straight line from one end of AB to D cuts the other side
        Pp, Q = (A, B) if inB else (B, A)
        _pa_join(t, C, D)
        i1 = t.step("I.5", [fs[Pp]], f"{Pp}{C} equals {Pp}{D}: the angles {Pp}{C}{D} and {Pp}{D}{C} at the base of the triangle {Pp}{C}{D} are equal")
        w1 = t.step("ax.whole_part_ang", [p[D], p[C], p[Pp], p[Q]], f"{C}{Q} lies inside the angle {Pp}{C}{D}: the angle {Pp}{C}{D} is greater than {D}{C}{Q}")
        w2 = t.step("ax.whole_part_ang", [p[C], p[D], p[Q], p[Pp]], f"{D}{Pp} lies inside the angle {C}{D}{Q}: the angle {C}{D}{Q} is greater than {C}{D}{Pp}")
        g = t.step("ax.subst", [w2, i1], f"so the angle {C}{D}{Q} is greater than {Pp}{C}{D}")
        g2 = t.step("ax.trans_unequal", [g, w1], f"and much greater than the angle {D}{C}{Q}")
        i2 = t.step("I.5", [fs[Q]], f"{Q}{C} equals {Q}{D}: the angles {Q}{C}{D} and {Q}{D}{C} are equal")
        return [t.step("ax.absurd", [i2, g2], "the same angle both equal to and greater than another, which is impossible")]
    # one vertex within the triangle on AB whose vertex is the other: the inner vertex In, the outer Out
    In, Out = (D, C) if inA else (C, D)
    mi, mo = m[In], m[Out]
    L = P.dist(m[A], mo)
    k, (eo, fi) = _pa_first_fit(t, [0.4, 0.3, 0.55, 0.25, 0.7, 0.35, 0.5],
                             lambda k: [_pa_along(mo, _pa_unit(m[A], mo), k * L), _pa_along(mi, _pa_unit(m[A], mi), k * L)])
    E, F = _pa_names_of(t, 2)
    e = _pa_take(t, _pa_drawn(t, A, Out, eo), E, eo, f"produce {A}{Out} beyond {Out} and take {E} on it")
    f = _pa_take(t, _pa_drawn(t, A, In, fi), F, fi, f"produce {A}{In} beyond {In} and take {F} on it")
    _pa_join(t, C, D)
    u = t.step("I.5.under", [f1, e, f], f"{A}{C} equals {A}{D}: the angles under the base {C}{D} of the triangle {A}{C}{D} are equal")
    w1 = t.step("ax.whole_part_ang", [p[Out], p[In], p[B], f], f"{In}{F} lies inside the angle {Out}{In}{B}: that angle is greater than {Out}{In}{F}")
    w2 = t.step("ax.whole_part_ang", [p[In], p[Out], e, p[B]], f"{Out}{B} lies inside the angle {In}{Out}{E}: that angle is greater than {In}{Out}{B}")
    g = t.step("ax.subst", [w1, u], f"so the angle {Out}{In}{B} is greater than {In}{Out}{E}")
    g2 = t.step("ax.trans_unequal", [g, w2], f"and much greater than the angle {In}{Out}{B}")
    i2 = t.step("I.5", [f2], f"{B}{C} equals {B}{D}: the angles {B}{C}{D} and {B}{D}{C} are equal")
    return [t.step("ax.absurd", [i2, g2], "the same angle both equal to and greater than another, which is impossible")]


# ---------------------------------------------------------------- I.8

def _pa_i8_match(fs):
    """I.8's correspondence (productions._I8's search): the vertices A, D of the angles, AX = DU, AY = DW
    and the bases XY = UW, with the index of each fact."""
    ms = [P._match_sides(f) for f in fs]
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        (p1, q1), (p2, q2), (b1, b2) = ms[i], ms[j], ms[k]
        for P1, Q1 in ((p1, q1), (q1, p1)):
            for P2, Q2 in ((p2, q2), (q2, p2)):
                for B1, B2 in ((b1, b2), (b2, b1)):
                    c1 = set(P.letters(P1)) & set(P.letters(P2))
                    c2 = set(P.letters(Q1)) & set(P.letters(Q2))
                    if len(c1) != 1 or len(c2) != 1:
                        continue
                    A, D = c1.pop(), c2.pop()
                    X, Y = P.letters(P1).replace(A, ""), P.letters(P2).replace(A, "")
                    U, W = P.letters(Q1).replace(D, ""), P.letters(Q2).replace(D, "")
                    if B1 == seg(X, Y) and B2 == seg(U, W) and len({A, X, Y}) == 3 and len({D, U, W}) == 3:
                        return (A, X, Y, D, U, W), (i, j, k)
    raise AssertionError("not two sides and the bases")


@proof("I.8")
def i8(t, inputs, result):
    fr = inputs[:3]
    (A, X, Y, D, U, W), (i, j, k) = _pa_i8_match([P.one_fact(r.value) for r in fr])
    p = t.points
    app = f"{X}{Y}{A}|{U}{W}{D}"
    a = t.step("sup.apply", [p[X], p[Y], p[A], p[U], p[W], p[D]],
               f"apply the triangle {A}{X}{Y} to {D}{U}{W}, the point {X} on {U} and the straight line {X}{Y} on {U}{W}")
    fX = _pa_part(a, ["falls", app, X, U])
    al = _pa_part(a, ["along", app, X + Y, U + W])
    fY = t.step("sup.point", [al, fr[k]], f"{X}{Y} equals {U}{W}, so {Y} falls on {W}")
    G = _pa_names_of(t, 1)
    m = t.coords
    # the supposed figure: G a place beside D on the same side of UW
    u, w, dd = m[U], m[W], m[D]
    mid = ((u[0] + w[0]) / 2, (u[1] + w[1]) / 2)
    e = _pa_unit(u, w)
    s = P.dot(P.sub(dd, mid), e)
    h = P.cross(e, P.sub(dd, mid))
    L = P.dist(u, w)
    s2 = -s if abs(s) > 0.15 * L else s + 0.35 * L
    gat = (mid[0] + s2 * e[0] - h * e[1], mid[1] + s2 * e[1] + h * e[0])
    fig = {U: _pa_pt(U, *u), W: _pa_pt(W, *w), D: _pa_pt(D, *dd), G: _pa_pt(G, *gat)}
    fig.update({f"s{n}": {"seg": "".join(sorted(x))} for n, x in enumerate((U + W, U + D, W + D, U + G, W + G))})
    sup = ["falls", app, A, G]

    def argue(sub, s_, args):
        j1 = sub.step("sup.join", [args[0], s_], f"{X} falls on {U} and {A} on {G}: {X}{A} coincides with {U}{G}")
        c1 = sub.step("cn.4", [j1], f"so {X}{A} equals {U}{G}")
        j2 = sub.step("sup.join", [args[1], s_], f"{Y} falls on {W} and {A} on {G}: {Y}{A} coincides with {W}{G}")
        c2 = sub.step("cn.4", [j2], f"so {Y}{A} equals {W}{G}")
        e1 = sub.step("ax.trans", [c1, args[2]], f"{U}{G} and {U}{D} both equal {X}{A}: {U}{G} equals {U}{D}")
        e2 = sub.step("ax.trans", [c2, args[3]], f"{W}{G} and {W}{D} both equal {Y}{A}: {W}{G} equals {W}{D}")
        sub.step("I.7", [e1, e2, sub.g(U), sub.g(W), sub.g(D), sub.g(G)],
                 f"then on {U}{W} two straight lines {U}{D}, {W}{D} from its ends, and two others {U}{G}, {W}{G} equal to them each to each, would meet at different points on the same side of it, which is impossible")
    n = t.suppose(sup, fig, [fX, fY, fr[i], fr[j]],
                  f"suppose {A} did not fall on {D} but on another point {G}, on the same side of {U}{W}", argue)
    fA = t.step("sup.only_place", [n, p[D]], f"{A} falls on no point but {D}: it falls on {D}")
    return [t.step("cn.4.angle", [fX, fA, fY], f"the angle {X}{A}{Y} coincides with the angle {U}{D}{W}, so it equals it")]


# ---------------------------------------------------------------- I.9

@_pa_construction("c.I9")
def c_i9(t, inputs, result):
    b, a, c = inputs
    B, A, C, N = b.value["pt"], a.value["pt"], c.value["pt"], result["pt"]
    m = t.coords
    nat = tuple(result["at"])
    uB, uC = _pa_unit(m[A], m[B]), _pa_unit(m[A], m[C])
    r0 = min(P.dist(m[A], m[B]), P.dist(m[A], m[C]))

    def places(k):
        d_, e_ = _pa_along(m[A], uB, k * r0), _pa_along(m[A], uC, k * r0)
        # the equilateral triangle on DE on the side away from A
        mid = ((d_[0] + e_[0]) / 2, (d_[1] + e_[1]) / 2)
        hh = P.dist(d_, e_) * 3 ** 0.5 / 2
        f_ = _pa_along(mid, _pa_unit(m[A], mid), hh)
        return [d_, e_, f_, nat]
    k, (dat, eat, fat) = _pa_first_fit(t, [0.5, 0.4, 0.6, 0.3, 0.7, 0.45, 0.35, 0.55, 0.8, 0.25, 0.9],
                                       lambda k: places(k)[:3], [nat])
    D, E, F = _pa_names_of(t, 3, [N])
    d = _pa_take(t, _pa_drawn(t, A, B, dat), D, dat, f"take any point {D} on {A}{B}")
    circ = t.step("g.circle", [a, d], f"from {A}{C} cut off {A}{E} equal to {A}{D} (I.3): with centre {A} and distance {A}{D} describe a circle")
    e = _pa_mark(t, circ, _pa_drawn(t, A, C, eat), E, eat, f"mark {E}, where the circle cuts {A}{C}")
    rDE = t.step("def.circle", [circ, a, d, e], f"{A} is the centre of the circle through {D} and {E}: {A}{D} equals {A}{E}")
    _pa_join(t, D, E)
    first, second = (d, e) if P.side(m[A], m[D], m[E]) < 0 else (e, d)
    f = t.tool("c.I1", [first, second], F, f"on {D}{E} construct the equilateral triangle {D}{E}{F}, on the side away from {A}")
    _pa_join(t, A, F)
    e1 = t.step("ax.trans", [_pa_part(f, eq([seg(D, F)], [seg(D, E)])), _pa_part(f, eq([seg(E, F)], [seg(D, E)]))],
                f"{D}{F} and {E}{F} both equal {D}{E}: {D}{F} equals {E}{F}")
    cm = t.step("ax.common", [a, f], f"{A}{F} is common to the triangles {A}{D}{F} and {A}{E}{F}")
    k8 = t.step("I.8", [rDE, cm, e1], f"{D}{A}, {A}{F} equal {E}{A}, {A}{F}, and the base {D}{F} equals {E}{F}: the angle {D}{A}{F} equals the angle {E}{A}{F}")
    o = _pa_drawn(t, A, F, nat)
    n = _pa_take(t, o, N, nat, f"take {N} on {A}{F}: {A}{N} bisects the angle")
    g1 = t.step("fig.same_angle", [b, a, f, d], f"{D} is on {A}{B}, so the angle {B}{A}{F} is the angle {D}{A}{F}")
    g2 = t.step("fig.same_angle", [c, a, f, e], f"{E} is on {A}{C}, so the angle {C}{A}{F} is the angle {E}{A}{F}")
    g3 = t.step("fig.same_angle", [f, a, b, n], f"{N} is on {A}{F}, so the angle {B}{A}{N} is the angle {B}{A}{F}")
    g4 = t.step("fig.same_angle", [f, a, c, n], f"and the angle {C}{A}{N} is the angle {C}{A}{F}")
    h1 = t.step("ax.trans", [g3, g1], f"so the angle {B}{A}{N} equals the angle {D}{A}{F}")
    h2 = t.step("ax.trans", [h1, k8], f"and so the angle {E}{A}{F}")
    h3 = t.step("ax.trans", [h2, g2], f"and so the angle {C}{A}{F}")
    h4 = t.step("ax.trans", [h3, g4], f"and so the angle {N}{A}{C}: the angle {B}{A}{C} is bisected by {A}{N}")
    return [h4]


# ---------------------------------------------------------------- I.10

@_pa_construction("c.I10")
def c_i10(t, inputs, result):
    a, b = inputs
    A, B, N = a.value["pt"], b.value["pt"], result["pt"]
    m = t.coords
    nat = tuple(result["at"])
    C = _pa_names_of(t, 1, [N])
    # either side of AB serves. CK is drawn from the vertex to a little beyond AB, so that it goes no farther
    # than it needs; the side taken is the first whose vertex and K are apart from every point and whose CK
    # passes through none
    def plan(s_):
        cat = P.WANT["c.I1"]([x.value for x in s_], C)[0]
        u, hC = _pa_unit(cat, nat), P.dist(cat, nat)
        for f in (1.1, 1.15, 1.2, 1.3, 1.4, 1.5, 1.7, 2.0):
            kat = _pa_along(cat, u, f * hC)
            if _pa_clear(t, cat) and _pa_clear(t, kat, [nat]) and \
                    not any(P.collinear(cat, kat, q) and P.between(cat, q, kat) for q in t.coords.values()):
                return kat
        return None
    plans = [(s_, plan(s_)) for s_ in ((a, b), (b, a))]
    side, kat = next(((s_, k_) for s_, k_ in plans if k_ is not None), plans[0])
    assert kat is not None, "I.10: no place for the construction apart from the figure"
    c = t.tool("c.I1", list(side), C, f"on {A}{B} construct the equilateral triangle {A}{B}{C}")
    K = _pa_names_of(t, 1, [N])
    k = t.tool("c.I9", [a, c, b], K, f"bisect the angle {A}{C}{B} by the straight line {C}{K}", at=kat)
    ck = _pa_drawn(t, C, K, nat)
    n = _pa_mark(t, ck, _pa_drawn(t, A, B, nat), N, nat, f"mark {N}, where {C}{K} cuts {A}{B}")
    p = t.points
    e1 = t.step("ax.trans", [_pa_part(c, eq([seg(A, C)], [seg(A, B)])), _pa_part(c, eq([seg(B, C)], [seg(A, B)]))],
                f"{A}{C} and {B}{C} both equal {A}{B}: {A}{C} equals {B}{C}")
    cm = t.step("ax.common", [c, n], f"{C}{N} is common to the triangles {A}{C}{N} and {B}{C}{N}")
    g1 = t.step("fig.same_angle", [k, c, a, n], f"{N} is on {C}{K}, so the angle {A}{C}{N} is the angle {A}{C}{K}")
    g2 = t.step("fig.same_angle", [k, c, b, n], f"and the angle {B}{C}{N} is the angle {B}{C}{K}")
    h1 = t.step("ax.trans", [g1, _pa_part(k, eq([ang(A, C, K)], [ang(K, C, B)]))], f"so the angle {A}{C}{N} equals the angle {K}{C}{B}")
    h2 = t.step("ax.trans", [h1, g2], f"and so the angle {B}{C}{N}")
    k4 = t.step("I.4", [e1, cm, h2], f"{A}{C}, {C}{N} equal {B}{C}, {C}{N} and contain equal angles: the base {A}{N} equals the base {B}{N}")
    return [_pa_part(k4, eq([seg(A, N)], [seg(B, N)]))]


# ---------------------------------------------------------------- I.11

def _pa_erect(t, M, X, toward, avoid=(), reserve=()):
    """I.11's construction at the point M of the straight line through M and X: D on MX, E on the other side
    of M with ME equal to MD (I.3: the circle with centre M through D), the equilateral triangle DEF on the
    side of `toward`, and MF joined. Returns F, D, E, the two right angles DMF, FME and the step that joined
    MF (None where MF was drawn already)."""
    m = t.coords
    u = _pa_unit(m[M], m[X])
    nrm = (-u[1], u[0]) if P.cross(u, P.sub(toward, m[M])) > 0 else (u[1], -u[0])
    r0 = min(P.dist(m[M], m[X]), t.scale)

    def places(k):
        d_ = _pa_along(m[M], u, k * r0)
        e_ = _pa_along(m[M], u, -k * r0)
        return [d_, e_, _pa_along(m[M], nrm, 3 ** 0.5 * k * r0)]
    ks = [0.5, 0.4, 0.6, 0.3, 0.7, 0.45, 0.35, 0.55, 0.8, 0.25, 1.0, 1.2, 1.5, 2.0]
    # where an earlier construction has drawn a straight line along the perpendicular (I.10's, at a point
    # it bisected), MF is taken past its end, so that MF is drawn here and its points are known on it
    ks = [k for k in ks if not _pa_covered(t, m[M], places(k)[2])] + [k for k in ks if _pa_covered(t, m[M], places(k)[2])]
    k, (dat, eat, fat) = _pa_first_fit(t, ks, places, avoid)
    D, E, F = _pa_names_of(t, 3, reserve)
    d = _pa_take(t, _pa_drawn(t, M, X, dat), D, dat, f"take any point {D} on {M}{X}")
    circ = t.step("g.circle", [t.points[M], d], f"make {M}{E} equal to {M}{D} (I.3): with centre {M} and distance {M}{D} describe a circle")
    e = _pa_mark(t, circ, _pa_drawn(t, M, X, eat), E, eat, f"mark {E}, where the circle cuts the straight line on the other side of {M}")
    rDE = t.step("def.circle", [circ, t.points[M], d, e], f"{M} is the centre of the circle through {D} and {E}: {M}{D} equals {M}{E}")
    first, second = (d, e) if P.cross(P.sub(eat, dat), P.sub(fat, dat)) > 0 else (e, d)
    f = t.tool("c.I1", [first, second], F, f"on {D}{E} construct the equilateral triangle {D}{E}{F}")
    mf = _pa_join(t, M, F)
    e1 = t.step("ax.trans", [_pa_part(f, eq([seg(D, F)], [seg(D, E)])), _pa_part(f, eq([seg(E, F)], [seg(D, E)]))],
                f"{D}{F} and {E}{F} both equal {D}{E}: {D}{F} equals {E}{F}")
    cm = t.step("ax.common", [t.points[M], f], f"{M}{F} is common to the triangles {D}{M}{F} and {E}{M}{F}")
    k8 = t.step("I.8", [rDE, cm, e1], f"{D}{M}, {M}{F} equal {E}{M}, {M}{F}, and the base {D}{F} equals {E}{F}: the angle {D}{M}{F} equals the angle {E}{M}{F}")
    rr = t.step("def.right", [k8, d, t.points[M], e, f],
                f"{F}{M} standing on {D}{E} makes the adjacent angles equal: each is a right angle")
    return F, D, E, _pa_part(rr, eq([ang(D, M, F)], ["R"])), _pa_part(rr, eq([ang(F, M, E)], ["R"])), mf


@_pa_construction("c.I11")
def c_i11(t, inputs, result):
    mm, a, b = inputs
    M, A, B, N = mm.value["pt"], a.value["pt"], b.value["pt"], result["pt"]
    m = t.coords
    X = B if (A == M or P.same_place(m[A], m[M])) else A
    nat = tuple(result["at"])
    F, D, E, rD, rE, mf = _pa_erect(t, M, X, nat, avoid=[nat], reserve=[N])
    p = t.points
    if mf is None:
        o = _pa_drawn(t, M, F, nat)
    elif P.between(m[M], nat, m[F]):
        o = mf
    else:
        o = t.produce(p[M], p[F], f"produce {M}{F} beyond {F}")
    n = _pa_take(t, o, N, nat, f"take {N} on {M}{F}: {M}{N} is at right angles to {A}{B}")
    g1 = t.step("fig.same_angle", [p[X], p[M], p[F], p[D]], f"{D} is on {M}{X}, so the angle {X}{M}{F} is the angle {D}{M}{F}")
    g2 = t.step("fig.same_angle", [p[F], p[M], p[X], n], f"{N} is on {M}{F}, so the angle {X}{M}{N} is the angle {X}{M}{F}")
    h1 = t.step("ax.trans", [g1, rD], f"so the angle {X}{M}{F} is a right angle")
    return [t.step("ax.trans", [g2, h1], f"and so is the angle {X}{M}{N}")]


# ---------------------------------------------------------------- I.12

@_pa_construction("c.I12")
def c_i12(t, inputs, result):
    pp, a, b = inputs
    Pn, A, B, N = pp.value["pt"], a.value["pt"], b.value["pt"], result["pt"]
    m = t.coords
    H = tuple(result["at"])
    u = _pa_unit(m[A], m[B])
    h = P.dist(m[Pn], H)
    down = _pa_unit(m[Pn], H)

    def places(k):
        # D at random on the other side: off the perpendicular, where nothing will be drawn
        d_ = _pa_along(_pa_along(H, down, k * h), u, 0.6 * k * h)
        s = (P.dist(m[Pn], d_) ** 2 - h * h) ** 0.5
        e1, e2 = _pa_along(H, u, s), _pa_along(H, u, -s)
        return [d_, e1, e2, H]
    k, (dat, x1, x2) = _pa_first_fit(t, [1.0, 0.8, 1.2, 0.6, 1.5, 0.9, 0.7, 2.0], lambda k: places(k)[:3], [H])
    D = _pa_names_of(t, 1, [N])
    d = t.step("g.point", [], f"take any point {D} on the other side of {A}{B} from {Pn}", result=_pa_pt(D, *dat))
    circ = t.step("g.circle", [pp, d], f"with centre {Pn} and distance {Pn}{D} describe a circle")
    # E on the side of the foot where A is (the angle the construction states is towards A)
    eat, gat = (x1, x2) if P.dot(P.sub(m[A], H), u) > 0 else (x2, x1)
    E, G = _pa_names_of(t, 2, [N])
    e = _pa_mark(t, circ, _pa_drawn(t, A, B, eat), E, eat, f"mark {E}, where the circle cuts {A}{B}")
    g = _pa_mark(t, circ, _pa_drawn(t, A, B, gat), G, gat, f"and {G}, where it cuts it again")
    n = t.tool("c.I10", [e, g], N, f"bisect {E}{G} at {N}")
    _pa_join(t, Pn, G)
    _pa_join(t, Pn, N)
    _pa_join(t, Pn, E)
    r1 = t.step("def.circle", [circ, pp, d, e], f"{Pn} is the centre of the circle through {D} and {E}: {Pn}{D} equals {Pn}{E}")
    r2 = t.step("def.circle", [circ, pp, d, g], f"and {Pn}{D} equals {Pn}{G}")
    r3 = t.step("ax.trans", [r1, r2], f"{Pn}{E} and {Pn}{G} both equal {Pn}{D}: {Pn}{E} equals {Pn}{G}")
    cm = t.step("ax.common", [pp, n], f"{Pn}{N} is common to the triangles {E}{N}{Pn} and {G}{N}{Pn}")
    k8 = t.step("I.8", [_pa_part(n, eq([seg(E, N)], [seg(N, G)])), cm, r3],
                f"{E}{N}, {N}{Pn} equal {G}{N}, {N}{Pn}, and the base {Pn}{E} equals {Pn}{G}: the angle {E}{N}{Pn} equals the angle {G}{N}{Pn}")
    rr = t.step("def.right", [k8, e, n, g, pp], f"{Pn}{N} standing on {E}{G} makes the adjacent angles equal: each is a right angle")
    rE = _pa_part(rr, eq([ang(E, N, Pn)], ["R"]))
    s1 = t.step("fig.same_angle", [e, n, pp, a], f"{A} is on {N}{E}, so the angle {A}{N}{Pn} is the angle {E}{N}{Pn}")
    return [t.step("ax.trans", [s1, rE], f"so the angle {Pn}{N}{A} is a right angle: {Pn}{N} is perpendicular to {A}{B}")]


# ---------------------------------------------------------------- I.13

def _pa_find_fact(t, fact):
    """A ref to `fact` among the givens and the steps open to the current one (not inside another call)."""
    for k, v in t.givens.items():
        if P.is_fact(v) and v == fact:
            return t.g(k)
    for st in reversed(t.steps):
        inn = st.get("in", [])
        if inn == list(t.open[:len(inn)]) and fact in P.facts_of(st["result"]):
            r = Ref(f"step:{st['id']}", st["result"])
            return r if st["result"] == fact else pick(r, fact)
    return None


def _pa_i13_unequal(t, a, b, c, d):
    """Euclid's I.13 where the angles CBA, ABD are unequal: BE drawn at right angles to CD on the side of A
    (I.11), and the angles CBE, EBD, two right angles, made up again as CBA, ABD. Returns the step stating
    that CBA, ABD together equal two right angles."""
    A, B, C, D = (x.value["pt"] for x in (a, b, c, d))
    m, p = t.coords, t.points
    with t.use("c.I11", "") as cid:
        F, D_, E_, rD, rE, _ = _pa_erect(t, B, C, m[A], avoid=[m[A]])
    t.calls[cid]["reason"] = f"from {B} draw {B}{F} at right angles to {C}{D}, on the side of {A}"
    s1 = t.step("fig.same_angle", [c, b, p[F], p[D_]], f"{D_} is on {B}{C}, so the angle {C}{B}{F} is the angle {D_}{B}{F}")
    s2 = t.step("fig.same_angle", [d, b, p[F], p[E_]], f"{E_} is on {B}{D}, so the angle {D}{B}{F} is the angle {E_}{B}{F}")
    q1 = t.step("ax.trans", [s1, rD], f"the angle {C}{B}{F} is a right angle")
    q2 = t.step("ax.trans", [s2, rE], f"and the angle {F}{B}{D} is a right angle")
    # A lies within the right angle at the end Pp of the line; Q is the other end
    Pp, Q = (C, D) if P.dot(P.sub(m[A], m[B]), P.sub(m[C], m[B])) > 0 else (D, C)
    rP, rQ = (q1, q2) if Pp == C else (q2, q1)
    rr = t.step("ax.add", [rP, rQ], f"so the angles {Pp}{B}{F}, {F}{B}{Q} are two right angles",
                result=eq([ang(Pp, B, F), ang(F, B, Q)], ["R", "R"]))
    w1 = t.step("fig.ang_sum", [p[Pp], b, p[F], a], f"{B}{A} lies inside the angle {Pp}{B}{F}: it is {Pp}{B}{A} and {A}{B}{F} together")
    w2 = t.step("fig.ang_sum", [p[Q], b, a, p[F]], f"{B}{F} lies inside the angle {Q}{B}{A}: it is {Q}{B}{F} and {F}{B}{A} together")
    cq = t.step("ax.common", [p[F], b, p[Q]], f"the angle {F}{B}{Q} is equal to itself")
    cp = t.step("ax.common", [a, b, p[Pp]], f"the angle {A}{B}{Pp} is equal to itself")
    a1 = t.step("ax.add", [w1, cq], f"add the angle {F}{B}{Q} to each: {Pp}{B}{F}, {F}{B}{Q} equal the three angles {Pp}{B}{A}, {A}{B}{F}, {F}{B}{Q}")
    a2 = t.step("ax.add", [w2, cp], f"add the angle {A}{B}{Pp} to each: {Q}{B}{A}, {A}{B}{Pp} equal the three angles {Q}{B}{F}, {F}{B}{A}, {A}{B}{Pp}")
    a3 = t.step("ax.trans", [a1, a2], f"things equal to the same thing: {Pp}{B}{F}, {F}{B}{Q} equal {Q}{B}{A}, {A}{B}{Pp}")
    return t.step("ax.trans", [a3, rr], f"so the angles {C}{B}{A}, {A}{B}{D} together equal two right angles")


def _pa_find_fact(t, fact):
    """A ref to `fact` among the givens and the steps the current one may read (none inside another call)."""
    for k, v in t.givens.items():
        if P.is_fact(v) and v == fact:
            return t.g(k)
    for st in reversed(t.steps):
        inn = st.get("in", [])
        if inn == list(t.open[:len(inn)]) and fact in P.facts_of(st["result"]):
            r = Ref(f"step:{st['id']}", st["result"])
            return r if st["result"] == fact else pick(r, fact)
    return None


@proof("I.13")
def i13(t, inputs, result):
    a, b, c, d = inputs[:4]
    A, B, C, D = (x.value["pt"] for x in (a, b, c, d))
    m = t.coords
    if not P.equal_case_holds(m[C], m[B], m[A], m[A], m[B], m[D]):
        return [_pa_i13_unequal(t, a, b, c, d)]
    # Euclid's first case: the angles CBA, ABD are equal, and by Def. 10 each is a right angle. Which case the
    # figure is in is read off the figure the proposition is cited on: the proof argues both
    same = eq([ang(C, B, A)], [ang(A, B, D)])
    e = t.step("case.equal", [c, b, a, a, b, d],
               f"{A}{B} stands at right angles to {C}{D}: this is the case where the angles {C}{B}{A}, {A}{B}{D} are equal",
               decision=(["equal", "unequal"], "whether the angles the straight line makes are equal"))
    rr = t.step("def.right", [e, c, b, d, a], f"{A}{B} standing on {C}{D} makes the adjacent angles equal: each is a right angle")
    return [t.step("ax.add", [_pa_part(rr, eq([ang(C, B, A)], ["R"])), _pa_part(rr, eq([ang(A, B, D)], ["R"]))],
                   "so together they are two right angles", result=result)]


# ---------------------------------------------------------------- I.14

@proof("I.14")
def i14(t, inputs, result):
    f, a, b, c, d = inputs
    A, B, C, D = (x.value["pt"] for x in (a, b, c, d))
    E = _pa_names_of(t, 1)
    # the supposed figure: BD not in a straight line with CB, and BE, CB produced, falling within the angle ABD
    fig = {B: _pa_pt(B, 0.5, 0.4), C: _pa_pt(C, 0.1, 0.4), A: _pa_pt(A, 0.45, 0.8), D: _pa_pt(D, 0.88, 0.3),
           "s1": {"seg": "".join(sorted(A + B))}, "s2": {"seg": "".join(sorted(B + C))},
           "s3": {"seg": "".join(sorted(B + D))}}
    sup = ["not", P.norm(["line", C + B + D])]

    def argue(sub, s_, args):
        q = sub.g
        ray = sub.produce(q(C), q(B), f"produce {C}{B} beyond {B}")
        e = sub.step("g.point", [ray, q(C), q(B)], f"take {E} on {C}{B} produced: {B}{E} is in a straight line with {C}{B}",
                     result=_pa_pt(E, 0.9, 0.4))
        s1 = sub.step("I.13", [q(A), q(B), q(C), e], f"{A}{B} stands on the straight line {C}{B}{E}: the angles {A}{B}{C}, {A}{B}{E} together equal two right angles")
        s2 = sub.step("ax.trans", [args[0], s1], f"the angles {C}{B}{A}, {A}{B}{D} also equal two right angles: so they equal {C}{B}{A}, {A}{B}{E}")
        s3 = sub.step("ax.cancel", [s2], f"take the common angle {C}{B}{A} away: the angle {A}{B}{D} equals the angle {A}{B}{E}")
        s4 = sub.step("fig.ang_sum", [q(A), q(B), q(D), e], f"{B}{E} lies inside the angle {A}{B}{D}: it is {A}{B}{E} and {E}{B}{D} together")
        s5 = sub.step("ax.whole_part_sum", [s4], f"the whole angle {A}{B}{D} is greater than its part {A}{B}{E}")
        sub.step("ax.absurd", [s3, _pa_part(s5, gt([ang(A, B, D)], [ang(A, B, E)]))], "the less equal to the greater, which is impossible")
    n = t.suppose(sup, fig, [f], f"suppose {B}{D} were not in a straight line with {C}{B}", argue)
    return [t.step("ax.not_not", [n], f"so {B}{D} is in a straight line with {C}{B}")]


# ---------------------------------------------------------------- I.15

@proof("I.15")
def i15(t, inputs, result):
    a, b, c, d, e = inputs[:5]
    A, B, C, D, E = (x.value["pt"] for x in inputs[:5])
    # a proved straight line among the inputs goes to the step that stands on it
    on = lambda X, Y: [l for l in inputs[5:] if set(P.one_fact(l.value)[1]) == {X, E, Y}]
    s1 = t.step("I.13", [a, e, c, d] + on(C, D), f"{A}{E} stands on the straight line {C}{D}: the angles {C}{E}{A}, {A}{E}{D} together equal two right angles")
    s2 = t.step("I.13", [d, e, a, b] + on(A, B), f"{D}{E} stands on the straight line {A}{B}: the angles {A}{E}{D}, {D}{E}{B} together equal two right angles")
    s3 = t.step("ax.trans", [s1, s2], f"so {C}{E}{A}, {A}{E}{D} together equal {A}{E}{D}, {D}{E}{B} together")
    return [t.step("ax.cancel", [s3], f"take the common angle {A}{E}{D} away: the angle {C}{E}{A} equals the angle {B}{E}{D}")]
