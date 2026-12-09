# The proofs of I.16-I.26 (Euclid's, in Heath's translation), exec'd in tools/props.py's namespace (proof, P,
# Ref, byfact, pick and the term helpers eq, gt, seg, ang, tri). Each is written on the citing step's figure:
# every point it constructs gets a name of its own (_fresh), and a construction's own point gets the name and
# place the cited step gives it. Where Euclid's proof argues by contradiction (I.19, I.25, I.26), each supposition
# is argued on a figure drawn as supposed (Trace.suppose), the same points moved only as far as the
# supposition needs.
import math as _m
from trace import pt as _pt


# ---------------------------------------------------------------- helpers

# The names these proofs give the points they construct: small letters, then Greek ones. The solution a proof
# is written beneath names its own points with capitals, Euclid's way, and goes on naming them after the step
# that cites the proof; a proof's points, which stay in the figure, must never take a name the solution writes
# later, and a proof that cites others (I.21: I.20, I.16, each constructing) needs more names than the capitals
# left over. A construction's own point, named by the step that cites it, is not yet in the figure while its
# proof runs; it is reserved (_reserve), so that no point made before it takes its name.
PROOF_NAMES = "ghkmnpqrstuvwxyzabcdefijlo" + "αβγδεζηθκλμνξπρστυφχψω"


def _fresh(t, k=1):
    used = set(t.points) | set(t.coords) | set(t.givens) | set(getattr(t, "reserved", ()))
    out = [c for c in PROOF_NAMES if c not in used][:k]
    assert len(out) == k, "no names left"
    return out if k > 1 else out[0]


class _reserve:
    """While a construction's proof runs, its point's name is reserved (_fresh avoids it)."""
    def __init__(self, t, name):
        self.t, self.name = t, name

    def __enter__(self):
        r = self.t.__dict__.setdefault("reserved", [])
        r.append(self.name)

    def __exit__(self, *exc):
        self.t.reserved.remove(self.name)


def _n(r):
    return r.value["pt"]


def _ends(o):
    """The names of the points a drawn object is given by."""
    v = o.value
    return list(v.get("seg") or v.get("ray") or v.get("circle") or [])


def _obj_pts(t, *objs):
    out = []
    for o in objs:
        for k in _ends(o):
            if k not in out:
                out.append(k)
    return [t.points[k] for k in out]


def _line_to(t, X, Y, at, why=""):
    """A drawn straight line of the line XY reaching the place `at`, drawing only what is needed: a drawn
    straight line the trace knows to be on XY and reaching `at` is used; else such a straight line is
    produced beyond its end towards `at`; else XY is joined (and produced, if `at` is beyond an end). Only
    straight lines the trace knows to lie on XY are used: one that only looks to lie on it is not."""
    m = t.coords
    if t.scope:
        # a supposed figure is read off as drawn (note 51): its lines are where they are drawn
        on_xy = lambda a, b: P.collinear(m[X], m[Y], m[a]) and P.collinear(m[X], m[Y], m[b])
    else:
        on_xy = lambda a, b: any({X, Y, a, b} <= L for L in t.lines)
    for kind, a, b, ref in t.objs:
        if not on_xy(a, b):
            continue
        if kind == "seg" and (P.between(m[a], at, m[b]) or P.same_place(at, m[a]) or P.same_place(at, m[b])):
            return ref
        if kind == "ray" and (P.on_ray(at, m[a], m[b]) or P.same_place(at, m[a])):
            return ref
    best = None
    for kind, a, b, ref in t.objs:
        if kind != "seg" or not on_xy(a, b):
            continue
        for u, w in ((a, b), (b, a)):
            if P.on_ray(at, m[u], m[w]) and (best is None or P.dist(m[w], at) < P.dist(m[best[1]], at)):
                best = (u, w)
    if best is None:
        assert not t.drawn(X, Y), f"{X}{Y} is drawn only along straight lines the trace does not know to be {X}{Y}"
        j = t.step("g.join", [t.points[X], t.points[Y]], f"join {X}{Y}")
        if P.between(m[X], at, m[Y]):
            return j
        best = (X, Y) if P.on_ray(at, m[X], m[Y]) else (Y, X)
    u, w = best
    return t.produce(t.points[u], t.points[w], f"produce {u}{w} beyond {w}{why}")


def _join(t, X, Y, reason=None):
    """Join XY unless it is drawn already."""
    if t.drawn(X, Y):
        return None
    return t.step("g.join", [t.points[X], t.points[Y]], reason or f"join {X}{Y}")


def _circle(t, C, X, reason):
    """The circle with centre C through X, described unless it is drawn already."""
    for st in t.steps:
        if st["rule"] == "g.circle" and st["result"] == {"circle": [C, X]}:
            return Ref(f"step:{st['id']}", st["result"])
    return t.step("g.circle", [t.points[C], t.points[X]], reason)


def _mark(t, o1, o2, name, at, reason):
    return t.step("g.mark", [o1, o2] + _obj_pts(t, o1, o2), reason, result=_pt(name, *at))


def _take(t, obj, name, at, reason):
    return t.step("g.point", [obj] + _obj_pts(t, obj), reason, result=_pt(name, *at))


def _unit(u):
    n = _m.hypot(*u)
    return (u[0] / n, u[1] / n)


def _apart(t, at, extra=()):
    """The place is apart from every point of the figure by more than the margin (note 61 F4's measure)."""
    return all(not P.within_margin(P.gap_deg(P.dist(at, x), t.scale)) for x in list(t.coords.values()) + list(extra))


def _free_on(t, O, d, length, ks=(1, 1.5, 0.75, 2, 1.25, 3)):
    """A place on the ray from O in the direction d at about `length` from O, apart from the figure."""
    u = _unit(d)
    for k in ks:
        at = (O[0] + k * length * u[0], O[1] + k * length * u[1])
        if _apart(t, at):
            return at
    raise AssertionError("no place on the line apart from the figure")


def _known(t, f):
    """A ref stating the fact f, among the givens and the steps so far, or None."""
    for k, v in t.givens.items():
        fs = P.facts_of(v) if (P.is_fact(v) or isinstance(v, (list, dict))) else []
        if f in fs:
            return t.g(k) if P.is_fact(v) else pick(t.g(k), f)
    for st in t.steps:
        r = st["result"]
        fs = P.facts_of(r) if (P.is_fact(r) or isinstance(r, (list, dict))) else []
        if f in fs:
            ref = Ref(f"step:{st['id']}", r)
            return ref if P.is_fact(r) else pick(ref, f)
    return None


def _tool(t, rule, inputs, name, reason):
    """A construction of Book I used as a tool (Trace.tool). Where its point would fall on a point of the
    figure already there (one name, one place) whose facts the construction gives are already known (a
    construction made before, or a given), the construction is already made: that point and those facts are
    used. Otherwise the construction cannot be made there, and the refusal stands."""
    vals = [i.value for i in inputs]
    at, _ = P.WANT[rule](vals, name)
    X = P.place_of(at, t.coords)
    if X is None:
        return t.tool(rule, inputs, name, reason)
    facts = P.WANT[rule](vals, X)[1]
    refs = [_known(t, f) for f in facts]
    if None in refs:
        return t.tool(rule, inputs, name, reason)
    return Ref(t.points[X].ref, {"pt": X, "at": list(t.coords[X]), "facts": facts}, parts=refs)


def _ray(t, X, Y, reason):
    """The straight line XY produced beyond Y, drawn as the ray [X, Y]; None where XY is drawn only as part
    of a longer straight line (so it cannot be produced as XY)."""
    for kind, a, b, ref in t.objs:
        if kind == "ray" and (a, b) == (X, Y):
            return ref
    if "".join(sorted(X + Y)) in t.segs or not t.drawn(X, Y):
        return t.produce(t.points[X], t.points[Y], reason)
    return None


def _cut_beyond(t, X, Y, U, W, reason):
    """From XY produced beyond Y cut off YN equal to UW (I.3 on the produced line); where XY is drawn only as
    part of a longer line and Y is an end of UW, with centre Y and distance UW describe a circle and mark
    where it meets the line beyond Y (I.3's own construction). `reason(N)` says the cut, N the new point's
    name. Returns the point and the fact YN = UW."""
    m = t.coords
    N = _fresh(t)
    ray = _ray(t, X, Y, f"produce {X}{Y} beyond {Y}")
    if ray is not None:
        r = _tool(t, "c.I3", [ray, t.points[X], t.points[Y], t.points[U], t.points[W]], N, reason(N))
        N = _n(r)
        return r, pick(r, eq([seg(Y, N)], [seg(U, W)]))
    assert Y in (U, W), f"{X}{Y} cannot be produced as {X}{Y}"
    other = W if Y == U else U
    at = P.add_at(m[Y], P.sub(m[Y], m[X]), P.dist(m[U], m[W]))
    c = _circle(t, Y, other, f"with centre {Y} and distance {Y}{other} describe a circle")
    o = _line_to(t, X, Y, at, f", towards the circle")
    r = _mark(t, c, o, N, at, f"mark {N} where the circle meets {X}{Y} produced beyond {Y}")
    f = t.step("def.circle", [c, t.points[Y], t.points[other], r], f"{Y}{N} is drawn from the centre to the circle, so it equals {Y}{other}")
    return r, f


def _chain(t, first, eqs_and_gts, reason_of):
    """A > B, B = C (or B > C), ...: A greater than the last, a step each (the trans of unequals)."""
    cur = first
    for g, why in zip(eqs_and_gts, reason_of):
        cur = t.step("ax.trans_unequal", [cur, g], why)
    return cur


def _fig(points, coords, sides):
    f = {n: _pt(n, *coords[n]) for n in points}
    for s in sides:
        k = "".join(sorted(s))
        f["s" + k] = {"seg": k}
    return f


def _bend(p, q, r):
    """The least angle of the triangle pqr, in degrees (0 when on one line)."""
    def a(x, v, y):
        u, w = P.sub(x, v), P.sub(y, v)
        return _m.degrees(_m.atan2(abs(P.cross(u, w)), P.dot(u, w)))
    if min(P.dist(p, q), P.dist(q, r), P.dist(p, r)) < 1e-9:
        return 0.0
    return min(a(q, p, r), a(p, q, r), a(p, r, q))


def _drawn_as(coords, tris, test, apart):
    """A supposed figure is acceptable: its points at least `apart` from one another, its triangles
    triangles, and `test` holds."""
    ks = list(coords)
    if any(P.dist(coords[a], coords[b]) < apart for i, a in enumerate(ks) for b in ks[:i]):
        return False
    return all(_bend(*(coords[c] for c in tr)) > 5 for tr in tris) and test(coords)


def _drawings(t, names, tris, moves, test):
    """The figures drawn as supposed, in turn: the figure's points, one of them moved by one of `moves`
    (point, the point it moves from or about, how) that leaves the others where they are, keeps the points
    apart and the triangles triangles, and makes `test` true. A point of both triangles is not moved."""
    base = {n: t.coords[n] for n in names}
    count = {n: sum(n in tr for tr in tris) for n in names}
    # apart by a fifth of the triangles' shortest side
    apart = 0.2 * min(P.dist(base[tr[i]], base[tr[j]]) for tr in tris for i, j in ((0, 1), (1, 2), (0, 2)))
    for p, o, how in moves:
        if count[p] > 1:
            continue
        c = dict(base)
        c[p] = how(base[o], base[p])
        if _drawn_as(c, tris, test, apart):
            yield c


def _suppose(t, supposed, figures, carried, reason, argue):
    """Trace.suppose on the first of `figures` on which the argument can be drawn: a figure drawn as supposed
    may by chance put a point the argument constructs at a point already there (one name, one place), and
    the supposition is then drawn otherwise."""
    err = None
    for fig in figures:
        try:
            return t.suppose(supposed, fig, carried, reason, argue)
        except (ValueError, AssertionError) as e:
            err = e
    raise err if err is not None else AssertionError("no figure can be drawn as supposed")


def _scale_from(k):
    return lambda o, p: (o[0] + k * (p[0] - o[0]), o[1] + k * (p[1] - o[1]))


def _ang_val(c, x, v, y):
    u, w = P.sub(c[x], c[v]), P.sub(c[y], c[v])
    return _m.atan2(abs(P.cross(u, w)), P.dot(u, w))


def _turn_to(o, p, q, th):
    """p moved about o, at its distance from o, to make the angle th with the ray oq, on p's side of it."""
    u = _unit(P.sub(q, o))
    s = 1 if P.cross(P.sub(q, o), P.sub(p, o)) >= 0 else -1
    r = P.dist(o, p)
    c, sn = _m.cos(s * th), _m.sin(s * th)
    return (o[0] + r * (u[0] * c - u[1] * sn), o[1] + r * (u[0] * sn + u[1] * c))


# ---------------------------------------------------------------- I.16

@proof("I.16")
def i16(t, inputs, result):
    a, b, c, d = inputs
    A, B, C, D = (_n(x) for x in inputs)
    m = t.coords
    # the angle ACD greater than BAC
    E = _fresh(t)
    e = _tool(t, "c.I10", [a, c], E, f"bisect {A}{C} at {E}")
    E = _n(e)
    eAE = pick(e, eq([seg(A, E)], [seg(E, C)]))
    _join(t, B, E, f"join {B}{E}")
    f, eEF = _cut_beyond(t, B, E, B, E, lambda N: f"from {B}{E} produced cut off {E}{N} equal to {B}{E}")
    F = _n(f)
    _join(t, F, C, f"join {F}{C}")
    v = t.step("I.15", [a, c, b, f, e], f"{A}{C} and {B}{F} cut one another at {E}: the vertical angles {A}{E}{B}, {C}{E}{F} are equal")
    k = t.step("I.4", [eAE, eEF, v],
               f"{A}{E}, {E}{B} equal {C}{E}, {E}{F}, and contain equal angles: the triangles {A}{E}{B}, {C}{E}{F} are equal in all respects")
    kA = pick(k, eq([ang(E, A, B)], [ang(E, C, F)]))
    s1 = t.step("fig.same_angle", [c, a, b, e], f"{E} is on {A}{C}: the angle {B}{A}{E} is the angle {B}{A}{C}")
    s2 = t.step("fig.same_angle", [a, c, f, e], f"{E} is on {C}{A}: the angle {E}{C}{F} is the angle {A}{C}{F}")
    w = t.step("ax.whole_part_ang", [a, c, d, f], f"{F} lies within the angle {A}{C}{D}: the angle {A}{C}{D} is greater than its part {A}{C}{F}")
    first = _chain(t, w, [s2, kA, s1], [f"and {A}{C}{F} is the angle {E}{C}{F}: {A}{C}{D} is greater than {E}{C}{F}",
                                         f"{E}{C}{F} equals {B}{A}{E}: {A}{C}{D} is greater than {B}{A}{E}",
                                         f"{B}{A}{E} is the angle {B}{A}{C}: {A}{C}{D} is greater than {B}{A}{C}"])
    # the angle ACD greater than ABC: BC bisected, and AC produced to a point beyond C
    H = _fresh(t)
    h = _tool(t, "c.I10", [b, c], H, f"bisect {B}{C} at {H}")
    H = _n(h)
    eBH = pick(h, eq([seg(B, H)], [seg(H, C)]))
    _join(t, A, H, f"join {A}{H}")
    kk, eHK = _cut_beyond(t, A, H, A, H, lambda N: f"from {A}{H} produced cut off {H}{N} equal to {A}{H}")
    K = _n(kk)
    _join(t, K, C, f"join {K}{C}")
    v2 = t.step("I.15", [b, c, a, kk, h], f"{B}{C} and {A}{K} cut one another at {H}: the vertical angles {B}{H}{A}, {C}{H}{K} are equal")
    k2 = t.step("I.4", [eBH, eHK, v2],
                f"{B}{H}, {H}{A} equal {C}{H}, {H}{K}, and contain equal angles: the triangles {B}{H}{A}, {C}{H}{K} are equal in all respects")
    kB = pick(k2, eq([ang(A, B, H)], [ang(H, C, K)]))
    G = _fresh(t)
    at = _free_on(t, m[C], P.sub(m[C], m[A]), P.dist(m[A], m[C]))
    o = _line_to(t, A, C, at)
    g = _take(t, o, G, at, f"take a point {G} on {A}{C} produced beyond {C}")
    v3 = t.step("I.15", [a, g, d, b, c], f"{A}{G} and {B}{D} cut one another at {C}: the vertical angles {A}{C}{D}, {B}{C}{G} are equal")
    w2 = t.step("ax.whole_part_ang", [b, c, g, kk], f"{K} lies within the angle {B}{C}{G}: the angle {B}{C}{G} is greater than its part {B}{C}{K}")
    s3 = t.step("fig.same_angle", [b, c, kk, h], f"{H} is on {C}{B}: the angle {H}{C}{K} is the angle {B}{C}{K}")
    s4 = t.step("fig.same_angle", [c, b, a, h], f"{H} is on {B}{C}: the angle {A}{B}{H} is the angle {A}{B}{C}")
    x = _chain(t, w2, [s3, kB, s4, v3], [f"and {B}{C}{K} is the angle {H}{C}{K}: {B}{C}{G} is greater than {H}{C}{K}",
                                          f"{H}{C}{K} equals {A}{B}{H}: {B}{C}{G} is greater than {A}{B}{H}",
                                          f"{A}{B}{H} is the angle {A}{B}{C}: {B}{C}{G} is greater than {A}{B}{C}",
                                          f"{B}{C}{G} equals {A}{C}{D}: {A}{C}{D} is greater than {A}{B}{C}"])
    return [first, x]


# ---------------------------------------------------------------- I.17

@proof("I.17")
def i17(t, inputs, result):
    a, b, c = inputs
    A, B, C = (_n(x) for x in inputs)
    m = t.coords
    D = _fresh(t)
    at = _free_on(t, m[C], P.sub(m[C], m[B]), P.dist(m[B], m[C]))
    o = _line_to(t, B, C, at)
    d = _take(t, o, D, at, f"take a point {D} on {B}{C} produced beyond {C}")
    k = t.step("I.16", [a, b, c, d], f"{B}{C} of the triangle {A}{B}{C} is produced to {D}: the exterior angle {A}{C}{D} is greater than the interior and opposite angle {A}{B}{C}")
    g = pick(k, gt([ang(A, C, D)], [ang(A, B, C)]))
    cm = t.step("ax.common", [a, c, b], f"the angle {A}{C}{B} is common")
    s = t.step("ax.add_unequal", [g, cm], f"add {A}{C}{B} to each: the angles {A}{C}{D}, {A}{C}{B} are greater than the angles {A}{B}{C}, {B}{C}{A}")
    r = t.step("I.13", [a, c, b, d], f"{A}{C} stands on {B}{D}: the angles {A}{C}{D}, {A}{C}{B} are equal to two right angles")
    return [t.step("ax.subst", [s, r], f"put two right angles for {A}{C}{D}, {A}{C}{B}: the angles {A}{B}{C}, {B}{C}{A} are less than two right angles",
                   result=result)]


# ---------------------------------------------------------------- I.18

def _i18_names(f):
    x, y = P.single(f[1]), P.single(f[2])
    A = (set(P.letters(x)) & set(P.letters(y))).pop()
    return A, P.letters(y).replace(A, ""), P.letters(x).replace(A, "")    # A, B (the less side's end), C


@proof("I.18")
def i18(t, inputs, result):
    h = inputs[0]
    A, B, C = _i18_names(P.one_fact(h.value))
    a, b, c = (t.points[x] for x in (A, B, C))
    D = _fresh(t)
    d = _tool(t, "c.I3.on", [c, a, a, b, h], D, f"{A}{C} is greater than {A}{B}: from {A}{C} cut off {A}{D} equal to {A}{B}")
    D = _n(d)
    _join(t, B, D, f"join {B}{D}")
    i5 = t.step("I.5", [pick(d, eq([seg(A, D)], [seg(A, B)]))], f"{A}{D} equals {A}{B}: the angles {A}{D}{B}, {A}{B}{D} at the base are equal")
    k = t.step("I.16", [b, c, d, a], f"the side {C}{D} of the triangle {B}{C}{D} is produced to {A}: the exterior angle {A}{D}{B} is greater than the interior and opposite angle {D}{C}{B}")
    g = pick(k, gt([ang(B, D, A)], [ang(B, C, D)]))
    w = t.step("ax.whole_part_ang", [a, b, c, d], f"{D} lies within the angle {A}{B}{C}: the angle {A}{B}{C} is greater than its part {A}{B}{D}")
    s = t.step("fig.same_angle", [a, c, b, d], f"{D} is on {C}{A}: the angle {D}{C}{B} is the angle {A}{C}{B}")
    return [_chain(t, w, [i5, g, s], [f"{A}{B}{D} equals {A}{D}{B}: {A}{B}{C} is greater than {A}{D}{B}",
                                      f"so {A}{B}{C} is much greater than {D}{C}{B}",
                                      f"{D}{C}{B} is the angle {A}{C}{B}: {A}{B}{C} is greater than {A}{C}{B}"])]


# ---------------------------------------------------------------- I.19

@proof("I.19")
def i19(t, inputs, result):
    h = inputs[0]
    f = P.one_fact(h.value)
    p, B, q = P.letters(P.single(f[1]))
    r, C, s = P.letters(P.single(f[2]))
    A = ({p, q} - {C}).pop()
    m = t.coords
    # the supposed figures: A moved, B and C where they are
    side = 1 if P.cross(P.sub(m[C], m[B]), P.sub(m[A], m[B])) > 0 else -1
    u = P.sub(m[C], m[B])
    nrm = _unit((-u[1] * side, u[0] * side))
    def figure(k, x):
        hgt = x * P.dist(m[B], m[C])
        at = (m[B][0] + k * u[0] + hgt * nrm[0], m[B][1] + k * u[1] + hgt * nrm[1])
        return _fig((A, B, C), {A: at, B: m[B], C: m[C]}, (A + B, B + C, A + C))

    def equal(sub, s_, args):
        e = sub.step("I.5", [s_], f"then the angle {A}{B}{C} would be equal to the angle {A}{C}{B}")
        sub.step("ax.absurd", [e, args[0]], f"but it is not: the angle {A}{B}{C} is greater than {A}{C}{B}")

    def less(sub, s_, args):
        e = sub.step("I.18", [s_], f"then the angle {A}{C}{B} would be greater than the angle {A}{B}{C}")
        sub.step("ax.absurd", [e, args[0]], f"but it is not: the angle {A}{B}{C} is greater than {A}{C}{B}")

    n1 = _suppose(t, eq([seg(A, C)], [seg(A, B)]), [figure(0.5, x) for x in (0.8, 0.6, 1.1)], [h],
                  f"suppose {A}{C} were equal to {A}{B}", equal)
    n2 = _suppose(t, gt([seg(A, B)], [seg(A, C)]), [figure(k, x) for k in (0.8, 0.7, 0.9) for x in (0.8, 0.6)], [h],
                  f"suppose {A}{C} were less than {A}{B}", less)
    return [t.step("ax.trichotomy", [n1, n2], f"{A}{C} is neither equal to {A}{B} nor less than it: {A}{C} is greater than {A}{B}")]


# ---------------------------------------------------------------- I.20

@proof("I.20")
def i20(t, inputs, result):
    a, b, c = inputs
    A, B, C = (_n(x) for x in inputs)
    d, eBD = _cut_beyond(t, A, B, B, C, lambda N: f"from {A}{B} produced cut off {B}{N} equal to {B}{C}")
    D = _n(d)
    _join(t, D, C, f"join {D}{C}")
    i5 = t.step("I.5", [eBD], f"{B}{D} equals {B}{C}: the angles {B}{D}{C}, {B}{C}{D} are equal")
    w = t.step("ax.whole_part_ang", [d, c, a, b], f"{B} lies within the angle {A}{C}{D}: the angle {A}{C}{D} is greater than its part {B}{C}{D}")
    s = t.step("fig.same_angle", [a, d, c, b], f"{B} is on {D}{A}: the angle {B}{D}{C} is the angle {A}{D}{C}")
    x = _chain(t, w, [i5, s], [f"{B}{C}{D} equals {B}{D}{C}: {A}{C}{D} is greater than {B}{D}{C}",
                               f"{B}{D}{C} is the angle {A}{D}{C}: {A}{C}{D} is greater than {A}{D}{C}"])
    y = t.step("I.19", [x], f"in the triangle {A}{C}{D} the greater angle {A}{C}{D} has the greater side opposite it: {A}{D} is greater than {A}{C}")
    z = t.step("fig.seg_sum", [a, b, d], f"{B} is on {A}{D}: {A}{D} is {A}{B}, {B}{D} together")
    y = t.step("ax.subst", [y, z], f"so {A}{B}, {B}{D} together are greater than {A}{C}", out=seg(A, D))
    return [t.step("ax.subst", [y, eBD], f"and {B}{D} equals {B}{C}: {A}{B}, {B}{C} together are greater than {A}{C}", result=result)]


# ---------------------------------------------------------------- I.21

@proof("I.21")
def i21(t, inputs, result):
    import solve
    a, b, c, d = inputs
    A, B, C, D = (_n(x) for x in inputs)
    _join(t, B, D)
    E = _fresh(t)
    m = t.coords
    at = solve._line_meet(m[B], m[D], m[A], m[C])[0]
    X = P.place_of(at, m)
    if X is not None and any({B, D, X} <= L for L in t.lines) and any({A, C, X} <= L for L in t.lines):
        e = t.points[X]          # BD produced meets AC at a point already marked there
    else:
        e = solve.line_meet(t, b, d, a, c, E)
    E = _n(e)
    s1 = t.step("I.20", [b, a, e], f"in the triangle {A}{B}{E} the two sides {B}{A}, {A}{E} are greater than {B}{E}")
    s2 = t.step("ax.add_unequal", [s1, t.step("ax.common", [e, c], f"{E}{C} is common")],
                f"add {E}{C} to each: {B}{A}, {A}{E}, {E}{C} are greater than {B}{E}, {E}{C}")
    s3 = t.step("ax.subst", [s2, t.step("fig.seg_sum", [a, e, c], f"{E} is on {A}{C}: {A}{C} is {A}{E}, {E}{C} together")],
                f"{A}{E}, {E}{C} together are {A}{C}: {B}{A}, {A}{C} are greater than {B}{E}, {E}{C}", out=seg(A, E))
    s4 = t.step("I.20", [c, e, d], f"in the triangle {C}{E}{D} the two sides {C}{E}, {E}{D} are greater than {C}{D}")
    s5 = t.step("ax.add_unequal", [s4, t.step("ax.common", [d, b], f"{D}{B} is common")],
                f"add {D}{B} to each: {C}{E}, {E}{D}, {D}{B} are greater than {C}{D}, {D}{B}")
    s6 = t.step("ax.subst", [s5, t.step("fig.seg_sum", [b, d, e], f"{D} is on {B}{E}: {B}{E} is {B}{D}, {D}{E} together")],
                f"{E}{D}, {D}{B} together are {E}{B}: {C}{E}, {E}{B} are greater than {C}{D}, {D}{B}", out=seg(D, E))
    sides = t.step("ax.trans_unequal", [s3, s6], f"so {B}{A}, {A}{C} are much greater than {B}{D}, {D}{C}")
    k1 = t.step("I.16", [c, e, d, b], f"the side {E}{D} of the triangle {C}{D}{E} is produced to {B}: the exterior angle {B}{D}{C} is greater than the interior and opposite angle {C}{E}{D}")
    k2 = t.step("I.16", [b, a, e, c], f"the side {A}{E} of the triangle {A}{B}{E} is produced to {C}: the exterior angle {C}{E}{B} is greater than the interior and opposite angle {B}{A}{E}")
    x1 = t.step("fig.same_angle", [b, e, c, d], f"{D} is on {E}{B}: the angle {C}{E}{D} is the angle {C}{E}{B}")
    x2 = t.step("fig.same_angle", [c, a, b, e], f"{E} is on {A}{C}: the angle {B}{A}{E} is the angle {B}{A}{C}")
    angles = _chain(t, pick(k1, gt([ang(C, D, B)], [ang(C, E, D)])), [x1, pick(k2, gt([ang(B, E, C)], [ang(B, A, E)])), x2],
                    [f"{C}{E}{D} is the angle {C}{E}{B}: {B}{D}{C} is greater than {C}{E}{B}",
                     f"so {B}{D}{C} is much greater than {B}{A}{E}",
                     f"{B}{A}{E} is the angle {B}{A}{C}: {B}{D}{C} is greater than {B}{A}{C}"])
    return [sides, angles]


# ---------------------------------------------------------------- I.22 (a construction)

@proof("c.I22")
def c_i22(t, inputs, result):
    with _reserve(t, result["pt"]):
        return _c_i22(t, inputs, result)


def _c_i22(t, inputs, result):
    f, g, a, b, c, d = inputs[:6]
    F, G, A, B, C, D = (_n(x) for x in inputs[:6])
    K = result["pt"]

    def radius(Z, z, U, u, W, w):
        """A point R with ZR equal to UW (I.2 at Z, or UW itself where Z is one of its ends), and the fact."""
        if Z in (U, W):
            return (w if Z == U else u), None
        X = _fresh(t)
        x = _tool(t, "c.I2", [z, u, w], X, f"at the point {Z} place a straight line {Z}{X} equal to {U}{W}")
        X = _n(x)
        return x, pick(x, eq([seg(Z, X)], [seg(U, W)]))

    x, ex = radius(F, f, A, a, B, b)
    c1 = _circle(t, F, _n(x), f"with centre {F} and distance {F}{_n(x)} describe a circle")
    y, ey = radius(G, g, C, c, D, d)
    c2 = _circle(t, G, _n(y), f"with centre {G} and distance {G}{_n(y)} describe a circle")
    k = _mark(t, c1, c2, K, result["at"],
              f"any two of the three straight lines are greater than the remaining one, so the circles cut one another: mark {K} where they cut")
    r1 = t.step("def.circle", [c1, f, x, k], f"{F} is the centre of the circle through {_n(x)} and {K}: {F}{K} equals {F}{_n(x)}")
    r2 = t.step("def.circle", [c2, g, y, k], f"{G} is the centre of the circle through {_n(y)} and {K}: {G}{K} equals {G}{_n(y)}")
    if ex is not None:
        r1 = t.step("ax.trans", [r1, ex], f"{F}{K} and {A}{B} both equal {F}{_n(x)}: {F}{K} equals {A}{B}")
    if ey is not None:
        r2 = t.step("ax.trans", [r2, ey], f"{G}{K} and {C}{D} both equal {G}{_n(y)}: {G}{K} equals {C}{D}")
    return [r1, r2]


# ---------------------------------------------------------------- I.23 (a construction)

@proof("c.I23")
def c_i23(t, inputs, result):
    with _reserve(t, result["pt"]):
        return _c_i23(t, inputs, result)


def _c_i23(t, inputs, result):
    a, b, d, c, e = inputs
    A, B, D, C, E = (_n(x) for x in inputs)
    N = result["pt"]
    m = t.coords
    # the arm's point answers to a point of CD as far from C as it is from A: D itself where it is that far
    L = P.dist(m[A], tuple(result["at"]))
    at_d = P.add_at(m[C], P.sub(m[D], m[C]), L)
    if P.same_place(at_d, m[D]):
        dd = d
    else:
        Dn = _fresh(t)
        dd = _take(t, _line_to(t, C, D, at_d), Dn, at_d, f"take a point {Dn} on {C}{D}, as far from {C} as the arm to be drawn is long")
    D2 = _n(dd)
    # on AB, from A, a straight line AG equal to CE (I.3's construction: I.2 at A, then a circle). Euclid takes
    # the points of the arms at random: E where the steps can be drawn with it, else a point of CE taken so
    # that no point these steps construct falls on a point of the figure already there.
    import solve
    err = None
    for k_ in (None, 0.75, 1.25, 0.6, 1.5, 0.5, 0.4, 2.0):
        if k_ is not None:
            at_e = P.add_at(m[C], P.sub(m[E], m[C]), k_ * P.dist(m[C], m[E]))
            if not (_apart(t, at_e) and _apart(t, P.add_at(m[A], P.sub(m[B], m[A]), k_ * P.dist(m[C], m[E])), [at_e])):
                continue
        saved = solve._snapshot(t)
        try:
            return _c_i23_on(t, a, b, c, d, e, dd, N, None if k_ is None else at_e)
        except (ValueError, AssertionError) as x:
            err = x
            solve._restore(t, saved)
    raise err


def _c_i23_on(t, a, b, c, d, e, dd, N, at_e):
    """c.I23's proof from the arm's point dd on, with E, or a point of CE at `at_e`, for the arm CE's point."""
    A, B, D, C, E, D2 = (_n(x) for x in (a, b, d, c, e, dd))
    m = t.coords
    ee = e
    if at_e is not None:
        En = _fresh(t)
        ee = _take(t, _line_to(t, C, E, at_e), En, at_e, f"take a point {En} on {C}{E}")
    E2 = _n(ee)
    if A in (C, E2):
        rp, eR = (ee if A == C else c), None
    else:
        X = _fresh(t)
        rp = _tool(t, "c.I2", [a, c, ee], X, f"at the point {A} place a straight line {A}{X} equal to {C}{E2}")
        X = _n(rp)
        eR = pick(rp, eq([seg(A, X)], [seg(C, E2)]))
    circ = _circle(t, A, _n(rp), f"with centre {A} and distance {A}{_n(rp)} describe a circle")
    G = _fresh(t)
    at_g = P.add_at(m[A], P.sub(m[B], m[A]), P.dist(m[C], m[E2]))
    o = _line_to(t, A, B, at_g, ", to meet the circle")
    g = _mark(t, circ, o, G, at_g, f"mark {G} where the circle meets {A}{B}")
    eG = t.step("def.circle", [circ, a, rp, g], f"{A}{G} is drawn from the centre to the circle: it equals {A}{_n(rp)}")
    if eR is not None:
        eG = t.step("ax.trans", [eG, eR], f"{A}{G} and {C}{E2} both equal {A}{_n(rp)}: {A}{G} equals {C}{E2}")
    # any two of AG, CD, DE are greater than the remaining one (I.20 in the triangle CDE, AG for CE)
    hs = []
    for (p, q, r), (U, V, W) in (((dd, c, ee), (D2, C, E2)), ((c, ee, dd), (C, E2, D2)), ((c, dd, ee), (C, D2, E2))):
        s = t.step("I.20", [p, q, r], f"in the triangle {C}{D2}{E2} the two sides {U}{V}, {V}{W} are greater than {U}{W}")
        if seg(C, E2) in s.value[1] + s.value[2]:
            s = t.step("ax.subst", [s, eG], f"put {A}{G} for its equal {C}{E2}", out=seg(C, E2))
        hs.append(s)
    # the triangle on AG out of AG, CD, DE, its vertex on the side of AB the angle is turned to
    if P.cross(P.sub(m[E], m[C]), P.sub(m[D], m[C])) > 0:
        ins = [a, g, c, dd, dd, ee]
    else:
        ins = [g, a, dd, ee, c, dd]
    k = t.tool("c.I22", ins + hs, N,
               f"out of three straight lines equal to {C}{D2}, {D2}{E2}, {E2}{C} construct the triangle {A}{N}{G}, {A}{N} equal to {C}{D2} and {G}{N} to {D2}{E2}")
    eAN, eGN = pick(k, eq([seg(A, N)], [seg(C, D2)])), pick(k, eq([seg(G, N)], [seg(D2, E2)]))
    i8 = t.step("I.8", [eAN, eG, eGN], f"the two sides {N}{A}, {A}{G} equal {D2}{C}, {C}{E2}, and the base {N}{G} equals {D2}{E2}: the angle {N}{A}{G} equals the angle {D2}{C}{E2}")
    s1 = t.step("fig.same_angle", [b, a, k, g], f"{G} is on {A}{B}: the angle {N}{A}{G} is the angle {N}{A}{B}")
    x = t.step("ax.trans", [s1, i8], f"so the angle {N}{A}{B} equals the angle {D2}{C}{E2}")
    if ee is not e:
        s3 = t.step("fig.same_angle", [e, c, dd, ee], f"{E2} is on {C}{E}: the angle {D2}{C}{E2} is the angle {D2}{C}{E}")
        x = t.step("ax.trans", [x, s3], f"so the angle {N}{A}{B} equals the angle {D2}{C}{E}")
    if dd is not d:
        s2 = t.step("fig.same_angle", [d, c, e, dd], f"{D2} is on {C}{D}: the angle {D2}{C}{E} is the angle {D}{C}{E}")
        x = t.step("ax.trans", [x, s2], f"so the angle {N}{A}{B} equals the angle {D}{C}{E}")
    return [x]


# ---------------------------------------------------------------- I.24

def _i24_match(v):
    """I.24's triangles as the production reads them: the angle XVY greater than X2WY2, with VX = WX2 and
    VY = WY2."""
    f1, f2, f3 = (P.one_fact(x) for x in v[:3])
    g, h = P.single(f3[1]), P.single(f3[2])
    sides = {tuple(sorted(P._match_sides(f1))), tuple(sorted(P._match_sides(f2)))}
    X, V, Y = P.letters(g)
    U, W, Z = P.letters(h)
    for X2, Y2 in ((U, Z), (Z, U)):
        if sides == {tuple(sorted([seg(V, X), seg(W, X2)])), tuple(sorted([seg(V, Y), seg(W, Y2)]))}:
            return V, X, Y, W, X2, Y2
    raise AssertionError("not two sides each to each about the unequal angles")


@proof("I.24")
def i24(t, inputs, result):
    A, X, Y, D, X2, Y2 = _i24_match([i.value for i in inputs])
    m = t.coords
    # Euclid: of DE, DF let DE be the one not greater; the angle is constructed on it
    if P.dist(m[D], m[X2]) <= P.dist(m[D], m[Y2]):
        B, C, E, F = X, Y, X2, Y2
    else:
        B, C, E, F = Y, X, Y2, X2
    t.plan([f"on {D}{X2}", f"on {D}{Y2}"], f"on {D}{E}",
           f"which of {D}{X2}, {D}{Y2} is not the greater: the angle equal to {B}{A}{C} is constructed on it",
           f"of {D}{E}, {D}{F} let {D}{E} be the one not greater")
    eAB = byfact(inputs[:2], eq([seg(A, B)], [seg(D, E)]))
    eAC = byfact(inputs[:2], eq([seg(A, C)], [seg(D, F)]))
    a, b, c, d, e, f = (t.points[k] for k in (A, B, C, D, E, F))
    shared = D == A and E == B
    if shared:
        # the triangles have the side AB in common: on F's side of it the angle equal to BAC is BAC itself
        sd = t.step("rec.side", [a, b, c, f], "",
                    decision=(["same", "opposite"], f"whether {F} lies on the same side of {A}{B} as {C}")).value
        t.steps[-1]["reason"] = f"{F} lies on the {'same side of' if sd == 'same' else 'side opposite to'} {A}{B} {'as' if sd == 'same' else 'from'} {C}"
        shared = sd == "same"
    if shared:
        # the angle EDG on F's side is BAC, and DG equal to DF is AC: G is C, and the base EG is BC
        g, G, eDG, bc = c, C, eAC, None
    else:
        # at D on DE the angle EDG equal to BAC, on the side of DE on which F is
        same = (P.cross(P.sub(m[B], m[A]), P.sub(m[C], m[A])) > 0) == (P.cross(P.sub(m[E], m[D]), P.sub(m[F], m[D])) > 0)
        arms = [c, a, b] if same else [b, a, c]
        H = _fresh(t)
        at0 = P.WANT["c.I23"]([d.value, e.value] + [x.value for x in arms], H)[0]
        at = _free_on(t, m[D], P.sub(at0, m[D]), 1.5 * P.dist(m[D], m[F]), ks=(1, 1.25, 1.5, 2, 3))
        h = t.tool("c.I23", [d, e] + arms, H, f"on {D}{E}, at its point {D}, construct the angle {E}{D}{H} equal to the angle {B}{A}{C}, on the side of {D}{E} on which {F} is",
                   at=at)
        sH = t.step("g.join", [d, h], f"draw {D}{H}")
        circ = _circle(t, D, F, f"with centre {D} and distance {D}{F} describe a circle")
        G = _fresh(t)
        g = _mark(t, circ, sH, G, P.add_at(m[D], P.sub(m[H], m[D]), P.dist(m[D], m[F])), f"mark {G} where it meets {D}{H}, so that {D}{G} is equal to {D}{F}")
        eDG = t.step("def.circle", [circ, d, f, g], f"{D}{G} is drawn from the centre to the circle: it equals {D}{F}")
        s1 = t.step("fig.same_angle", [h, d, e, g], f"{G} is on {D}{H}: the angle {E}{D}{G} is the angle {E}{D}{H}")
        aG = t.step("ax.trans", [s1, pick(h, eq([ang(H, D, E)], [ang(B, A, C)]))],
                    f"so the angle {E}{D}{G} equals the angle {B}{A}{C}")
        eAG = t.step("ax.trans", [eAC, eDG], f"{A}{C} and {D}{G} both equal {D}{F}: {A}{C} equals {D}{G}")
        k = t.step("I.4", [eAB, eAG, aG], f"{A}{B}, {A}{C} equal {D}{E}, {D}{G} and contain equal angles: the base {B}{C} equals the base {E}{G}")
        bc = pick(k, eq([seg(B, C)], [seg(E, G)]))
    _join(t, E, G)
    _join(t, F, G)
    i5 = t.step("I.5", [eDG], f"{D}{G} equals {D}{F}: the angles {D}{G}{F}, {D}{F}{G} are equal")
    w1 = t.step("ax.whole_part_ang", [f, g, d, e], f"{G}{E} lies within the angle {D}{G}{F}: the angle {D}{G}{F} is greater than its part {E}{G}{F}")
    w2 = t.step("ax.whole_part_ang", [g, f, e, d], f"{F}{D} lies within the angle {E}{F}{G}: the angle {E}{F}{G} is greater than its part {D}{F}{G}")
    x = _chain(t, w2, [i5, w1], [f"{D}{F}{G} equals {D}{G}{F}: {E}{F}{G} is greater than {D}{G}{F}",
                                 f"so {E}{F}{G} is much greater than {E}{G}{F}"])
    y = t.step("I.19", [x], f"in the triangle {E}{F}{G} the greater angle {E}{F}{G} has the greater side opposite it: {E}{G} is greater than {E}{F}")
    if bc is None:
        return [y]
    return [t.step("ax.trans_unequal", [y, bc], f"{E}{G} equals {B}{C}: {B}{C} is greater than {E}{F}")]


# ---------------------------------------------------------------- I.25

def _i25_match(v):
    """I.25's triangles: the apex A with arms X, Y, the apex D with X2, Y2 (AX = DX2, AY = DY2), the base XY
    greater than X2Y2."""
    (p1, q1), (p2, q2) = (P._match_sides(P.one_fact(x)) for x in v[:2])
    f3 = P.one_fact(v[2])
    b1, b2 = P.single(f3[1]), P.single(f3[2])
    for P1, Q1 in ((p1, q1), (q1, p1)):
        for P2, Q2 in ((p2, q2), (q2, p2)):
            c1 = set(P.letters(P1)) & set(P.letters(P2))
            c2 = set(P.letters(Q1)) & set(P.letters(Q2))
            if len(c1) != 1 or len(c2) != 1:
                continue
            A, D = c1.pop(), c2.pop()
            X, Y = P.letters(P1).replace(A, ""), P.letters(P2).replace(A, "")
            U, W = P.letters(Q1).replace(D, ""), P.letters(Q2).replace(D, "")
            if len({A, X, Y}) == 3 and len({D, U, W}) == 3 and b1 == seg(X, Y) and b2 == seg(U, W):
                return A, X, Y, D, U, W
    raise AssertionError("not two sides each to each and their bases")


@proof("I.25")
def i25(t, inputs, result):
    A, X, Y, D, X2, Y2 = _i25_match([i.value for i in inputs])
    tris = [(A, X, Y), (D, X2, Y2)]
    names = list(dict.fromkeys(A + X + Y + D + X2 + Y2))
    sides = [p + q for tr in tris for p, q in ((tr[0], tr[1]), (tr[1], tr[2]), (tr[0], tr[2]))]
    angA, angD = ang(X, A, Y), ang(X2, D, Y2)

    def figures(less):
        # the angle at D drawn equal to the angle at A, or greater: an arm turned about its apex. Where the
        # triangles share a side, the angles drawn equal would put two points at one place: the figure,
        # which is not drawn to scale (note 51), then draws them nearly equal.
        val = lambda c, k: _ang_val(c, *P.letters(k))
        base = {n: t.coords[n] for n in names}
        a1, a2 = _ang_val(base, X, A, Y), _ang_val(base, X2, D, Y2)
        if less:
            test = lambda c: val(c, angD) > val(c, angA) + 0.1
            ths = [(a1 + (_m.pi - a1) * f, a2 * f) for f in (0.5, 0.35, 0.65)]
        else:
            test = lambda c: val(c, angD) <= val(c, angA) + 1e-9
            ths = [(a1, a2)] + [(a2 + (a1 - a2) * f, a1 - (a1 - a2) * f) for f in (0.75, 0.5, 0.25, 0.0)]
        for th2, th1 in ths:       # the angle at D with the arm at D turned, the angle at A with the arm at A
            moves = [(Y2, D, lambda o, p, q=X2, th=th2: _turn_to(o, p, base[q], th)),
                     (X2, D, lambda o, p, q=Y2, th=th2: _turn_to(o, p, base[q], th)),
                     (Y, A, lambda o, p, q=X, th=th1: _turn_to(o, p, base[q], th)),
                     (X, A, lambda o, p, q=Y, th=th1: _turn_to(o, p, base[q], th))]
            for c in _drawings(t, names, tris, moves, test):
                yield _fig(names, c, sides)

    def equal(sub, s_, args):
        k = sub.step("I.4", [args[0], args[1], s_], f"then the base {X}{Y} would be equal to the base {X2}{Y2}")
        sub.step("ax.absurd", [pick(k, eq([seg(X, Y)], [seg(X2, Y2)])), args[2]], f"but it is not: {X}{Y} is greater than {X2}{Y2}")

    def less(sub, s_, args):
        k = sub.step("I.24", [args[0], args[1], s_], f"then the base {X2}{Y2} would be greater than the base {X}{Y}")
        sub.step("ax.absurd", [k, args[2]], f"but it is not: {X}{Y} is greater than {X2}{Y2}")

    n1 = _suppose(t, eq([angA], [angD]), figures(False), list(inputs[:3]),
                   f"suppose the angle {X}{A}{Y} were equal to the angle {X2}{D}{Y2}", equal)
    n2 = _suppose(t, gt([angD], [angA]), figures(True), list(inputs[:3]),
                   f"suppose the angle {X}{A}{Y} were less than the angle {X2}{D}{Y2}", less)
    return [t.step("ax.trichotomy", [n1, n2],
                   f"the angle {X}{A}{Y} is neither equal to {X2}{D}{Y2} nor less than it: it is greater")]


# ---------------------------------------------------------------- I.26

def _i26_parse(inputs):
    """The production's reading: the first triangle's vertices in input order, their correspondents, the
    vertices of the two equal angles (in the order of the facts) with their facts, and the given side."""
    v = [i.value for i in inputs]
    ns = [p["pt"] for p in v[3:9]]
    corr = dict(zip(ns[:3], ns[3:]))
    t1 = ns[:3]

    def angle_at(x):
        o = [y for y in t1 if y != x]
        return sorted([ang(o[0], x, o[1]), ang(corr[o[0]], corr[x], corr[o[1]])])
    at = {}
    for k in (0, 1):
        f = P.one_fact(v[k])
        pair = sorted(P._match_sides(f))
        x = next(y for y in t1 if angle_at(y) == pair)
        at[x] = inputs[k]
    p, q = P._match_sides(P.one_fact(v[2]))
    side = next({x, y} for x, y in ((t1[0], t1[1]), (t1[1], t1[2]), (t1[0], t1[2]))
                if sorted([seg(x, y), seg(corr[x], corr[y])]) == sorted([p, q]))
    return t1, corr, at, side


def _i26_contra(t, P0, Q0, R0, P1, Q1, R1, aP, aQ, sideref, case):
    """Supposing the side P0R0 (asa) or P0Q0 (aas) of the first triangle greater than its correspondent:
    the argument that refutes it, on a figure drawn as supposed. P0, Q0, R0 and P1, Q1, R1 correspond; aP,
    aQ are the equal angles at P and Q, sideref the given side. Returns the denial."""
    T = R0 if case == "asa" else Q0
    T1 = R1 if case == "asa" else Q1
    sup = gt([seg(P0, T)], [seg(P1, T1)])
    names = list(dict.fromkeys(P0 + Q0 + R0 + P1 + Q1 + R1))
    tris = [(P0, Q0, R0), (P1, Q1, R1)]
    sides = [p + q for tr in tris for p, q in ((tr[0], tr[1]), (tr[1], tr[2]), (tr[0], tr[2]))]
    longer = lambda c: P.dist(c[P0], c[T]) > 1.1 * P.dist(c[P1], c[T1])
    moves = [(p, o, _scale_from(k)) for k0 in (1.5, 1.8, 1.3, 2.2)
             for p, o, k in ((T, P0, k0), (T1, P1, 1 / k0), (P1, T1, 1 / k0), (P0, T, k0))]
    figs = (_fig(names, c, sides) for c in _drawings(t, names, tris, moves, longer))

    def argue(sub, s_, args):
        aP_, aQ_, side_ = args
        p0, q0, r0 = (sub.points[k] for k in (P0, Q0, R0))
        tt = sub.points[T]
        N = _fresh(sub)
        n = sub.tool("c.I3.on", [tt, p0, sub.points[P1], sub.points[T1], s_], N,
                     f"from {P0}{T}, the greater, cut off {P0}{N} equal to {P1}{T1}")
        eN = pick(n, eq([seg(P0, N)], [seg(P1, T1)]))
        if case == "asa":
            sub.step("g.join", [n, q0], f"join {N}{Q0}")
            s1 = sub.step("fig.same_angle", [r0, p0, q0, n], f"{N} is on {P0}{R0}: the angle {N}{P0}{Q0} is the angle {R0}{P0}{Q0}")
            s2 = sub.step("ax.trans", [s1, aP_], f"so the angle {N}{P0}{Q0} equals the angle {R1}{P1}{Q1}")
            k = sub.step("I.4", [eN, side_, s2], f"{N}{P0}, {P0}{Q0} equal {R1}{P1}, {P1}{Q1} and contain equal angles: the triangles {N}{P0}{Q0}, {R1}{P1}{Q1} are equal in all respects")
            s3 = sub.step("ax.trans", [pick(k, eq([ang(P0, Q0, N)], [ang(P1, Q1, R1)])), aQ_],
                          f"so the angle {N}{Q0}{P0} equals the angle {R1}{Q1}{P1}, which equals {R0}{Q0}{P0}")
            w = sub.step("ax.whole_part_ang", [p0, q0, r0, n], f"{N} lies within the angle {P0}{Q0}{R0}: the angle {P0}{Q0}{R0} is greater than its part {P0}{Q0}{N}")
            sub.step("ax.absurd", [s3, w], "the less equal to the greater, which is impossible")
        else:
            sub.step("g.join", [r0, n], f"join {R0}{N}")
            s1 = sub.step("fig.same_angle", [q0, p0, r0, n], f"{N} is on {P0}{Q0}: the angle {N}{P0}{R0} is the angle {Q0}{P0}{R0}")
            s2 = sub.step("ax.trans", [s1, aP_], f"so the angle {N}{P0}{R0} equals the angle {Q1}{P1}{R1}")
            k = sub.step("I.4", [side_, eN, s2], f"{R0}{P0}, {P0}{N} equal {R1}{P1}, {P1}{Q1} and contain equal angles: the triangles {R0}{P0}{N}, {R1}{P1}{Q1} are equal in all respects")
            s3 = sub.step("ax.trans", [pick(k, eq([ang(P0, N, R0)], [ang(P1, Q1, R1)])), aQ_],
                          f"so the angle {R0}{N}{P0} equals the angle {R1}{Q1}{P1}, which equals {R0}{Q0}{P0}")
            k16 = sub.step("I.16", [r0, q0, n, p0], f"the side {Q0}{N} of the triangle {R0}{N}{Q0} is produced to {P0}: the exterior angle {R0}{N}{P0} is greater than the interior and opposite angle {R0}{Q0}{N}")
            s4 = sub.step("fig.same_angle", [p0, q0, r0, n], f"{N} is on {Q0}{P0}: the angle {R0}{Q0}{N} is the angle {R0}{Q0}{P0}")
            x = sub.step("ax.trans_unequal", [pick(k16, gt([ang(R0, N, P0)], [ang(R0, Q0, N)])), s4],
                         f"so the angle {R0}{N}{P0} is greater than {R0}{Q0}{P0}")
            sub.step("ax.absurd", [s3, x], "but it is equal to it, which is impossible")

    what = f"{P0}{T} were greater than {P1}{T1}"
    return _suppose(t, sup, figs, [aP, aQ, sideref], f"suppose {what}", argue)


def _i26(t, inputs, result, case):
    t1, corr, at, side = _i26_parse(inputs)
    got = list(at)
    if case == "asa":
        P0, Q0 = got
    else:
        P0 = next(x for x in got if x in side)
        Q0 = next(x for x in got if x != P0)
    R0 = next(x for x in t1 if x not in (P0, Q0))
    P1, Q1, R1 = corr[P0], corr[Q0], corr[R0]
    aP, aQ, sref = at[P0], at[Q0], inputs[2]
    T, T1 = (R0, R1) if case == "asa" else (Q0, Q1)
    n1 = _i26_contra(t, P0, Q0, R0, P1, Q1, R1, aP, aQ, sref, case)
    n2 = _i26_contra(t, P1, Q1, R1, P0, Q0, R0, aP, aQ, sref, case)
    e = t.step("ax.trichotomy", [n1, n2], f"{P0}{T} is neither greater nor less than {P1}{T1}: they are equal")
    if case == "asa":
        k = t.step("I.4", [e, sref, aP], f"{R0}{P0}, {P0}{Q0} equal {R1}{P1}, {P1}{Q1} and contain equal angles: the triangles are equal in all respects")
    else:
        k = t.step("I.4", [e, sref, aP], f"{Q0}{P0}, {P0}{R0} equal {Q1}{P1}, {P1}{R1} and contain equal angles: the triangles are equal in all respects")
    have = [e] + list(k.parts if k.parts is not None else [pick(k, f) for f in P.facts_of(k.value)])
    out = []
    for f in P.facts_of(result):
        out.append(next(r for r in have if r.value == f))
    return out


@proof("I.26.asa")
def i26_asa(t, inputs, result):
    return _i26(t, inputs, result, "asa")


@proof("I.26.aas")
def i26_aas(t, inputs, result):
    return _i26(t, inputs, result, "aas")
