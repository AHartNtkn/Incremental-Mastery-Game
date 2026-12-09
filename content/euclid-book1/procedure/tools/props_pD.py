# The proofs of I.35-I.41 and I.43, of the constructions of I.42, I.44, I.45 and I.46, of I.47, I.48 and of the lemmas on squares
# (tools/props.py runs this file in its namespace: proof, P, Ref, fresh, byfact, pick, pt_of and the term helpers).
# Every helper here is named _d_* so that no other group's file overwrites it.
import math as _d_math

_d_quad = P.quad
_d_par = P.par
import trace
from trace import pt as _d_pt, PROOFS as _d_PROOFS


def _d_fresh(t, k=1, avoid=""):
    """k letters no point of the trace (or `avoid`) is named by."""
    used = set(t.points) | set(t.coords) | set(t.givens) | set(avoid) | set(t.__dict__.get("reserved", ())) | {"R"}
    # the capitals first (props.fresh's order); a proof that constructs more points than they hold (I.47 inside a
    # rider, the lemmas on squares inside a supposition) goes on to small letters
    out = trace.fresh(t, k, avoid=used, prefer="GHKLMNPQSTUVWXYZEF")
    return out if k > 1 else out[0]


class _d_reserving:
    """While a construction's proof runs, the names its result gives its points are taken: a step inside the
    proof (another proof's fresh name) must not give one of them to another point. They are held as keys of
    the trace's givens, which every fresh-name rule reads, and released when the proof ends."""
    def __init__(self, t, names):
        self.t, self.names = t, [n for n in names if n not in t.givens]

    def __enter__(self):
        for n in self.names:
            self.t.givens[n] = None

    def __exit__(self, *exc):
        for n in self.names:
            self.t.givens.pop(n, None)


def _d_R(t, n):
    return t.points[n]


def _d_ray(t, V, A, X, what):
    """Read whether X, on the straight line VA, lies on the ray VA or beyond V: the recognition that decides
    which argument follows."""
    return t.step("rec.ray", [_d_R(t, V), _d_R(t, A), _d_R(t, X)], f"{X} lies on the straight line {V}{A}: {what}",
                  decision=(["same", "opposite"], f"whether {X} lies on the ray from {V} through {A} or on the ray opposite")).value


def _d_fact(ref, fact):
    """The conclusion `fact` of a step with several, or the step itself when it has one."""
    fs = P.facts_of(ref.value)
    if len(fs) == 1 and fs[0] == fact:
        return ref
    return pick(ref, fact)


def _d_join(t, a, b):
    """Join ab unless a straight line drawn already covers it."""
    if not t.drawn(a, b):
        t.step("g.join", [_d_R(t, a), _d_R(t, b)], f"join {a}{b}")


def _d_i34(t, pg, nm, reason=None):
    """I.34 on the parallelogram pg (its name nm)."""
    return t.step("I.34", [pg], reason or f"{nm} is a parallelogram: its opposite sides and angles are equal and its diameters bisect it")


def _d_split(t, poly, a, b, reason):
    return t.step("fig.area_split", [_d_R(t, x) for x in poly] + [_d_R(t, a), _d_R(t, b)], reason)


def _d_area(ns):
    return tri(*ns) if len(ns) == 3 else _d_quad(*ns)


# ---------------------------------------------------------------- I.35

@proof("I.35")
def i35(t, inputs, result):
    """Euclid I.35: ABCD, EBCF on the base BC between the parallels AF, BC. AD and EF each equal BC (I.34), so AE
    equals DF; AB equals DC (I.34) and the angle FDC the angle EAB (I.29); so the triangles EAB, FDC are equal
    (I.4). Euclid's figure has D before E: the triangle DGE (G where BE cuts DC) is taken from both, and GBC
    added. Where the parallelograms overlap (E between A and D) or meet at D, the trapezium EBCD or the
    triangle DBC is added to the equal triangles instead."""
    fb, fp, p1, p2 = inputs[:4]
    n1 = [p["pt"] for p in (x.value for x in inputs[4:8])]
    n2 = [p["pt"] for p in (x.value for x in inputs[8:12])]
    B, C = n1[0], n1[1]
    A, D = n1[3], n1[2]
    if n2[0] == B:
        E, F = n2[3], n2[2]
    else:
        E, F = n2[2], n2[3]
    pg1, pg2 = p1, p2
    if {A, D} == {E, F}:
        # one parallelogram named twice
        return [t.step("ax.common_figure", [_d_R(t, x) for x in n1], f"{''.join(n1)} is the same figure as itself")]
    m = t.coords
    # which parallelogram lies first along the parallel from B's side: the argument starts from it
    s = _d_ray(t, A, D, E, f"on the ray {A}{D}, or beyond {A}")
    if s == "opposite":
        A, D, E, F = E, F, A, D
        pg1, pg2 = p2, p1
    nm1, nm2 = P.one_fact(pg1.value)[1], P.one_fact(pg2.value)[1]
    k1 = _d_i34(t, pg1, nm1)
    k2 = _d_i34(t, pg2, nm2)
    eAD = _d_fact(k1, eq([seg(A, D)], [seg(B, C)]))
    eEF = _d_fact(k2, eq([seg(E, F)], [seg(B, C)]))
    eAB = _d_fact(k1, eq([seg(A, B)], [seg(C, D)]))
    a1 = t.step("ax.trans", [eAD, eEF], f"{A}{D} and {E}{F} both equal {B}{C}, so {A}{D} equals {E}{F}")
    # the parallel AB, DC: the parallelogram's definition
    pAB = t.step("def.parallelogram", [pg1], f"the opposite sides {A}{B} and {D}{C} of the parallelogram {nm1} are parallel",
                 result=_d_par(A + B, D + C))
    if E == D:
        case = "meet"
        eAE = a1                                  # AE is AD, DF is EF
    else:
        case = "overlap" if _d_ray(t, D, A, E, f"between {A} and {D}, or beyond {D}") == "same" else "apart"
        if case == "apart":
            c = t.step("ax.common", [_d_R(t, D), _d_R(t, E)], f"{D}{E} is common")
            w = t.step("ax.add", [a1, c], f"add {D}{E} to each", result=eq([seg(A, D), seg(D, E)], [seg(D, E), seg(E, F)]))
            s1 = t.step("fig.seg_sum", [_d_R(t, A), _d_R(t, D), _d_R(t, E)], f"{D} is between {A} and {E}: {A}{E} is {A}{D} and {D}{E} together")
            s2 = t.step("fig.seg_sum", [_d_R(t, D), _d_R(t, E), _d_R(t, F)], f"{E} is between {D} and {F}: {D}{F} is {D}{E} and {E}{F} together")
            w = t.step("ax.trans", [s1, w], f"so {A}{E} equals {D}{E} and {E}{F} together")
            eAE = t.step("ax.trans", [w, s2], f"that is, the whole {A}{E} equals the whole {D}{F}")
        else:
            s1 = t.step("fig.seg_sum", [_d_R(t, A), _d_R(t, E), _d_R(t, D)], f"{E} is between {A} and {D}: {A}{D} is {A}{E} and {E}{D} together")
            s2 = t.step("fig.seg_sum", [_d_R(t, E), _d_R(t, D), _d_R(t, F)], f"{D} is between {E} and {F}: {E}{F} is {E}{D} and {D}{F} together")
            w = t.step("ax.trans", [s1, a1], f"so {A}{E} and {E}{D} together equal {E}{F}")
            w = t.step("ax.trans", [w, s2], f"and so equal {E}{D} and {D}{F} together")
            eAE = t.step("ax.cancel", [w], f"take the common {E}{D} away: {A}{E} equals {D}{F}")
    # the exterior angle FDC equals the interior angle DAB
    ext = t.step("I.29.ext", [pAB, _d_R(t, D), _d_R(t, C), _d_R(t, A), _d_R(t, B), _d_R(t, D), _d_R(t, A), _d_R(t, F)],
                 f"the straight line {A}{F} falls on the parallels {A}{B}, {D}{C}: the exterior angle {F}{D}{C} equals the interior and opposite angle {D}{A}{B}")
    if E != D:
        sa = t.step("fig.same_angle", [_d_R(t, D), _d_R(t, A), _d_R(t, B), _d_R(t, E)], f"{E} is on {A}{D}, so the angle {D}{A}{B} is the angle {E}{A}{B}")
        ext = t.step("ax.trans", [ext, sa], f"so the angle {F}{D}{C} equals the angle {E}{A}{B}")
    k = t.step("I.4", [eAE, eAB, ext],
               f"the two sides {E}{A}, {A}{B} equal the two sides {F}{D}, {D}{C}, and the angle {F}{D}{C} the angle {E}{A}{B}: the triangle {E}{A}{B} equals the triangle {F}{D}{C}")
    eT = _d_fact(k, eq([tri(E, A, B)], [tri(F, D, C)]))
    if case == "apart":
        G = _d_fresh(t)
        import solve as _s
        Gr = _s.line_meet(t, _d_R(t, B), _d_R(t, E), _d_R(t, D), _d_R(t, C), G)
        w1 = _d_split(t, [E, A, B], D, G, f"{D}{G} cuts the triangle {E}{A}{B} into the triangle {D}{G}{E} and the trapezium {A}{B}{G}{D}")
        w2 = _d_split(t, [F, D, C], E, G, f"{E}{G} cuts the triangle {F}{D}{C} into the triangle {D}{G}{E} and the trapezium {E}{G}{C}{F}")
        w = t.step("ax.subst", [eT, w1], f"put the triangle {D}{G}{E} and the trapezium {A}{B}{G}{D} for the triangle {E}{A}{B}", out=tri(E, A, B))
        w = t.step("ax.subst", [w, w2], f"and the triangle {D}{G}{E} and the trapezium {E}{G}{C}{F} for the triangle {F}{D}{C}", out=tri(F, D, C))
        c = t.step("ax.common_figure", [_d_R(t, D), _d_R(t, G), _d_R(t, E)], f"the triangle {D}{G}{E} is common")
        w = t.step("ax.subtract", [w, c], f"take the triangle {D}{G}{E} from each: the trapezium {A}{B}{G}{D} which remains equals the trapezium {E}{G}{C}{F}",
                   result=eq([_d_quad(A, B, G, D)], [_d_quad(E, G, C, F)]))
        c = t.step("ax.common_figure", [_d_R(t, G), _d_R(t, B), _d_R(t, C)], f"the triangle {G}{B}{C} is common")
        w = t.step("ax.add", [w, c], f"add the triangle {G}{B}{C} to each",
                   result=eq([_d_quad(A, B, G, D), tri(G, B, C)], [_d_quad(E, G, C, F), tri(G, B, C)]))
        w1 = _d_split(t, [A, B, C, D], B, G, f"{B}{G} cuts the parallelogram {nm1} into the trapezium {A}{B}{G}{D} and the triangle {G}{B}{C}")
        w2 = _d_split(t, [E, B, C, F], C, G, f"{C}{G} cuts the parallelogram {nm2} into the trapezium {E}{G}{C}{F} and the triangle {G}{B}{C}")
        w = t.step("ax.trans", [w1, w], f"so the parallelogram {nm1} equals the trapezium {E}{G}{C}{F} and the triangle {G}{B}{C} together")
        out = t.step("ax.trans", [w, w2], f"that is, the whole parallelogram {nm1} equals the whole parallelogram {nm2}")
        return [out]
    # the parallelograms overlap in EBCD (or meet at D, in the triangle DBC): add it to the equal triangles
    mid = [E, B, C, D] if case == "overlap" else [D, B, C]
    c = t.step("ax.common_figure", [_d_R(t, x) for x in mid], f"the figure {''.join(mid)} is common")
    w = t.step("ax.add", [eT, c], f"add {''.join(mid)} to each",
               result=eq([tri(E, A, B), _d_area(mid)], [tri(F, D, C), _d_area(mid)]))
    w1 = _d_split(t, [A, B, C, D], B, E, f"{B}{E} cuts the parallelogram {nm1} into the triangle {E}{A}{B} and the figure {''.join(mid)}")
    w2 = _d_split(t, [E, B, C, F], C, D, f"{C}{D} cuts the parallelogram {nm2} into the figure {''.join(mid)} and the triangle {F}{D}{C}")
    w = t.step("ax.trans", [w1, w], f"so the parallelogram {nm1} equals the triangle {F}{D}{C} and the figure {''.join(mid)} together")
    out = t.step("ax.trans", [w, w2], f"that is, the parallelogram {nm1} equals the parallelogram {nm2}")
    return [out]


def _d_i35_inputs(t, ins):
    fp = P.one_fact(ins[1].value)
    vert = [x.value["pt"] for x in ins[4:12]]
    return list(ins) + [t.points[k] for k in dict.fromkeys(fp[1] + fp[2]) if k not in vert]


# ---------------------------------------------------------------- I.36

@proof("I.36")
def i36(t, inputs, result):
    """Euclid I.36: ABCD on BC and EFGH on FG, BC equal to FG, between the same parallels AH, BG. Join BE, CH.
    BC equals FG (given) and FG equals EH (I.34), so BC equals EH; they are parallel, and BE, CH join them
    towards the same parts, so BE, CH are equal and parallel (I.33) and EBCH is a parallelogram. ABCD equals
    EBCH (I.35, on the base BC), and EFGH equals EBCH (I.35, on the base EH); so ABCD equals EFGH."""
    fb, fp, p1, p2 = inputs[:4]
    n1 = [x.value["pt"] for x in inputs[4:8]]
    n2 = [x.value["pt"] for x in inputs[8:12]]
    B, C, D, A = n1
    m = t.coords
    F, G, H, E = n2
    if P.dot(P.sub(m[G], m[F]), P.sub(m[C], m[B])) < 0:
        # the base FG taken the same way as BC
        F, G, H, E = G, F, E, H
    nm1, nm2 = P.one_fact(p1.value)[1], P.one_fact(p2.value)[1]
    k2 = _d_i34(t, p2, nm2)
    eFG = _d_fact(k2, eq([seg(F, G)], [seg(E, H)]))
    e = t.step("ax.trans", [fb, eFG], f"{B}{C} equals {F}{G}, and {F}{G} equals {E}{H}: so {B}{C} equals {E}{H}")
    _d_join(t, B, E)
    _d_join(t, C, H)
    k = t.step("I.33", [e, fp, _d_R(t, B), _d_R(t, C), _d_R(t, E), _d_R(t, H)] +
               [t.points[x] for x in P.extra_names([e.value, fp.value] + [t.points[x].value for x in (B, C, E, H)], 6)],
               f"{B}{C} and {E}{H} are equal and parallel, and {B}{E}, {C}{H} join them towards the same parts: {B}{E}, {C}{H} are equal and parallel")
    pBE = _d_fact(k, _d_par(B + E, C + H))
    pg = t.step("def.parallelogram_from", [_d_R(t, x) for x in (E, B, C, H)] + [pBE, fp],
                f"{E}{B} is parallel to {H}{C} and {E}{H} to {B}{C}: {E}{B}{C}{H} is a parallelogram")
    nm = P.one_fact(pg.value)[1]
    if {E, H} == {A, D}:
        w1 = t.step("ax.common_figure", [_d_R(t, x) for x in (A, B, C, D)], f"{E}{B}{C}{H} is the parallelogram {nm1} itself")
    else:
        c = t.step("ax.common", [_d_R(t, B), _d_R(t, C)], f"{B}{C} is the base of both {nm1} and {nm}")
        w1 = t.step("I.35", _d_i35_inputs(t, [c, fp, p1, pg] + [_d_R(t, x) for x in (B, C, D, A, B, C, H, E)]),
                    f"{nm1} and {nm} are on the same base {B}{C} and between the same parallels: they are equal")
    c = t.step("ax.common", [_d_R(t, E), _d_R(t, H)], f"{E}{H} is the base of both {nm2} and {nm}")
    w2 = t.step("I.35", _d_i35_inputs(t, [c, fp, p2, pg] + [_d_R(t, x) for x in (E, H, G, F, E, H, C, B)]),
                f"{nm2} and {nm} are on the same base {E}{H} and between the same parallels: they are equal")
    return [t.step("ax.trans", [w1, w2], f"both equal {nm}: the parallelogram {nm1} equals the parallelogram {nm2}")]


# ---------------------------------------------------------------- I.37, I.38

def _d_top_other(t, fp, V, not_=()):
    """A point other than V (and those in not_) of the parallel's straight line through V."""
    f = P.one_fact(fp.value)
    m = t.coords
    for L in (f[1], f[2]):
        if V in L or P.collinear(m[L[0]], m[L[1]], m[V]):
            for c in L:
                if c != V and c not in not_:
                    return c
    raise AssertionError(f"no point of the parallel through {V}")


def _d_half_options(t, X, Y, V, other, at=None):
    """The ways a parallelogram on XY with the corner V (at `at` when V is a point not yet taken) can be made:
    through X the parallel to YV, or through Y the parallel to XV, meeting the parallel through V and `other` at
    its fourth corner W. Each as (cost, S, T, W's place). A way is left out where W's place is a point of the
    figure, unless the figure knows that point on both straight lines (the parallel through S drawn already and
    marked there), or where W's place is on a drawn straight line not known to be the parallel through V
    (marking W would read an incidence no datum gives). The cost counts the coincidences the figure does not
    record that the way would make: drawn points within the margin of the new parallel (none where it is drawn
    already), and drawn points within the margin of W and drawn straight lines through it."""
    import solve as _s
    m = t.coords
    Vat = m[V] if at is None else at
    gap = lambda p, x, y: P.within_margin(_s._gap_deg(_s._line_gap(p, x, y), t.scale))
    top = next((L for L in t.lines if V in L and other in L), {V, other})
    have = t.__dict__.get("_d_pars", {})
    out = []
    for S, T in ((X, Y), (Y, X)):
        W = (m[S][0] + Vat[0] - m[T][0], m[S][1] + Vat[1] - m[T][1])
        line = have.get((S, frozenset((T, V)))) if at is None else None
        if line is not None and not (line["aux"] in m and t.points.get(line["aux"]) is line["K"]):
            line = None
        at_pt = P.place_of(W, m)
        if at_pt is not None:
            # the point there is the corner only where the parallel through S was drawn and marked there
            if line is None or not any(E.value["pt"] == at_pt for E, _ in line.get("met", [])):
                continue
            out.append((0, S, T, W))
            continue
        hit = t.on_drawn(V, other, W)
        if hit is not None and not any({x, y} <= top for _, x, y, r in t.objs if r is hit):
            continue
        # nor on any other drawn straight line that is not the parallel through V (the parallel through S, drawn
        # already, excepted): such a W lies where the figure has a coincidence no datum gives, as where the
        # parallel through S falls along a drawn straight line
        own = lambda x, y: line is not None and P.collinear(m[S], m[line["aux"]], m[x]) and P.collinear(m[S], m[line["aux"]], m[y])
        if any(not {x, y} <= top and not own(x, y) and
               (P.between(m[x], W, m[y]) if kind == "seg" else P.on_ray(W, m[x], m[y]))
               for kind, x, y, _ in t.objs):
            continue
        far = P.add_at(m[S], P.sub(Vat, m[T]), 1.0)
        on = 0 if line is not None else sum(1 for k, p in m.items() if k != S and gap(p, m[S], far))
        near = sum(1 for p in m.values() if not _s._apart(t, W, p))
        out.append((on + near + sum(1 for _, x, y, _ in t.objs if not {x, y} <= top and gap(W, m[x], m[y])), S, T, W))
    return out


def _d_half_pg(t, fp, X, Y, V, other, first):
    """The parallelogram on the base XY with the corner V, the triangle XYV its half: through `first` (X or Y,
    the end Euclid draws it through) the parallel to the side from the other end to V, meeting the parallel
    through V (the straight line through V and `other`, produced as need be) at the corner W; through the other
    end where Euclid's corner cannot be made or makes more coincidences (_d_half_options). Returns the
    parallelogram's step, its corners as I.35 and I.36 take them (X, Y, the corner over Y, the corner over X)
    and the step concluding it double of the triangle XYV; None where neither way can be made."""
    ways = sorted(_d_half_options(t, X, Y, V, other), key=lambda w: (w[0], w[1] != first))
    if not ways:
        return None
    S, T = ways[0][1:3]
    # through S the parallel to TV
    aux = _d_fresh(t, 1)
    line = _d_parallel_line(t, S, T, V, aux, meets=[(V, other)])
    W = _d_fresh(t, 1)
    Wr, f = _d_meet(t, S, line, V, other, W)
    W = Wr.value["pt"]
    pg = t.step("def.parallelogram_from", [_d_R(t, x) for x in (W, S, T, V)] + [f, fp],
                f"{W}{S} is parallel to {V}{T} and {W}{V} to {S}{T}: {W}{S}{T}{V} is a parallelogram")
    nm = P.one_fact(pg.value)[1]
    k = _d_i34(t, pg, nm, f"{nm} is a parallelogram: its diameter {S}{V} bisects it")
    h = _d_fact(k, eq([tri(W, S, V)], [tri(S, T, V)]))
    w = _d_split(t, [W, S, T, V], S, V, f"the diameter {S}{V} cuts {nm} into the triangles {W}{S}{V} and {S}{T}{V}")
    w = t.step("ax.subst", [w, h], f"put the triangle {X}{Y}{V} for its equal {W}{S}{V}: {nm} is double of the triangle {X}{Y}{V}",
               out=tri(W, S, V))
    corners = [X, Y, V, W] if S == X else [X, Y, W, V]
    return pg, corners, w


def _d_moved_vertex(t, fp, X, Y, V, other, first):
    """Where no parallelogram on XY with the corner V can be made (each of its two places for the fourth corner
    is a point of the figure not known to be there, or lies on a drawn straight line), the triangle XYV is first
    exchanged for an equal one: a point K is taken on the parallel through V, apart from the figure and where
    the parallelogram on XY with the corner K can be made, and the triangle XYK equals XYV (I.37, on the same
    base between the same parallels). Returns K, the step concluding XYV equal to XYK, and the parallelogram
    as _d_half_pg returns it."""
    import solve as _s
    m = t.coords
    d = P.sub(m[other], m[V])
    f = t.scale / _d_math.hypot(*d)
    gap = lambda p, x, y: P.within_margin(_s._gap_deg(_s._line_gap(p, x, y), t.scale))
    top = next((L for L in t.lines if V in L and other in L), {V, other})
    best = None
    for c in (0.73, -0.73, 1.19, -1.19, 0.41, -0.41, 1.61, -1.61, 2.3, -2.3):
        at = (m[V][0] + c * f * d[0], m[V][1] + c * f * d[1])
        if not all(_s._apart(t, at, p) for p in m.values()):
            continue
        # the triangle's sides KX, KY are drawn: they pass apart from the figure's other points
        if any(gap(p, m[e], at) and k != e for e in (X, Y) for k, p in m.items()):
            continue
        if any(not {x, y} <= top and gap(at, m[x], m[y]) for _, x, y, _ in t.objs):
            continue
        ways = _d_half_options(t, X, Y, V, other, at=at)
        if ways:
            cost = min(w[0] for w in ways)
            if best is None or cost < best[0]:
                best = (cost, at)
            if cost == 0:
                break
    assert best is not None, f"no place on the parallel through {V} for the vertex of a triangle on {X}{Y} equal to {X}{Y}{V}"
    at = best[1]
    K = _d_fresh(t)
    obj = _d_line_on(t, V, other, at)
    ends = [c for c in (obj.value.get("seg") or obj.value.get("ray")) if c not in (V, other)]
    Kr = t.step("g.point", [obj, _d_R(t, V), _d_R(t, other)] + [_d_R(t, c) for c in ends],
                f"take a point {K} on {V}{other}" + (" produced" if obj.value.get("ray") else "") +
                f": the triangle {X}{Y}{K} is to stand for {X}{Y}{V}", result=_d_pt(K, *at))
    _d_join(t, K, X)
    _d_join(t, K, Y)
    e = t.step("I.37", [fp, _d_R(t, X), _d_R(t, Y), _d_R(t, V), Kr],
               f"the triangles {X}{Y}{V} and {X}{Y}{K} are on the same base {X}{Y} and between the same parallels: they are equal")
    h = _d_half_pg(t, fp, X, Y, K, other, first)
    assert h is not None, f"the parallelogram on {X}{Y} with the corner {K} cannot be made"
    return K, e, h


@proof("I.37")
def i37(t, inputs, result):
    """Euclid I.37: ABC, DBC on the base BC between the parallels AD, BC. Through B draw BE parallel to CA and
    through C draw CF parallel to BD, meeting AD produced at E and F. EBCA and DBCF are parallelograms, equal
    (I.35, on the same base BC between the same parallels); the diameters AB, DC bisect them (I.34); so the
    triangles ABC, DBC, the halves of equals, are equal. Where the figure has a point at E's place or F's (or
    a drawn straight line through it) that it does not know to be there, the parallel is drawn through the
    base's other end instead."""
    fp, x, y, v1, v2 = inputs[:5]
    B, C, A, D = (r.value["pt"] for r in (x, y, v1, v2))
    h1 = _d_half_pg(t, fp, B, C, A, D, B)
    assert h1 is not None, f"no parallelogram on {B}{C} with the corner {A} can be made in this figure"
    h2 = _d_half_pg(t, fp, C, B, D, A, C)
    assert h2 is not None, f"no parallelogram on {B}{C} with the corner {D} can be made in this figure"
    (pg1, c1, w1), (pg2, c2, w2) = h1, h2
    n1, n2 = P.one_fact(pg1.value)[1], P.one_fact(pg2.value)[1]
    c = t.step("ax.common", [_d_R(t, B), _d_R(t, C)], f"{B}{C} is the base of both parallelograms")
    e = t.step("I.35", _d_i35_inputs(t, [c, fp, pg1, pg2] + [_d_R(t, k) for k in c1 + [B, C, c2[3], c2[2]]]),
               f"the parallelograms {n1} and {n2} are on the same base {B}{C} and between the same parallels: they are equal")
    e = t.step("ax.subst", [e, w1], f"{n1} is double of the triangle {A}{B}{C}", out=_d_quad(*n1))
    e = t.step("ax.subst", [e, w2], f"and {n2} double of the triangle {D}{B}{C}", out=_d_quad(*n2))
    return [t.step("ax.halves", [e], f"the halves of equals are equal: the triangle {A}{B}{C} equals the triangle {D}{B}{C}")]


@proof("I.38")
def i38(t, inputs, result):
    """Euclid I.38: ABC on BC and DEF on EF, BC equal to EF, in one straight line, between the parallels AD, BF.
    Through B draw BG parallel to CA and through F draw FH parallel to DE (B and F the bases' outer ends),
    meeting AD produced at G and H. GBCA and DEFH are parallelograms, equal (I.36, on equal bases between the
    same parallels); the diameters AB, DF bisect them (I.34); so the triangles, the halves of equals, are equal.
    Where G's place (or H's) is a point the figure does not know to be there, or on a drawn straight line, the
    parallel is drawn through the base's other end; where that place is taken too (the triangles share their
    vertex and the figure has points at both places), the triangle is first exchanged for an equal one whose
    vertex is a point taken on the parallel (I.37)."""
    fb, fp, x1, y1, x2, y2, v1, v2 = inputs[:8]
    B, C, E, F, A, D = (r.value["pt"] for r in (x1, y1, x2, y2, v1, v2))
    m = t.coords
    mid = lambda p, q: ((m[p][0] + m[q][0]) / 2, (m[p][1] + m[q][1]) / 2)
    # Euclid's figure: the parallels are drawn through the ends of the bases away from each other
    out1 = max((B, C), key=lambda p: P.dist(m[p], mid(E, F)))
    out2 = max((E, F), key=lambda p: P.dist(m[p], mid(B, C)))
    o1 = D if D != A else _d_top_other(t, fp, A)

    def half(X, Y, V, other, first):
        """The parallelogram double of the triangle XYV, or, where none can be made, of an equal triangle XYK."""
        h = _d_half_pg(t, fp, X, Y, V, other, first)
        if h is not None:
            return V, None, h
        return _d_moved_vertex(t, fp, X, Y, V, other, first)
    K1, m1, (pg1, c1, w1) = half(B, C, A, o1, out1)
    K2, m2, (pg2, c2, w2) = half(F, E, D, A if D != A else _d_top_other(t, fp, D, tuple(c1)), out2)
    n1, n2 = P.one_fact(pg1.value)[1], P.one_fact(pg2.value)[1]
    e = t.step("I.36", _d_i35_inputs(t, [fb, fp, pg1, pg2] + [_d_R(t, k) for k in c1 + [E, F, c2[3], c2[2]]]),
               f"the parallelograms {n1} and {n2} are on the equal bases {B}{C}, {E}{F} and between the same parallels: they are equal")
    e = t.step("ax.subst", [e, w1], f"{n1} is double of the triangle {K1}{B}{C}", out=_d_quad(*n1))
    e = t.step("ax.subst", [e, w2], f"and {n2} double of the triangle {K2}{E}{F}", out=_d_quad(*n2))
    e = t.step("ax.halves", [e], f"the halves of equals are equal: the triangle {K1}{B}{C} equals the triangle {K2}{E}{F}")
    if m1 is not None:
        e = t.step("ax.trans", [m1, e], f"and the triangle {A}{B}{C} equals {K1}{B}{C}: so it equals the triangle {K2}{E}{F}")
    if m2 is not None:
        e = t.step("ax.trans", [e, m2], f"and the triangle {D}{E}{F} equals {K2}{E}{F}: so the triangle {A}{B}{C} equals the triangle {D}{E}{F}")
    return [e]


# ---------------------------------------------------------------- I.39, I.40

def _d_converse(t, inputs, result, same):
    """Euclid I.39 (I.40): the equal triangles ABC, DBC on the same base BC (DCE on the equal base CE in one
    straight line), on the same side of it. AD is parallel to the base. For if not, through A draw AE
    parallel to the base, meeting BD (DE) at E, and join EC: the triangle EBC (ECE's like) equals ABC (I.37,
    I.38), and so equals DBC, the less the greater, which is impossible. Where E falls is read off the
    supposed figure: between the vertex and the base's end (Euclid's figure) or beyond the vertex."""
    f, fb = inputs[0], inputs[1]
    X1, Y1, X2, Y2, A, D = (r.value["pt"] for r in inputs[2:8])
    supposed = ["not", _d_par(A + D, X1 + Y1)]
    m = t.coords
    # the supposed figure: D drawn farther from the base than the parallel through A, so that the parallel
    # meets the straight line from the base's end to D between them (Euclid's figure)
    u = P.sub(m[Y1], m[X1])
    nrm = (-u[1], u[0])
    if P.dot(nrm, P.sub(m[A], m[X1])) < 0:
        nrm = (u[1], -u[0])
    k = 0.35 * abs(P.cross(u, P.sub(m[A], m[X1]))) / P.dot(u, u)
    fig = {n: _d_pt(n, *m[n]) for n in dict.fromkeys((X1, Y1, X2, Y2, A, D))}
    fig[D] = _d_pt(D, m[D][0] + k * nrm[0], m[D][1] + k * nrm[1])
    # the triangles' sides
    for a, b in ((X1, A), (Y1, A), (X2, D), (Y2, D), (X1, Y1), (X2, Y2)):
        fig["s" + a + b] = {"seg": "".join(sorted(a + b))}
    end = X2 if same else Y2           # the base's end joined to D whose straight line the parallel meets

    def argue(sub, s_, args):
        import solve as _s
        R = sub.points
        K = _d_fresh(sub, 1)
        line = _d_parallel_line(sub, A, X1, Y1, K, reason=f"through {A} draw {A}{K} parallel to {X1}{Y1}", meets=[(end, D)])
        Kr = line["K"]
        E = _d_fresh(sub, 1)
        with _d_reserving(sub, E):
            Er = _s.line_meet(sub, R[A], Kr, R[end], R[D], E)
        E = Er.value["pt"]
        pAE = sub.step("fig.par_on_line", [pick(Kr, _d_par(A + K, X1 + Y1)), R[A], Kr, Er], f"{E} is on the parallel through {A}, so {A}{E} is parallel to {X1}{Y1}")
        other = X2 if end == Y2 else Y2
        _d_join(sub, other, E)
        if same:
            e = sub.step("I.37", [pAE, R[X1], R[Y1], R[A], R[E]],
                         f"the triangles {A}{X1}{Y1} and {E}{X1}{Y1} are on the same base {X1}{Y1} and between the same parallels: they are equal")
        else:
            e = sub.step("I.38", [args[1], pAE, R[X1], R[Y1], R[X2], R[Y2], R[A], R[E]],
                         f"the triangles {A}{X1}{Y1} and {E}{X2}{Y2} are on the equal bases {X1}{Y1}, {X2}{Y2} and between the same parallels: they are equal")
        e = sub.step("ax.trans", [args[0], e], f"both equal the triangle {A}{X1}{Y1}: the triangle {D}{X2}{Y2} equals the triangle {E}{X2}{Y2}")
        sm = sub.coords
        if P.between(sm[end], sm[E], sm[D]):
            w = sub.step("fig.area_split_tri", [R[other], R[end], R[D], R[E]],
                         f"{E} is on {end}{D}: the triangle {D}{X2}{Y2} is made up of {E}{X2}{Y2} and {E}{D}{other}")
            w = sub.step("ax.whole_part_sum", [w], f"so the triangle {D}{X2}{Y2} is greater than its part {E}{X2}{Y2}")
            w = pick(w, gt([tri(D, X2, Y2)], [tri(E, X2, Y2)]))
            sub.step("ax.absurd", [e, w], f"the greater {D}{X2}{Y2} equal to the less {E}{X2}{Y2}, which is impossible")
        else:
            w = sub.step("fig.area_split_tri", [R[other], R[end], R[E], R[D]],
                         f"{D} is on {end}{E}: the triangle {E}{X2}{Y2} is made up of {D}{X2}{Y2} and {D}{E}{other}")
            w = sub.step("ax.whole_part_sum", [w], f"so the triangle {E}{X2}{Y2} is greater than its part {D}{X2}{Y2}")
            w = pick(w, gt([tri(E, X2, Y2)], [tri(D, X2, Y2)]))
            sub.step("ax.absurd", [e, w], f"the greater {E}{X2}{Y2} equal to the less {D}{X2}{Y2}, which is impossible")
    carried = [f] if same else [f, fb]
    n = t.suppose(supposed, fig, carried, f"suppose {A}{D} were not parallel to {X1}{Y1}", argue)
    return [t.step("ax.not_not", [n], f"so {A}{D} is parallel to {X1}{Y1}")]


@proof("I.39")
def i39(t, inputs, result):
    return _d_converse(t, inputs, result, True)


@proof("I.40")
def i40(t, inputs, result):
    return _d_converse(t, inputs, result, False)


# ---------------------------------------------------------------- I.41

@proof("I.41")
def i41(t, inputs, result):
    """Euclid I.41: the parallelogram ABCD and the triangle EBC on the base BC between the parallels BC, AE.
    Join AC: the triangle ABC equals EBC (I.37), and the diameter AC bisects ABCD (I.34); so ABCD is double of
    ABC, and so of EBC. Where E is a corner of the parallelogram, its own diameter does it."""
    fp, pg = inputs[:2]
    X, Y, Z, W = (r.value["pt"] for r in inputs[2:6])
    return [_d_i41_body(t, fp, pg, X, Y, Z, W, inputs[6].value["pt"])]


def _d_i41_body(t, fp, pg, X, Y, Z, W, V, corner=None):
    """I.41's proof on the parallelogram XYZW (XY its base, W next to X) and the triangle XYV: the diameter from
    the corner `corner` (W, Euclid's, unless given) cuts off a triangle on XY, equal to XYV (I.37)."""
    nm = P.one_fact(pg.value)[1]
    if corner is None:
        # Euclid's diameter is from W (I.37 is cited as one step, its own proof not written here); where the
        # triangle's vertex is the corner Z, the diameter from Z cuts off the triangle itself
        corner = Z if V == Z else W
    assert corner == Z or corner == W
    if corner == Z:
        k = _d_i34(t, pg, nm, f"{nm} is a parallelogram: its diameter {X}{Z} bisects it")
        h = _d_fact(k, eq([tri(X, Y, Z)], [tri(X, Z, W)]))
        w = _d_split(t, [X, Y, Z, W], X, Z, f"the diameter {X}{Z} cuts {nm} into the triangles {X}{Y}{Z} and {Z}{W}{X}")
        w = t.step("ax.subst", [w, h], f"put the triangle {X}{Y}{Z} for its equal {Z}{W}{X}: {nm} is double of the triangle {X}{Y}{Z}",
                   out=tri(X, Z, W))
    else:
        k = _d_i34(t, pg, nm, f"{nm} is a parallelogram: its diameter {W}{Y} bisects it")
        h = _d_fact(k, eq([tri(X, Y, W)], [tri(Y, Z, W)]))
        w = _d_split(t, [X, Y, Z, W], Y, W, f"the diameter {W}{Y} cuts {nm} into the triangles {W}{X}{Y} and {Y}{Z}{W}")
        w = t.step("ax.subst", [w, h], f"put the triangle {W}{X}{Y} for its equal {Y}{Z}{W}: {nm} is double of the triangle {W}{X}{Y}",
                   out=tri(Y, Z, W))
    if V == corner:
        return w
    e = t.step("I.37", [fp, _d_R(t, X), _d_R(t, Y), _d_R(t, corner), _d_R(t, V)],
               f"the triangles {corner}{X}{Y} and {V}{X}{Y} are on the same base {X}{Y} and between the same parallels: they are equal")
    w = t.step("ax.subst", [w, e], f"put the triangle {V}{X}{Y} for its equal {corner}{X}{Y}", out=tri(X, Y, corner))
    return t.step("ax.subst", [w, e], f"and again: {nm} is double of the triangle {V}{X}{Y}", out=tri(X, Y, corner))


# ---------------------------------------------------------------- I.43

@proof("I.43")
def i43(t, inputs, result):
    """Euclid I.43: in the parallelogram ABCD with the diameter AC, EH and FG the parallelograms about AC and
    BK, KD the complements. The diameter bisects each parallelogram (I.34): ABC equals ACD, AEK equals AHK
    and KFC equals KGC. So AEK with KFC equals AHK with KGC, and the complement BK which remains of ABC
    equals the complement KD which remains of ACD."""
    big, p1, p2 = inputs[:3]
    A, B, C, D, E, F, G, H, K = (r.value["pt"] for r in inputs[3:12])
    nb, n1, n2 = (P.one_fact(x.value)[1] for x in (big, p1, p2))
    k = _d_i34(t, big, nb, f"{nb} is a parallelogram: its diameter {A}{C} bisects it")
    k1 = _d_i34(t, p1, n1, f"{n1} is a parallelogram: its diameter {A}{K} bisects it")
    k2 = _d_i34(t, p2, n2, f"{n2} is a parallelogram: its diameter {K}{C} bisects it")
    e = _d_fact(k, eq([tri(A, B, C)], [tri(A, C, D)]))
    e1 = _d_fact(k1, eq([tri(A, E, K)], [tri(A, K, H)]))
    e2 = _d_fact(k2, eq([tri(K, F, C)], [tri(K, C, G)]))
    w1 = _d_split(t, [A, B, C], E, K, f"{E}{K} cuts the triangle {A}{B}{C} into the triangle {A}{E}{K} and the figure {E}{B}{C}{K}")
    w2 = _d_split(t, [E, B, C, K], K, F, f"{K}{F} cuts {E}{B}{C}{K} into the complement {E}{B}{F}{K} and the triangle {K}{F}{C}")
    w1 = t.step("ax.subst", [w1, w2], f"so the triangle {A}{B}{C} is {A}{E}{K}, the complement {E}{B}{F}{K} and {K}{F}{C} together",
                out=_d_quad(E, B, C, K))
    w3 = _d_split(t, [A, C, D], K, H, f"{K}{H} cuts the triangle {A}{C}{D} into the triangle {A}{K}{H} and the figure {H}{K}{C}{D}")
    w4 = _d_split(t, [H, K, C, D], K, G, f"{K}{G} cuts {H}{K}{C}{D} into the triangle {K}{C}{G} and the complement {H}{K}{G}{D}")
    w3 = t.step("ax.subst", [w3, w4], f"so the triangle {A}{C}{D} is {A}{K}{H}, the complement {H}{K}{G}{D} and {K}{C}{G} together",
                out=_d_quad(H, K, C, D))
    e = t.step("ax.subst", [e, w1], f"put its parts for the triangle {A}{B}{C}", out=tri(A, B, C))
    e = t.step("ax.subst", [e, w3], f"and for the triangle {A}{C}{D}", out=tri(A, C, D))
    a = t.step("ax.add", [e1, e2], f"the triangle {A}{E}{K} with {K}{F}{C} equals the triangle {A}{K}{H} with {K}{C}{G}",
               result=eq([tri(A, E, K), tri(K, F, C)], [tri(A, K, H), tri(K, C, G)]))
    return [t.step("ax.subtract", [e, a], f"take them away: the complement {E}{B}{F}{K} which remains equals the complement {H}{K}{G}{D}",
                   result=eq([_d_quad(E, B, F, K)], [_d_quad(H, K, G, D)]))]


# ---------------------------------------------------------------- shared constructions

def _d_free(t, rule, ins, name, reason, avoid=(), past=(), avoid_lines=(), away=None):
    """A construction whose point only names its line (P.FREE_ON), its point taken where the learner chooses:
    solve.free_point's rule (apart from every drawn point, the points in `avoid` and the lines in
    `avoid_lines`, beyond the points in `past`), tried at distances that are not simple multiples of the
    figure's lengths, so that the point does not fall where a later construction of the same proof puts one
    (the squares and parallelograms of I.46-I.47 put their corners at such multiples). `away` = (X, Y, Z): the
    point is taken on the side of the straight line XY away from Z."""
    import solve as _s
    vals = [x.value for x in ins]
    at0 = P.WANT[rule](vals, name)[0]
    o, ray = P.FREE_ON[rule]
    O = t.coords[vals[o]["pt"]]
    d = P.sub(at0, O)
    f = max(1.0, t.scale / _d_math.hypot(*d)) if _d_math.hypot(*d) > 0 else 1.0
    d = (d[0] * f, d[1] * f)
    ks = [1.37, 1.73, 1.19, 2.31, 2.83, 3.61] + ([] if ray else [-1.37, -1.73, -1.19, -2.31, -2.83, -3.61])
    others = list(t.coords.values()) + [a for a in avoid if a is not None]
    off = lambda at: all(not P.within_margin(_s._gap_deg(_s._line_gap(at, x, y), t.scale)) for x, y in avoid_lines)
    for k in ks:
        at = (O[0] + k * d[0], O[1] + k * d[1])
        if all(_s._apart(t, at, x) for x in others) and off(at) and \
                all(_d_math.dist(at, O) > _d_math.dist(x, O) for x in past) and \
                (away is None or _d_cross(t.coords[away[0]], t.coords[away[1]], at) *
                 _d_cross(t.coords[away[0]], t.coords[away[1]], t.coords[away[2]]) < 0):
            return t.tool(rule, ins, name, reason, at=at)
    raise AssertionError(f"{rule}: no place on the line apart from the figure")


def _d_cross(a, b, p):
    """Which side of ab the place p is (the sign); where the learner chooses to put a point, not a reading."""
    return P.cross(P.sub(b, a), P.sub(p, a))


def _d_parallel_line(t, Pn, An, Bn, name, avoid=(), reason=None, meets=()):
    """Through P draw a straight line parallel to AB (I.31): the point `name` names it, taken apart from where
    the line will meet the straight lines `meets` (pairs of points) and from those lines (solve.parallel_meet's
    rule). Returns the line as solve.parallel_meet takes it."""
    import solve as _s
    m = t.coords
    # drawn once: a proof that needs a parallel through P to AB drawn already in the figure (by an earlier
    # proposition's proof) uses it
    have = t.__dict__.setdefault("_d_pars", {})
    key = (Pn, frozenset((An, Bn)))
    if key in have and have[key]["aux"] in t.coords and t.points.get(have[key]["aux"]) is have[key]["K"]:
        return have[key]
    k0 = P.WANT["c.I31.line"]([t.points[Pn].value, t.points[An].value, t.points[Bn].value], name)[0]
    hits = [_s._line_meet(m[Pn], k0, m[c], m[d])[0] for c, d in meets]
    K = _d_free(t, "c.I31.line", [_d_R(t, Pn), _d_R(t, An), _d_R(t, Bn)], name,
                reason or f"through {Pn} draw a straight line parallel to {An}{Bn}",
                avoid=list(avoid) + [h for h in hits if h],
                avoid_lines=[(m[c], m[d]) for c, d in meets])
    have[key] = {"K": K, "aux": name, "fact": pick(K, _d_par(Pn + name, An + Bn)), "rays": {}, "AB": (An, Bn), "met": []}
    return have[key]


def _d_line_on(t, X, Y, at, towards=""):
    """A drawn straight line of the line XY on which the place `at` lies, drawing only what is needed: a straight
    line drawn already is used only where it is known to be of the line XY (one the trace holds X and Y on), never
    one that only lies along it in the figure; else XY is joined, or a drawn part of it produced beyond its end
    towards `at` (solve.line_through, without reading an incidence the trace does not hold)."""
    m = t.coords
    known = [L for L in t.lines if X in L and Y in L]
    ok = lambda a, b: {a, b} == {X, Y} or any(a in L and b in L for L in known)
    for kind, a, b, ref in t.objs:
        if not ok(a, b):
            continue
        if kind == "seg" and (P.between(m[a], at, m[b]) or P.same_place(at, m[a]) or P.same_place(at, m[b])):
            return ref
        if kind == "ray" and (P.on_ray(at, m[a], m[b]) or P.same_place(at, m[a])):
            return ref
    if P.between(m[X], at, m[Y]):
        return t.step("g.join", [t.points[X], t.points[Y]], f"join {X}{Y}")
    best = None
    for kind, a, b, _ in t.objs:
        if kind != "seg" or not ok(a, b):
            continue
        for u, w in ((a, b), (b, a)):
            if P.on_ray(at, m[u], m[w]) and not P.between(m[u], at, m[w]):
                if best is None or P.dist(m[w], at) < P.dist(m[best[1]], at):
                    best = (u, w)
    if best is None:
        best = (X, Y) if P.on_ray(at, m[X], m[Y]) else (Y, X)
    u, w = best
    return t.produce(t.points[u], t.points[w], f"produce {u}{w} beyond {w}{towards}")


def _d_meet(t, Pn, line, Cn, Dn, name):
    """The parallel `line` through P meets the straight line CD at the new point `name`: where it meets them is
    read (rec.meets), or, beyond both, shown by Postulate 5 (solve.post5_meets); each line is drawn as far as
    that needs and the point marked. Returns the point and the fact that P and it are on the parallel."""
    import solve as _s
    m, R_ = t.coords, t.points
    aux = line["aux"]
    at = _s._line_meet(m[Pn], m[aux], m[Cn], m[Dn])[0]
    for E, f in line.get("met", []):
        if P.same_place(at, m[E.value["pt"]]):
            # the parallel was drawn to this point already
            return E, f
    old = next((c for c in (Cn, Dn) if P.same_place(at, m[c])), None)
    s1 = P._place_on(at, m[Pn], m[aux], Pn, aux)
    s2 = P._place_on(at, m[Cn], m[Dn], Cn, Dn)
    if s1.startswith("beyond") and s2.startswith("beyond"):
        _s.post5_meets(t, R_[Pn], line["K"], R_[Cn], R_[Dn], at)
    else:
        w = t.step("rec.meets", [R_[Pn], line["K"], R_[Cn], R_[Dn]], "",
                   decision=(P.meets_options(Pn, aux, Cn, Dn),
                             f"where the straight line {Pn}{aux} meets the straight line {Cn}{Dn}: between {Pn} and {aux}, beyond {aux}, beyond {Pn} or at either, and between {Cn} and {Dn}, beyond either end or at either")).value
        t.steps[-1]["reason"] = f"the straight line {Pn}{aux} meets {Cn}{Dn} {w}"
    o1 = _d_line_on(t, Pn, aux, at, f", towards {Cn}{Dn}")
    if old is not None:
        # the parallel meets CD at its end, a point drawn already: it keeps its one name
        E = R_[old]
    else:
        o2 = _d_line_on(t, Cn, Dn, at)
        ends = [k for o in (o1, o2) for k in (o.value.get("seg") or o.value.get("ray") or [])]
        extra = [R_[k] for k in dict.fromkeys(ends) if k not in (Pn, aux, Cn, Dn)]
        E = t.step("g.mark", [o1, o2, R_[Pn], line["K"], R_[Cn], R_[Dn]] + extra, f"mark {name} where it meets {Cn}{Dn}",
                   result=_d_pt(name, *at))
    name = E.value["pt"]
    f = t.step("fig.par_on_line", [line["fact"], R_[Pn], line["K"], E], f"{name} is on the parallel through {Pn}, so {Pn}{name} is parallel to {line['AB'][0]}{line['AB'][1]}")
    line.setdefault("met", []).append((E, f))
    return E, f


def _d_placed(t, result):
    """A construction's points are where the construction states them."""
    for k, at in result["points"].items():
        assert P.same_place(t.coords[k], tuple(at)), f"{k} is not where the construction puts it"


# ---------------------------------------------------------------- I.46

@proof("c.I46")
def c_i46(t, inputs, result):
    """Euclid I.46: on AB. Draw AC at right angles to AB from A (I.11) and cut off AD equal to AB (the circle
    with centre A and distance AB); through D draw DE parallel to AB and through B draw BE parallel to AD
    (I.31). ADEB is a parallelogram, so AB equals DE and AD equals BE (I.34): its four sides are equal. AD
    falls on the parallels AB, DE, so the angles BAD, ADE together equal two right angles (I.29), and BAD is
    right, so ADE is right; the opposite angles are equal (I.34), so all four are right: ADEB is a square."""
    a, b = inputs
    A, B = a.value["pt"], b.value["pt"]
    X, Y = list(result["points"])
    with _d_reserving(t, X + Y):
        return _d_i46(t, a, b, A, B, X, Y, result)


def _d_i46(t, a, b, A, B, X, Y, result):
    Xat, Yat = tuple(result["points"][X]), tuple(result["points"][Y])
    K = _d_fresh(t, 1)
    Kr = _d_free(t, "c.I11", [a, a, b], K, f"at {A} draw {A}{K} at right angles to {A}{B}", avoid=[Yat], past=[Yat])
    right = pick(Kr, eq([ang(B, A, K)], ["R"]))
    import solve as _s
    jK = _s.line_through(t, a, Kr, Yat)
    circ = t.step("g.circle", [a, b], f"with centre {A} and distance {A}{B} describe a circle")
    ends = [c for c in (jK.value.get("seg") or jK.value.get("ray")) if c not in (A, B)]
    Yr = t.step("g.mark", [circ, jK, a, b] + [_d_R(t, c) for c in ends], f"mark {Y} where the circle meets {A}{K}: cut off {A}{Y} equal to {A}{B}",
                result=_d_pt(Y, *Yat))
    eY = t.step("def.circle", [circ, a, b, Yr], f"{A}{Y} is drawn from the centre to the circle, so it equals {A}{B}")
    s = t.step("fig.same_angle", [Kr, a, b, Yr], f"{Y} is on {A}{K}, so the angle {B}{A}{Y} is the angle {B}{A}{K}")
    rA = t.step("ax.trans", [s, right], f"so the angle {B}{A}{Y} is a right angle")
    L = _d_fresh(t, 1)
    lB = _d_parallel_line(t, B, A, Y, L, avoid=[Xat], reason=f"through {B} draw a straight line parallel to {A}{Y}")
    M = _d_fresh(t, 1)
    lY = _d_parallel_line(t, Y, A, B, M, avoid=[Xat], reason=f"through {Y} draw a straight line parallel to {A}{B}", meets=[(B, L)])
    Xr, pYX = _d_meet(t, Y, lY, B, L, X)
    assert Xr.value["pt"] == X
    pBX = t.step("fig.par_on_line", [lB["fact"], _d_R(t, B), lB["K"], Xr], f"{X} is on the parallel through {B}, so {B}{X} is parallel to {A}{Y}")
    _d_placed(t, result)
    pg = t.step("def.parallelogram_from", [a, b, Xr, Yr, pYX, pBX],
                f"{A}{B} is parallel to {Y}{X} and {A}{Y} to {B}{X}: {A}{B}{X}{Y} is a parallelogram")
    k = _d_i34(t, pg, P.one_fact(pg.value)[1], f"{A}{B}{X}{Y} is a parallelogram: its opposite sides and angles are equal")
    eX = _d_fact(k, eq([seg(A, B)], [seg(X, Y)]))
    eB = _d_fact(k, eq([seg(A, Y)], [seg(B, X)]))
    i29 = t.step("I.29.int", [pYX, a, b, Yr, Xr, a, Yr],
                 f"{A}{Y} falls on the parallels {A}{B}, {Y}{X}: the angles {B}{A}{Y}, {A}{Y}{X} together equal two right angles")
    w = t.step("ax.subst", [i29, rA], f"and {B}{A}{Y} is a right angle", out=ang(B, A, Y))
    rY = t.step("ax.cancel", [w], f"so the angle {A}{Y}{X} is a right angle")
    rX = t.step("ax.trans", [_d_fact(k, eq([ang(Y, A, B)], [ang(B, X, Y)])), rA],
                f"the opposite angles {B}{X}{Y}, {Y}{A}{B} are equal: {B}{X}{Y} is a right angle")
    rB = t.step("ax.trans", [_d_fact(k, eq([ang(A, B, X)], [ang(X, Y, A)])), rY],
                f"the opposite angles {A}{B}{X}, {X}{Y}{A} are equal: {A}{B}{X} is a right angle")
    sq_ = t.step("def.square_from", [a, b, Xr, Yr, eY, eX, eB, rA, rB, rX, rY],
                 f"{A}{B}{X}{Y} has its four sides equal and its four angles right angles: it is a square")
    return [sq_]


# ---------------------------------------------------------------- the lemmas on squares

def _d_lemma(t, name, inputs, reason):
    """A lemma used as a whole inside the proof of another lemma, with its proof written
    beneath (t.use). trace.book_order puts every lemma after I.48, so a step citing one there is refused; the
    lemmas on squares depend only on I.46-I.47 (lem.sq_of_equal on I.46, lem.equal_squares on I.47 and
    lem.sq_of_equal), so no proof that uses one assumes what it proves."""
    result = P.PRODUCTIONS[name]["run"]([i.value for i in inputs])
    with t.use(name, reason):
        # the lemma's proof is written on its own figure, as a cited proposition's is (Trace._cite)
        saved = t._enter_figure(inputs, result, rule=name)
        try:
            refs = _d_PROOFS[name](t, list(inputs), result)
        finally:
            t._leave_figure(saved, result)
    assert len(refs) == 1 and refs[0].value == result, f"{name}: the proof does not conclude {result}"
    return refs[0]


def _d_square_corners(nm, X, Y):
    """The corners of the square named nm in order round it from X, with Y next."""
    i = nm.index(X)
    if nm[(i + 1) % 4] == Y:
        return [nm[(i + k) % 4] for k in range(4)]
    assert nm[(i - 1) % 4] == Y
    return [nm[(i - k) % 4] for k in range(4)]


def _d_sq_fact(t, s, f):
    return t.step("def.square", [s], "", result=f)


def _d_squares_equal(t, s1, c1, s2, c2, e):
    """Two squares on equal straight lines are equal: c1 = P1 P2 P3 P4 and c2 = Q1 Q2 Q3 Q4 their corners in
    order, e the fact P1P2 = Q1Q2 (None where they are one straight line). The diameters P1P3, Q1Q3 cut each
    into two triangles with two sides equal to the side and a right angle between them; these are equal each
    to each (I.4), and so are the squares, the wholes."""
    P1, P2, P3, P4 = c1
    Q1, Q2, Q3, Q4 = c2
    n1, n2 = "".join(c1), "".join(c2)

    def side(s, nm, x, y, a, b):
        r = _d_sq_fact(t, s, eq([seg(x, y)], [seg(a, b)]))
        t.steps[-1]["reason"] = f"{nm} is a square: its side {x}{y} equals its side {a}{b}"
        return r

    def right(s, nm, x, v, y):
        r = _d_sq_fact(t, s, eq([ang(x, v, y)], ["R"]))
        t.steps[-1]["reason"] = f"{nm} is a square: its angle {x}{v}{y} is a right angle"
        return r
    if e is None:
        e = t.step("ax.common", [_d_R(t, P1), _d_R(t, P2)], f"{P1}{P2} is a side of both squares")

    def equal(x, y, a, b):
        """xy (a side of the first square) equals ab (a side of the second)."""
        w = side(s1, n1, x, y, P1, P2) if {x, y} != {P1, P2} else None
        z = side(s2, n2, a, b, Q1, Q2) if {a, b} != {Q1, Q2} else None
        r = e
        if w is not None:
            r = t.step("ax.trans", [w, r], f"so {x}{y} equals {Q1}{Q2}" if {Q1, Q2} != {P1, P2} else f"so {x}{y} equals {P1}{P2}")
        if z is not None:
            r = t.step("ax.trans", [r, z], f"so {x}{y} equals {a}{b}")
        return r

    def angles(x, v, y, a, w, b):
        return t.step("ax.trans", [right(s1, n1, x, v, y), right(s2, n2, a, w, b)],
                      f"the right angles {x}{v}{y} and {a}{w}{b} are equal")
    k1 = t.step("I.4", [e, equal(P2, P3, Q2, Q3), angles(P1, P2, P3, Q1, Q2, Q3)],
                f"{P2}{P1}, {P2}{P3} equal {Q2}{Q1}, {Q2}{Q3} and contain equal angles: the triangle {P1}{P2}{P3} equals the triangle {Q1}{Q2}{Q3}")
    k2 = t.step("I.4", [equal(P4, P1, Q4, Q1), equal(P4, P3, Q4, Q3), angles(P1, P4, P3, Q1, Q4, Q3)],
                f"{P4}{P1}, {P4}{P3} equal {Q4}{Q1}, {Q4}{Q3} and contain equal angles: the triangle {P1}{P4}{P3} equals the triangle {Q1}{Q4}{Q3}")
    t1 = _d_fact(k1, eq([tri(P1, P2, P3)], [tri(Q1, Q2, Q3)]))
    t2 = _d_fact(k2, eq([tri(P1, P4, P3)], [tri(Q1, Q4, Q3)]))
    a = t.step("ax.add", [t1, t2], f"add the equal triangles",
               result=eq([tri(P1, P2, P3), tri(P1, P4, P3)], [tri(Q1, Q2, Q3), tri(Q1, Q4, Q3)]))
    w1 = _d_split(t, c1, P1, P3, f"the diameter {P1}{P3} cuts the square {n1} into the triangles {P1}{P2}{P3} and {P3}{P4}{P1}")
    w2 = _d_split(t, c2, Q1, Q3, f"the diameter {Q1}{Q3} cuts the square {n2} into the triangles {Q1}{Q2}{Q3} and {Q3}{Q4}{Q1}")
    w = t.step("ax.trans", [w1, a], f"so the square {n1} equals the triangles {Q1}{Q2}{Q3} and {Q3}{Q4}{Q1} together")
    return t.step("ax.trans", [w, w2], f"that is, the square {n1} equals the square {n2}")


def _d_i46_tool(t, first, second, names, reason):
    """Describe the square on the straight line from `first` to `second` (I.46), its points named `names`, and
    keep it, so that a later step of the same figure that needs the square on that straight line uses it."""
    r = t.tool("c.I46", [_d_R(t, first), _d_R(t, second)], names, reason)
    t.__dict__.setdefault("_d_squares", {})[frozenset((first, second))] = (r, first, second, names[0], names[1])
    return r


def _d_square_had(t, X, Y):
    """The square on XY described before in the figure being worked in, or None: one described in a cited
    proof's figure that has ended is not in it, though a point of this figure may now have one of its names."""
    have = t.__dict__.get("_d_squares", {}).get(frozenset((X, Y)))
    if have is None:
        return None
    r = have[0]
    ats = r.value["points"]
    if all(k in t.coords and P.same_place(t.coords[k], tuple(ats[k])) for k in ats) and \
            all(k in t.coords for k in (X, Y)):
        return have
    return None


def _d_describe(t, X, Y, reason):
    """Describe a square on XY (I.46), on the side where its corners fall on no point drawn already (a square on
    XY described before in the same proof is there). Returns the step, its corners from X, Y (X, Y, the corner
    next to Y, the corner next to X) and the step stating it is the square on XY."""
    have = _d_square_had(t, X, Y)
    if have is not None:
        # the square on XY is described already in this figure
        r, first, second, m, n = have
    else:
        m, n = _d_fresh(t, 2)
        c = t.coords
        def free(a, b, sides):
            at = P.WANT["c.I46"]([t.points[a].value, t.points[b].value], m + n)[0]
            if any(P.place_of(tuple(p), c) is not None for p in at.values()):
                return False
            # a drawn straight line along a side of the square from XY: the side's points would lie on it, a
            # coincidence the square's construction does not know (c.I46 there needs a proof of it)
            along = lambda u, w, x, y: P.collinear(c[u], w, c[x]) and P.collinear(c[u], w, c[y]) and \
                any(P.dot(P.sub(c[p], c[u]), P.sub(w, c[u])) > P.EPS for p in (x, y))
            return not sides or not any(along(u, tuple(at[w]), x, y) for u, w in ((a, n), (b, m)) for _, x, y, _ in t.objs)
        first, second = next(((p, q) for sides in (True, False) for p, q in ((X, Y), (Y, X)) if free(p, q, sides)), (X, Y))
        r = _d_i46_tool(t, first, second, m + n, reason)
    # m is next to the second point, n next to the first
    corners = [X, Y, m, n] if first == X else [X, Y, n, m]
    d = t.step("def.square_on", [r, _d_R(t, first), _d_R(t, second)], f"the square described on {X}{Y} is the square on {X}{Y}")
    return r, corners, d


@proof("lem.square_figure")
def lem_square_figure(t, inputs, result):
    """A square figure is the square on its side: the square XYZW is equal to the square described on XY
    (I.46), which is what "the square on XY" names; for the diameters cut the two into triangles equal each
    to each (I.4)."""
    s, x, y = inputs
    X, Y = x.value["pt"], y.value["pt"]
    nm = P.one_fact(s.value)[1]
    c1 = _d_square_corners(nm, X, Y)
    m = t.coords
    # describe the square on XY on the side away from the given one
    left = P.cross(P.sub(m[Y], m[X]), P.sub(m[c1[2]], m[X])) > 0
    p_, q_ = _d_fresh(t, 2)
    first, second = (Y, X) if left else (X, Y)
    r = t.tool("c.I46", [_d_R(t, first), _d_R(t, second)], p_ + q_, f"on {X}{Y} describe a square, on the side away from {nm}")
    c2 = [X, Y, p_, q_] if first == X else [X, Y, q_, p_]
    d = t.step("def.square_on", [r, _d_R(t, first), _d_R(t, second)], f"the square described on {X}{Y} is the square on {X}{Y}")
    w = _d_squares_equal(t, s, c1, _d_fact(r, P.facts_of(r.value)[0]), c2, None)
    return [t.step("ax.trans", [w, d], f"so the square {nm} is the square on {X}{Y}")]


@proof("lem.sq_of_equal")
def lem_sq_of_equal(t, inputs, result):
    """Squares on equal straight lines are equal: describe the squares on AB and CD (I.46); their diameters cut
    them into triangles equal each to each (I.4), so they are equal."""
    e = inputs[0]
    x, y = P._match_sides(P.one_fact(e.value))
    A, B = P.letters(x)
    C, D = P.letters(y)
    if x == y:
        return [t.step("ax.common_square", [_d_R(t, A), _d_R(t, B)], f"the square on {A}{B} is the square on {A}{B}")]
    return [_d_sq_of_equal(t, e, _d_describe(t, A, B, f"on {A}{B} describe the square"),
                           _d_describe(t, C, D, f"on {C}{D} describe the square"))]


def _d_sq_of_equal(t, e, q1, q2):
    """The squares q1, q2 (each as _d_describe returns it) on the equal straight lines of `e` are equal."""
    (r1, c1, d1), (r2, c2, d2) = q1, q2
    A, B = c1[:2]
    C, D = c2[:2]
    w = _d_squares_equal(t, _d_fact(r1, P.facts_of(r1.value)[0]), c1, _d_fact(r2, P.facts_of(r2.value)[0]), c2, e)
    w = t.step("ax.trans", [d1, w], f"so the square on {A}{B} equals the square {''.join(c2)}")
    return t.step("ax.trans", [w, d2], f"which is the square on {C}{D}")


def _d_greater_square(t, fact, carried):
    """Inside a supposition: `fact` (supposed) says BA is greater than CD; reach the square on BA greater than
    the square on CD, against `carried`, which says they are equal. From BA cut off BE equal to CD (I.3); at
    E draw EK at right angles to BA (I.11); the circle with centre B and distance BA meets EK at P, so BP
    equals BA. BEP is right-angled at E, so the square on BP is the squares on BE, EP (I.47), greater than the
    square on BE; and these are the squares on BA, CD (lem.sq_of_equal)."""
    f = fact.value
    (big,), (small,) = f[1], f[2]
    bl, sl = P.letters(big), P.letters(small)
    b = next((c for c in bl if c in sl), bl[0])
    a = bl.replace(b, "", 1)
    c, d = (b, sl.replace(b, "", 1)) if b in sl else (sl[0], sl[1])
    R = t.points
    E = _d_fresh(t, 1)
    Er = t.tool("c.I3.on", [R[a], R[b], R[c], R[d], fact], E, f"from {b}{a} cut off {b}{E} equal to {c}{d}")
    m = t.coords
    BA, BE = _d_math.dist(m[b], m[a]), _d_math.dist(m[b], m[E])
    K = _d_fresh(t, 1)
    at0 = P.WANT["c.I11"]([Er.value, R[b].value, R[a].value], K)[0]
    u = P.sub(at0, m[E])
    h = _d_math.sqrt(BA * BA - BE * BE) / _d_math.hypot(*u)
    P0 = (m[E][0] + h * u[0], m[E][1] + h * u[1])
    Kr = _d_free(t, "c.I11", [Er, R[b], R[a]], K, f"at {E} draw {E}{K} at right angles to {b}{a}", avoid=[P0], past=[P0])
    jK = t.step("g.join", [Er, Kr], f"join {E}{K}")
    circ = t.step("g.circle", [R[b], R[a]], f"with centre {b} and distance {b}{a} describe a circle")
    Pn = _d_fresh(t, 1)
    Pr = t.step("g.mark", [circ, jK, R[b], R[a], Er, Kr], f"mark {Pn} where the circle meets {E}{K}", result=_d_pt(Pn, *P0))
    eP = t.step("def.circle", [circ, R[b], R[a], Pr], f"{b}{Pn} is drawn from the centre to the circle, so it equals {b}{a}")
    t.step("g.join", [R[b], Pr], f"join {b}{Pn}")
    s = t.step("fig.same_angle", [Kr, Er, R[b], Pr], f"{Pn} is on {E}{K}, so the angle {b}{E}{Pn} is the angle {b}{E}{K}")
    r = t.step("ax.trans", [s, pick(Kr, eq([ang(b, E, K)], ["R"]))], f"so the angle {b}{E}{Pn} is a right angle")
    q = t.step("I.47", [r], f"{b}{E}{Pn} is right-angled at {E}: the square on {b}{Pn} equals the squares on {b}{E} and {E}{Pn}")
    w = t.step("ax.whole_part_sum", [q], f"so the square on {b}{Pn} is greater than the square on {b}{E}, the whole than its part")
    w = pick(w, gt([P.sq(b, Pn)], [P.sq(b, E)]))
    s1 = _d_lemma(t, "lem.sq_of_equal", [eP], f"{b}{Pn} equals {b}{a}, so the squares on them are equal")
    s2 = _d_lemma(t, "lem.sq_of_equal", [_d_fact(Er, P.facts_of(Er.value)[0])], f"{b}{E} equals {c}{d}, so the squares on them are equal")
    w = t.step("ax.subst", [w, s1], f"put the square on {b}{a} for the square on {b}{Pn}", out=P.sq(b, Pn))
    w = t.step("ax.subst", [w, s2], f"and the square on {c}{d} for the square on {b}{E}: the square on {b}{a} is greater than the square on {c}{d}",
               out=P.sq(b, E))
    t.step("ax.absurd", [carried, w], f"but the squares on {b}{a} and {c}{d} are equal: impossible")


@proof("lem.equal_squares")
def lem_equal_squares(t, inputs, result):
    """Equal squares stand on equal straight lines: AB is neither greater than CD nor less, for the greater
    straight line has the greater square."""
    e = inputs[0]
    x, y = P._match_sides(P.one_fact(e.value))
    l1, l2 = P.letters(x), P.letters(y)
    if x == y:
        return [t.step("ax.common", [_d_R(t, l1[0]), _d_R(t, l1[1])], f"{l1} is {l1}")]
    m = t.coords
    ns = list(dict.fromkeys(l1 + l2))

    def figure(big, small):
        # the supposed figure: the same points, the straight line supposed the greater drawn so, by moving its
        # end that is not on the other line
        f_ = {n: _d_pt(n, *m[n]) for n in ns}
        p, q = (big[0], big[1]) if big[1] not in small else (big[1], big[0])
        L = 1.6 * _d_math.dist(m[small[0]], m[small[1]])
        dv = P.sub(m[q], m[p])
        k = L / _d_math.hypot(*dv)
        f_[q] = _d_pt(q, m[p][0] + k * dv[0], m[p][1] + k * dv[1])
        for a_, b_ in (big, small):
            f_["s" + a_ + b_] = {"seg": "".join(sorted(a_ + b_))}
        return f_

    def argue(sub, s_, args):
        _d_greater_square(sub, s_, args[0])
    n1 = t.suppose(gt([seg(*l1)], [seg(*l2)]), figure(l1, l2), [e], f"suppose {l1} were greater than {l2}", argue)
    n2 = t.suppose(gt([seg(*l2)], [seg(*l1)]), figure(l2, l1), [e], f"suppose {l2} were greater than {l1}", argue)
    return [t.step("ax.trichotomy.eq", [n1, n2], f"{l1} is neither greater nor less than {l2}: they are equal")]


# ---------------------------------------------------------------- I.47

def _d_square_out(t, Pn, Qn, away, reason):
    """Describe the square on PQ (I.46) on the side of PQ away from the point `away`. Returns the step, the
    corners from P, Q (P, Q, the corner next to Q, the corner next to P) and the step stating it is the square
    on PQ."""
    m = t.coords
    left = P.cross(P.sub(m[Qn], m[Pn]), P.sub(m[away], m[Pn])) > 0
    first, second = (Qn, Pn) if left else (Pn, Qn)
    have = _d_square_had(t, Pn, Qn)
    if have is not None and have[1] == first:
        # described already, on that side
        r, _, _, x, y = have
    else:
        x, y = _d_fresh(t, 2)
        r = _d_i46_tool(t, first, second, x + y, reason)
    # x is next to the second point, y next to the first
    c = [Pn, Qn, y, x] if left else [Pn, Qn, x, y]
    d = t.step("def.square_on", [r, _d_R(t, first), _d_R(t, second)], f"the square described on {Pn}{Qn} is the square on {Pn}{Qn}")
    return r, c, d


def _d_sq_pg(t, s, c):
    """The square s (its corners c in order) is a parallelogram: each side falls on the two sides next to it
    making the interior angles two right angles, so the opposite sides are parallel (I.28). Returns the
    parallelogram's step and the parallels c0c3 | c1c2 and c0c1 | c3c2."""
    c0, c1, c2, c3 = c
    nm = "".join(c)

    def right(x, v, y):
        r = _d_sq_fact(t, s, eq([ang(x, v, y)], ["R"]))
        t.steps[-1]["reason"] = f"{nm} is a square: its angle {x}{v}{y} is a right angle"
        return r
    r0, r1, r3 = right(c3, c0, c1), right(c0, c1, c2), right(c0, c3, c2)
    a = t.step("ax.add", [r0, r1], f"so the angles {c3}{c0}{c1}, {c0}{c1}{c2} together equal two right angles",
               result=eq([ang(c3, c0, c1), ang(c0, c1, c2)], ["R", "R"]))
    p1 = t.step("I.28.int", [a] + [_d_R(t, k) for k in (c0, c3, c1, c2, c0, c1)],
                f"{c0}{c1} falls on {c0}{c3} and {c1}{c2} making the interior angles on one side two right angles: {c0}{c3} is parallel to {c1}{c2}")
    a = t.step("ax.add", [r0, r3], f"and the angles {c1}{c0}{c3}, {c0}{c3}{c2} together equal two right angles",
               result=eq([ang(c1, c0, c3), ang(c0, c3, c2)], ["R", "R"]))
    p2 = t.step("I.28.int", [a] + [_d_R(t, k) for k in (c0, c1, c3, c2, c0, c3)],
                f"{c0}{c3} falls on {c0}{c1} and {c3}{c2} making the interior angles on one side two right angles: {c0}{c1} is parallel to {c3}{c2}")
    pg = t.step("def.parallelogram_from", [_d_R(t, k) for k in c] + [p2, p1], f"both pairs of opposite sides of {nm} are parallel: it is a parallelogram")
    return pg, p1, p2


@proof("I.47")
def i47(t, inputs, result):
    """Euclid I.47: ABC right-angled at A. On BC, BA, AC describe the squares BDEC, ABFG, ACKH (I.46), and
    through A draw AL parallel to BD (I.31), meeting BC at M and DE at L. BAC and BAG are right, so CA, AG are
    in one straight line (I.14), and so are BA, AH. The angle DBA equals FBC (each a right angle with ABC
    added), and DB, BA equal CB, BF, so the triangle ABD equals FBC (I.4). The parallelogram BDLM is double of
    ABD, being on the same base BD and between the same parallels BD, AL (I.41); the square ABFG is double of
    FBC, on the base FB between the parallels FB, GC. So BDLM equals ABFG; in the same way CELM equals ACKH;
    so the whole square BDEC equals the squares ABFG, ACKH; and these are the squares on BC, BA, AC."""
    f = inputs[0]
    x, y = P._match_sides(P.one_fact(f.value))
    B, A, C = P.letters(x if y == "R" else y)
    rA = f
    s1, (_, _, D, E), d1 = _d_square_out(t, C, B, A, f"on {B}{C} describe a square, on the side away from {A}")
    # corners of the square on BC from B: B, D (next to B), E, C
    s2, (_, _, F, G), d2 = _d_square_out(t, A, B, C, f"on {B}{A} describe a square, on the side away from {C}")
    s3, (_, _, K, H), d3 = _d_square_out(t, A, C, B, f"on {A}{C} describe a square, on the side away from {B}")
    sq1, sq2, sq3 = (_d_fact(r, P.facts_of(r.value)[0]) for r in (s1, s2, s3))
    cBC, cAB, cAC = [B, D, E, C], [A, B, F, G], [A, C, K, H]
    # through A the parallel to BD, meeting BC at M and DE at L
    aux = _d_fresh(t, 1)
    line = _d_parallel_line(t, A, B, D, aux, meets=[(B, C), (D, E)])
    Mn = _d_fresh(t, 1)
    Mr, pAM = _d_meet(t, A, line, B, C, Mn)
    Ln = _d_fresh(t, 1)
    Lr, pAL = _d_meet(t, A, line, D, E, Ln)
    def right(s, nm, x, v, y):
        r = _d_sq_fact(t, s, eq([ang(x, v, y)], ["R"]))
        t.steps[-1]["reason"] = f"{nm} is a square: its angle {x}{v}{y} is a right angle"
        return r

    def side(s, nm, x, y, a, b):
        r = _d_sq_fact(t, s, eq([seg(x, y)], [seg(a, b)]))
        t.steps[-1]["reason"] = f"{nm} is a square: {x}{y} equals {a}{b}"
        return r
    pg1, pBC, pBD = _d_sq_pg(t, sq1, cBC)       # BC parallel to DE, BD to CE
    pg2 = _d_sq_pg(t, sq2, cAB)[0]
    pg3 = _d_sq_pg(t, sq3, cAC)[0]

    def half(X, Y, Z, W, V, sq_, sqpg, cs):
        """One side: the parallelogram between BD (CE) and AL is double of ABD, and the square on BA (AC) double
        of FBC, the two triangles equal: so the parallelogram equals the square. X = B, Y = D, Z = C, W the
        square's corner next to X (F), V the far corner on the straight line through A (G)."""
        nm = "".join(cs)
        q = "".join([X, Y, Ln, Mn])
        # the parallelogram XYLM
        pML = t.step("fig.par_on_line", [pAM, _d_R(t, Mn), _d_R(t, A), Lr], f"{Ln} is on {A}{Mn}, so {Mn}{Ln} is parallel to {B}{D}")
        if X != B:
            pML = t.step("I.30", _d_i30(t, pML, pBD), f"{Mn}{Ln} and {X}{Y} are both parallel to {B}{D}: they are parallel to one another")
        pXM = t.step("fig.par_on_line", [pBC, _d_R(t, X), _d_R(t, Z), Mr], f"{Mn} is on {B}{C}, so {X}{Mn} is parallel to {D}{E}")
        pYL = t.step("fig.par_on_line", [pXM, _d_R(t, D), _d_R(t, E), Lr], f"{Ln} is on {D}{E}, so {Y}{Ln} is parallel to {X}{Mn}") \
            if Y == D else t.step("fig.par_on_line", [pXM, _d_R(t, E), _d_R(t, D), Lr], f"{Ln} is on {D}{E}, so {Y}{Ln} is parallel to {X}{Mn}")
        pg = t.step("def.parallelogram_from", [_d_R(t, k) for k in (X, Y, Ln, Mn)] + [pML, pYL],
                    f"{X}{Y} is parallel to {Mn}{Ln} and {X}{Mn} to {Y}{Ln}: {q} is a parallelogram")
        # the angle YXA equals WXZ
        rYZ = right(sq1, "".join(cBC), Y, X, Z)
        rWA = right(sq_, nm, W, X, A)
        e = t.step("ax.trans", [rYZ, rWA], f"the right angles {Y}{X}{Z} and {W}{X}{A} are equal")
        c = t.step("ax.common", [_d_R(t, A), _d_R(t, X), _d_R(t, Z)], f"the angle {A}{X}{Z} is common")
        e = t.step("ax.add", [e, c], f"add the angle {A}{X}{Z} to each",
                   result=eq([ang(Y, X, Z), ang(A, X, Z)], [ang(W, X, A), ang(A, X, Z)]))
        a1 = t.step("fig.ang_sum", [_d_R(t, Y), _d_R(t, X), _d_R(t, A), _d_R(t, Z)], f"{Z} is inside the angle {Y}{X}{A}: it is {Y}{X}{Z} and {Z}{X}{A} together")
        a2 = t.step("fig.ang_sum", [_d_R(t, W), _d_R(t, X), _d_R(t, Z), _d_R(t, A)], f"{A} is inside the angle {W}{X}{Z}: it is {W}{X}{A} and {A}{X}{Z} together")
        e = t.step("ax.trans", [a1, e], f"so the angle {Y}{X}{A} equals {W}{X}{A} and {A}{X}{Z} together")
        e = t.step("ax.trans", [e, a2], f"that is, the angle {Y}{X}{A} equals the angle {W}{X}{Z}")
        sA = side(sq_, nm, X, A, X, W)
        sY = side(sq1, "".join(cBC), X, Y, X, Z)
        k = t.step("I.4", [sA, sY, e], f"{A}{X}, {X}{Y} equal {W}{X}, {X}{Z} and contain equal angles: the triangle {A}{X}{Y} equals the triangle {W}{X}{Z}")
        tk = _d_fact(k, eq([tri(A, X, Y)], [tri(W, X, Z)]))
        fp = t.step("fig.par_on_line", [pAM, _d_R(t, A), _d_R(t, Mn), Lr], f"{Ln} is on {A}{Mn}, so {A}{Ln} is parallel to {B}{D}")
        if X != B:
            fp = t.step("I.30", _d_i30(t, fp, pBD), f"{A}{Ln} and {X}{Y} are both parallel to {B}{D}: they are parallel to one another")
        w1 = t.step("I.41", [fp, pg] + [_d_R(t, k_) for k_ in (X, Y, Ln, Mn, A)],
                    f"the parallelogram {q} and the triangle {A}{X}{Y} are on the same base {X}{Y} and between the same parallels {X}{Y}, {A}{Ln}: the parallelogram is double of the triangle")
        # the square is double of WXZ: AZ is parallel to WX, the alternate angles ZAX, AXW being right (I.27),
        # so the triangles WXA, WXZ are between the same parallels (Euclid's GC through A; that G is on it,
        # by I.14, the step builder cannot read in I.41, which takes no proved straight line, so the square's
        # diameter from A is used and I.41 written beneath by hand)
        rW = right(sq_, nm, A, X, W)
        e2 = t.step("ax.trans", [rA, rW], f"the right angles {Z}{A}{X} and {A}{X}{W} are equal")
        pV = t.step("I.27", [e2] + [_d_R(t, k_) for k_ in (Z, A, X, W, A, X)],
                    f"{A}{X} falls on {Z}{A} and {X}{W} making the alternate angles {Z}{A}{X}, {A}{X}{W} equal: {A}{Z} is parallel to {X}{W}")
        want = eq([_d_quad(W, X, A, V)], [tri(W, X, Z), tri(W, X, Z)])
        with t.use("I.41", f"the square {nm} and the triangle {W}{X}{Z} are on the same base {W}{X} and between the same parallels {W}{X}, {A}{Z}: the square is double of the triangle"):
            w2 = _d_i41_body(t, pV, sqpg, W, X, A, V, Z, corner=A)
        assert w2.value == want
        dd = t.step("ax.doubles", [tk], f"the doubles of the equal triangles {A}{X}{Y}, {W}{X}{Z} are equal")
        w = t.step("ax.trans", [w1, dd], f"so the parallelogram {q} is double of {W}{X}{Z}")
        return t.step("ax.trans", [w, w2], f"and so equals the square {nm}")
    eB = half(B, D, C, F, G, sq2, pg2, cAB)
    eC = half(C, E, B, K, H, sq3, pg3, cAC)
    w = _d_split(t, cBC, Mn, Ln, f"{Mn}{Ln} cuts the square {''.join(cBC)} into {B}{D}{Ln}{Mn} and {C}{E}{Ln}{Mn}")
    w = t.step("ax.subst", [w, eB], f"put the square {''.join(cAB)} for its equal {B}{D}{Ln}{Mn}", out=_d_quad(B, D, Ln, Mn))
    w = t.step("ax.subst", [w, eC], f"and the square {''.join(cAC)} for its equal {C}{E}{Ln}{Mn}: the whole square {''.join(cBC)} equals the two squares",
               out=_d_quad(C, E, Ln, Mn))
    w = t.step("ax.subst", [w, d1], f"{''.join(cBC)} is the square on {B}{C}", out=_d_quad(*cBC))
    w = t.step("ax.subst", [w, d2], f"{''.join(cAB)} the square on {B}{A}", out=_d_quad(*cAB))
    return [t.step("ax.subst", [w, d3], f"and {''.join(cAC)} the square on {A}{C}: the square on {B}{C} equals the squares on {B}{A} and {A}{C}",
                   out=_d_quad(*cAC))]


def _d_i30(t, f, g):
    """I.30's inputs: the two parallels, then the points they are written with."""
    fs = [P.one_fact(x.value) for x in (f, g)]
    order = list(dict.fromkeys(fs[0][1] + fs[0][2] + fs[1][1] + fs[1][2]))
    return [f, g] + [t.points[k] for k in order]


# ---------------------------------------------------------------- I.42

def _d_extras(t, fact, named):
    """The points a parallel is written with that are not among `named` (the extra inputs of I.37-I.41)."""
    f = P.one_fact(fact.value)
    return [t.points[k] for k in dict.fromkeys(f[1] + f[2]) if k not in named]


@proof("c.I42")
def c_i42(t, inputs, result):
    """Euclid I.42: the triangle ABC and the angle UVW. Bisect BC at E (I.10) and join AE; on EC at E construct
    the angle CEF equal to UVW (I.23), on the side of A; through A draw AG parallel to EC, and through C draw CG
    parallel to EF (I.31). FECG is a parallelogram. The triangles ABE, AEC are on the equal bases BE, EC and
    between the same parallels BC, AG, so they are equal (I.38): the triangle ABC is double of AEC. The
    parallelogram FECG is double of AEC, on the same base EC and between the same parallels (I.41): so it
    equals the triangle ABC, and its angle CEF equals UVW."""
    a, b, c, u, v, w = inputs
    A, B, C, U, V, W = (x.value["pt"] for x in inputs)
    E, F, G = list(result["points"])
    with _d_reserving(t, E + F + G):
        out = _d_i42(t, A, B, C, U, V, W, E, F, G, result)
    return out


def _d_i42(t, A, B, C, U, V, W, E, F, G, result):
    m = t.coords
    Fat, Gat = (tuple(result["points"][k]) for k in (F, G))
    Er = t.tool("c.I10", [_d_R(t, B), _d_R(t, C)], E, f"bisect {B}{C} at {E}")
    eBE = _d_fact(Er, P.facts_of(Er.value)[0])
    _d_join(t, A, E)
    # the angle at E on the side of A: the order of the angle's arms chooses the side (c.I23)
    ins = None
    for D_, Z_ in ((U, W), (W, U)):
        cand = [_d_R(t, k) for k in (E, C, D_, V, Z_)]
        at0 = P.WANT["c.I23"]([x.value for x in cand], "?")[0]
        if _d_cross(m[B], m[C], at0) * _d_cross(m[B], m[C], m[A]) > 0:
            ins = cand
    k1 = _d_fresh(t, 1)
    K1 = _d_free(t, "c.I23", ins, k1, f"on {E}{C} at {E} construct the angle {C}{E}{k1} equal to {U}{V}{W}, on the side of {A}",
                 avoid=[Fat, Gat])
    eK = _d_fact(K1, P.facts_of(K1.value)[0])
    k2 = _d_fresh(t, 1)
    lA = _d_parallel_line(t, A, B, C, k2, avoid=[Fat, Gat], meets=[(E, k1)],
                          reason=f"through {A} draw a straight line parallel to {B}{C}")
    Fr, pAF = _d_meet(t, A, lA, E, k1, F)
    k3 = _d_fresh(t, 1)
    lC = _d_parallel_line(t, C, E, F, k3, avoid=[Gat], meets=[(A, F)],
                          reason=f"through {C} draw a straight line parallel to {E}{F}")
    Gr, pCG = _d_meet(t, C, lC, A, F, G)
    _d_placed(t, result)
    pFG = t.step("fig.par_on_line", [pAF, Fr, _d_R(t, A), Gr], f"{G} is on {A}{F}, so {F}{G} is parallel to {B}{C}")
    pEC = t.step("fig.par_on_line", [pFG, _d_R(t, C), _d_R(t, B), Er], f"{E} is on {B}{C}, so {E}{C} is parallel to {F}{G}")
    pg = t.step("def.parallelogram_from", [Fr, Er, _d_R(t, C), Gr, pCG, pEC],
                f"{F}{E} is parallel to {C}{G} and {E}{C} to {G}{F}: {F}{E}{C}{G} is a parallelogram")
    # the triangle ABC is double of AEC
    ins38 = [eBE, pAF] + [_d_R(t, k) for k in (B, E, E, C, A, A)]
    e38 = t.step("I.38", ins38 + _d_extras(t, pAF, (B, E, C, A)),
                 f"the triangles {A}{B}{E}, {A}{E}{C} are on the equal bases {B}{E}, {E}{C} and between the same parallels {B}{C}, {A}{F}: they are equal")
    s = _d_split(t, [A, B, C], A, E, f"{A}{E} cuts the triangle {A}{B}{C} into {A}{B}{E} and {A}{E}{C}")
    s = t.step("ax.subst", [s, e38], f"put the triangle {A}{E}{C} for its equal {A}{B}{E}: the triangle {A}{B}{C} is double of {A}{E}{C}",
               out=tri(A, B, E))
    w = t.step("I.41", [pAF, pg] + [_d_R(t, k) for k in (E, C, G, F, A)] + _d_extras(t, pAF, (E, C, G, F, A)),
               f"the parallelogram {F}{E}{C}{G} and the triangle {A}{E}{C} are on the same base {E}{C} and between the same parallels {E}{C}, {A}{F}: the parallelogram is double of the triangle")
    area = t.step("ax.trans", [w, s], f"so the parallelogram {F}{E}{C}{G} equals the triangle {A}{B}{C}")
    sa = t.step("fig.same_angle", [K1, Er, _d_R(t, C), Fr], f"{F} is on {E}{k1}, so the angle {C}{E}{F} is the angle {C}{E}{k1}")
    ang_ = t.step("ax.trans", [sa, eK], f"and so the angle {C}{E}{F} equals the angle {U}{V}{W}")
    return [pg, area, ang_]


# ---------------------------------------------------------------- I.48

@proof("I.48")
def i48(t, inputs, result):
    """Euclid I.48: the square on BC equals the squares on BA, AC. At A draw AD at right angles to AC (I.11),
    on the side away from B, and make AD equal to AB (the circle with centre A and distance AB); join DC. The
    square on DA equals the square on AB, and adding the square on AC, the squares on DA, AC equal the squares
    on BA, AC. The angle DAC is right, so the square on DC equals the squares on DA, AC (I.47); so the square
    on DC equals the square on BC, and DC equals BC. DA, AC equal BA, AC and the bases DC, BC are equal, so
    the angle DAC equals BAC (I.8); and DAC is right, so BAC is right."""
    f = inputs[0]
    B, A, C = P.letters(next(x for x in result[1] + result[2] if x.startswith("a:")))
    a, b, c = _d_R(t, A), _d_R(t, B), _d_R(t, C)
    m = t.coords
    K = _d_fresh(t, 1)
    Kr = _d_free(t, "c.I11", [a, a, c], K, f"at {A} draw {A}{K} at right angles to {A}{C}, on the side away from {B}",
                 away=(A, C, B))
    u = P.sub(m[K], m[A])
    r = _d_math.dist(m[A], m[B]) / _d_math.hypot(*u)
    Dat = (m[A][0] + u[0] * r, m[A][1] + u[1] * r)
    D = _d_fresh(t, 1)
    # the straight line AK, produced beyond K if D is beyond it (not read off any other drawn line: that BA
    # lies along it is what the proof shows)
    if P.between(m[A], Dat, m[K]):
        jK = t.step("g.join", [a, Kr], f"join {A}{K}")
    else:
        jK = t.produce(a, Kr, f"produce {A}{K} beyond {K}")
    circ = t.step("g.circle", [a, b], f"with centre {A} and distance {A}{B} describe a circle")
    ends = [k for k in (jK.value.get("seg") or jK.value.get("ray")) if k != A]
    Dr = t.step("g.mark", [circ, jK, a, b] + [_d_R(t, k) for k in ends],
                f"mark {D} where the circle meets {A}{K}: {A}{D} is equal to {A}{B}", result=_d_pt(D, *Dat))
    eD = t.step("def.circle", [circ, a, b, Dr], f"{A}{D} is drawn from the centre to the circle, so it equals {A}{B}")
    s = t.step("fig.same_angle", [Kr, a, c, Dr], f"{D} is on {A}{K}, so the angle {C}{A}{D} is the angle {C}{A}{K}")
    rD = t.step("ax.trans", [s, pick(Kr, eq([ang(C, A, K)], ["R"]))], f"so the angle {D}{A}{C} is a right angle")
    _d_join(t, D, C)
    q = _d_lemma(t, "lem.sq_of_equal", [eD], f"{A}{D} equals {A}{B}, so the square on {A}{D} equals the square on {A}{B}")
    w = t.step("I.47", [rD], f"the angle {D}{A}{C} is right: the square on {D}{C} equals the squares on {D}{A}, {A}{C}")
    w = t.step("ax.subst", [w, q], f"put the square on {A}{B} for its equal, the square on {A}{D}", out=P.sq(A, D))
    w = t.step("ax.trans", [w, f], f"and the squares on {B}{A}, {A}{C} equal the square on {B}{C}: the square on {D}{C} equals the square on {B}{C}")
    w = _d_lemma(t, "lem.equal_squares", [w], f"the squares on {D}{C}, {B}{C} are equal, so {D}{C} equals {B}{C}")
    cAC = t.step("ax.common", [a, c], f"{A}{C} is common")
    i8 = t.step("I.8", [eD, cAC, w], f"{D}{A}, {A}{C} equal {B}{A}, {A}{C} and the base {D}{C} equals the base {B}{C}: the angle {D}{A}{C} equals the angle {B}{A}{C}")
    i8 = _d_fact(i8, eq([ang(D, A, C)], [ang(B, A, C)]))
    return [t.step("ax.trans", [i8, rD], f"and {D}{A}{C} is a right angle, so {B}{A}{C} is a right angle")]


# ---------------------------------------------------------------- I.44

@proof("c.I44")
def c_i44(t, inputs, result):
    """Euclid I.44: to AB apply, in the angle D (here UVW), a parallelogram equal to the triangle C (here PQR).
    Construct the parallelogram BEFG equal to the triangle in the angle EBG equal to D, placed so that BE is
    in a straight line with AB (I.42); through A draw AH parallel to BG or EF (I.31), meeting FG produced at
    H, and join HB. HF falls on the parallels AH, EF, so the angles AHF, HFE are two right angles and BHG,
    GFE are less than two right angles: HB, FE produced meet, at K (Post. 5). Through K draw KL parallel to
    EA or FH, and produce HA, GB to L, M. HLKF is a parallelogram, HK its diameter, AG and ME parallelograms
    about HK and LB, BF the complements; so LB equals BF (I.43), which equals the triangle; and the angle
    ABM equals GBE (I.15), which equals D.

    Euclid does not say how BEFG is put in its place. It is done here with what comes before: on AB produced
    cut off BT equal to QR (I.3) and at B make the triangle ZBT equal to PQR (the angle ZBT equal to PQR,
    I.23, and BZ equal to QP, I.2 and the circle: I.4). I.42 makes its parallelogram at the middle point E of
    a side, with its given angle at E: made on the triangle ZTB in the angle next to UVW (UV produced to U'),
    its corner at B is the parallelogram BEFG with the angle EBG equal to UVW (I.13, I.29)."""
    A, B, U, V, W, Pn, Qn, Rn = (x.value["pt"] for x in inputs)
    X, Y = list(result["points"])
    return _d_i44(t, A, B, U, V, W, Pn, Qn, Rn, X, Y, result)


def _d_i44(t, A, B, U, V, W, P0, Q0, R0, X, Y, result):
    import solve as _s
    m, R_ = t.coords, t.points
    Xat = tuple(result["points"][X])
    sX = _d_cross(m[A], m[B], Xat)
    apart = lambda at, others: all(_s._apart(t, at, x) for x in list(m.values()) + list(others))
    # ---- the triangle ZBT equal to PQR, BT on AB produced, Z on the side of AB away from X. Its corner Q at B
    # (the triangle's own corner, where B is one), QR along AB produced; of the ways to choose them, the first
    # whose points fall at no point of the figure
    tri3 = [P0, Q0, R0]
    plan = None
    for Qn in ([B] if B in tri3 else tri3):
        for Pn, Rn in [tuple(c for c in tri3 if c != Qn)] + [tuple(c for c in tri3 if c != Qn)[::-1]]:
            u = P.sub(m[B], m[A])
            Tat = P.add_at(m[B], u, _d_math.dist(m[Qn], m[Rn]))
            for D_, E_ in ((Pn, Rn), (Rn, Pn)):
                vals = [R_[B].value, _d_pt("§", *Tat), R_[D_].value, R_[Qn].value, R_[E_].value]
                at0 = P.WANT["c.I23"](vals, "?")[0]
                if _d_cross(m[A], m[B], at0) * sX < 0:
                    d = P.sub(at0, m[B])
                    Zat = P.add_at(m[B], d, _d_math.dist(m[Qn], m[Pn]))
                    Sat = None if Qn == B else P.WANT["c.I2"]([R_[B].value, R_[Qn].value, R_[Pn].value], "?")[0]
                    pts = [Tat, Zat] + ([Sat] if Sat else [])
                    if all(apart(x, [y for y in pts if y is not x]) for x in pts):
                        plan = (Qn, Pn, Rn, D_, E_)
                        break
            if plan:
                break
        if plan:
            break
    assert plan, "every way of placing the triangle at B falls on a point of the figure"
    Qn, Pn, Rn, D_, E_ = plan
    ray = t.produce(R_[A], R_[B], f"produce {A}{B} beyond {B}")
    Tn = _d_fresh(t)
    Tr = t.tool("c.I3", [ray, R_[A], R_[B], R_[Qn], R_[Rn]], Tn, f"from {B} on {A}{B} produced cut off {B}{Tn} equal to {Qn}{Rn}")
    eBT = _d_fact(Tr, P.facts_of(Tr.value)[0])
    k1 = _d_fresh(t)
    K1 = _d_free(t, "c.I23", [R_[B], Tr, R_[D_], R_[Qn], R_[E_]], k1,
                 f"on {B}{Tn} at {B} construct the angle {k1}{B}{Tn} equal to the angle {Pn}{Qn}{Rn}, on the side of {A}{B} away from where the parallelogram is to be")
    eA = _d_fact(K1, P.facts_of(K1.value)[0])
    u = P.sub(m[k1], m[B])
    k = _d_math.dist(m[Qn], m[Pn]) / _d_math.hypot(*u)
    Zat = (m[B][0] + k * u[0], m[B][1] + k * u[1])
    arm = t.step("g.join", [R_[B], K1], f"join {B}{k1}") if P.between(m[B], Zat, m[k1]) else \
        t.produce(R_[B], K1, f"produce {B}{k1} beyond {k1}")
    if Qn == B:
        # the triangle's side QP is drawn from B already: the circle with centre B and distance BP
        circ = t.step("g.circle", [R_[B], R_[Pn]], f"with centre {B} and distance {B}{Pn} describe a circle")
        through = R_[Pn]
    else:
        Sn = _d_fresh(t)
        Sr = t.tool("c.I2", [R_[B], R_[Qn], R_[Pn]], Sn, f"at {B} place {B}{Sn} equal to {Qn}{Pn}")
        eBS = _d_fact(Sr, P.facts_of(Sr.value)[0])
        circ = t.step("g.circle", [R_[B], Sr], f"with centre {B} and distance {B}{Sn} describe a circle")
        through = Sr
    tn = through.value["pt"]
    Zn = _d_fresh(t)
    ends = [c for c in (arm.value.get("seg") or arm.value.get("ray")) if c != B]
    Zr = t.step("g.mark", [circ, arm, R_[B], through] + [R_[c] for c in ends], f"mark {Zn} where the circle meets {B}{k1}",
                result=_d_pt(Zn, *Zat))
    eBZ = t.step("def.circle", [circ, R_[B], through, Zr], f"{B}{Zn} is drawn from the centre to the circle, so it equals {B}{tn}")
    if Qn != B:
        eBZ = t.step("ax.trans", [eBZ, eBS], f"so {B}{Zn} equals {Qn}{Pn}")
    sa = t.step("fig.same_angle", [K1, R_[B], Tr, Zr], f"{Zn} is on {B}{k1}, so the angle {Zn}{B}{Tn} is the angle {k1}{B}{Tn}")
    eA = t.step("ax.trans", [sa, eA], f"so the angle {Zn}{B}{Tn} equals the angle {Pn}{Qn}{Rn}")
    k4 = t.step("I.4", [eBZ, eBT, eA], f"{Zn}{B}, {B}{Tn} equal {Pn}{Qn}, {Qn}{Rn} and contain equal angles: the triangle {Zn}{B}{Tn} equals the triangle {Pn}{Qn}{Rn}")
    eTri = _d_fact(k4, eq([tri(Zn, B, Tn)], [tri(Pn, Qn, Rn)]))
    # ---- the angle next to UVW: one arm produced beyond V to U2 (not the arm along the straight line on which
    # the parallelogram's side at B will lie, where the angle is at B and an arm on AB)
    Mdir = P.sub(Xat, m[B])
    if V in (A, B) and ({A, B} - {V}) & {U, W}:
        # the angle is at A or B with an arm along AB: that arm is produced (the other lies along a side of the
        # parallelogram, or along the parallel through A)
        Ua = ({A, B} - {V}).pop()
        Wa = W if Ua == U else U
    else:
        for Ua, Wa in ((U, W), (W, U)):
            if not (P.collinear(m[V], m[Ua], m[B]) and abs(P.cross(P.sub(m[Ua], m[V]), Mdir)) < 1e-9 * max(1.0, t.scale ** 2)):
                break
    d = P.sub(m[V], m[Ua])
    f = t.scale / _d_math.hypot(*d)
    Eat = ((m[B][0] + m[Tn][0]) / 2, (m[B][1] + m[Tn][1]) / 2)
    at = next(a for a in ((m[V][0] + c * f * d[0], m[V][1] + c * f * d[1]) for c in (0.73, 1.19, 0.41, 1.61, 2.3))
              if apart(a, [Eat]))
    U2 = _d_fresh(t)
    ray2 = _d_line_on(t, Ua, V, at)
    ends = [c for c in (ray2.value.get("seg") or ray2.value.get("ray")) if c not in (Ua, V)]
    U2r = t.step("g.point", [ray2, R_[Ua], R_[V]] + [R_[c] for c in ends], f"take a point {U2} on {Ua}{V} produced", result=_d_pt(U2, *at))
    i13 = t.step("I.13", [R_[Wa], R_[V], R_[Ua], U2r], f"{Wa}{V} stands on the straight line {Ua}{U2}: the angles {Wa}{V}{Ua}, {Wa}{V}{U2} together equal two right angles")
    U, W = Ua, Wa
    # ---- BEFG (I.42), its angle at E equal to U2VW
    En, Fn, Gn = _d_fresh(t, 3)
    c42 = t.tool("c.I42", [Zr, Tr, R_[B], U2r, R_[V], R_[W]], En + Fn + Gn,
                 f"construct the parallelogram {Fn}{En}{B}{Gn} equal to the triangle {Zn}{Tn}{B}, in the angle {B}{En}{Fn} equal to {U2}{V}{W}: {B}{En} is in a straight line with {A}{B}")
    pg42, area42, ang42 = (_d_fact(c42, x) for x in P.facts_of(c42.value))
    pEF = t.step("def.parallelogram", [pg42], f"the opposite sides {En}{Fn}, {B}{Gn} of the parallelogram are parallel", result=_d_par(En + Fn, B + Gn))
    pEB = t.step("def.parallelogram", [pg42], f"and so are {En}{B}, {Fn}{Gn}", result=_d_par(En + B, Fn + Gn))
    i29 = t.step("I.29.int", [pEF] + [R_[c] for c in (En, Fn, B, Gn, En, B)],
                 f"{En}{B} falls on the parallels {En}{Fn}, {B}{Gn}: the angles {Fn}{En}{B}, {En}{B}{Gn} together equal two right angles")
    w = t.step("ax.trans", [i29, i13], f"so the angles {Fn}{En}{B}, {En}{B}{Gn} together equal the angles {W}{V}{U}, {W}{V}{U2}")
    w = t.step("ax.subst", [w, ang42], f"put the angle {U2}{V}{W} for its equal {B}{En}{Fn}", out=ang(B, En, Fn))
    eEBG = t.step("ax.cancel", [w], f"take the common angle {U2}{V}{W} away: the angle {En}{B}{Gn} equals the angle {U}{V}{W}")
    # ---- AH parallel to EF, meeting FG produced at H; HB and FE produced meet at K (Post. 5)
    O = (U if W == B else W) if V == A and B in (U, W) else None
    if O is not None and _d_cross(m[A], m[B], m[O]) * sX < 0:
        # the angle is at A with an arm along AB, its other arm AO on the side away from the parallelogram: AO
        # is the parallel to BG through A, the exterior angle EBG being equal to the interior and opposite
        # angle BAO
        i28 = t.step("I.28.ext", [eEBG] + [R_[c] for c in (B, Gn, A, O, B, A, En)],
                     f"{En}{A} falls on {B}{Gn} and {A}{O} making the exterior angle {En}{B}{Gn} equal to the interior and opposite angle {B}{A}{O}: {A}{O} is parallel to {B}{Gn}")
        lA = {"K": R_[O], "aux": O, "fact": i28, "AB": (B, Gn), "met": []}
        if P.within_margin(_s._gap_deg(_s._line_gap(m[O], m[Fn], m[Gn]), t.scale)):
            # O lies all but on FG: the parallel is named by a point of AO apart from it
            d = P.sub(m[O], m[A])
            at = next(a for a in ((m[A][0] + c * d[0], m[A][1] + c * d[1]) for c in (0.5, 0.31, 1.7, 2.3))
                      if apart(a, []) and not P.within_margin(_s._gap_deg(_s._line_gap(a, m[Fn], m[Gn]), t.scale)))
            o2 = _d_fresh(t)
            arm = _d_line_on(t, A, O, at)
            ends = [c for c in (arm.value.get("seg") or arm.value.get("ray")) if c not in (A, O)]
            Or = t.step("g.point", [arm, R_[A], R_[O]] + [R_[c] for c in ends], f"take a point {o2} on {A}{O}", result=_d_pt(o2, *at))
            f = t.step("fig.par_on_line", [i28, R_[A], R_[O], Or], f"{o2} is on {A}{O}, so {A}{o2} is parallel to {B}{Gn}")
            lA = {"K": Or, "aux": o2, "fact": f, "AB": (B, Gn), "met": []}
        Hn = _d_fresh(t)
        Hr, pHB = _d_meet(t, A, lA, Fn, Gn, Hn)
        pAH = t.step("I.30", _d_i30(t, pHB, pEF), f"{A}{Hn} and {En}{Fn} are both parallel to {B}{Gn}: they are parallel to one another")
    else:
        lA = _d_parallel_line(t, A, En, Fn, _d_fresh(t), meets=[(Fn, Gn)], reason=f"through {A} draw a straight line parallel to {En}{Fn}")
        Hn = _d_fresh(t)
        Hr, pAH = _d_meet(t, A, lA, Fn, Gn, Hn)
        pHB = t.step("I.30", _d_i30(t, pAH, pEF), f"{A}{Hn} and {B}{Gn} are both parallel to {En}{Fn}: they are parallel to one another")
    _d_join(t, Hn, B)
    _d_join(t, Fn, En)
    assert _s._post5_steps(t, pAH, Fn + En, A + Hn, [Fn, En], [A, Hn], Fn, Hn, En, A, B), "Postulate 5 does not apply"
    Kn = _d_fresh(t)
    Kat = _s._line_meet(m[Hn], m[B], m[Fn], m[En])[0]
    o1 = t.produce(R_[Hn], R_[B], f"produce {Hn}{B} beyond {B}")
    o2 = t.produce(R_[Fn], R_[En], f"produce {Fn}{En} beyond {En}")
    Kr = t.step("g.mark", [o1, o2, R_[Hn], R_[B], R_[Fn], R_[En]], f"mark {Kn} where they meet", result=_d_pt(Kn, *Kat))
    # ---- KL parallel to EA, meeting HA produced at L and GB produced at M
    lK = _d_parallel_line(t, Kn, En, A, _d_fresh(t), meets=[(Hn, A), (Gn, B)], reason=f"through {Kn} draw a straight line parallel to {En}{A}")
    Lr, pKL = _d_meet(t, Kn, lK, Hn, A, Y)
    Mr, pKM = _d_meet(t, Kn, lK, Gn, B, X)
    _d_placed(t, result)
    L_, M_ = Y, X
    # ---- the parallelograms
    pLK = t.step("I.30", _d_i30(t, pKL, pEB), f"{Kn}{L_} and {Fn}{Gn} are both parallel to {En}{B}: they are parallel to one another")
    big = t.step("def.parallelogram_from", [R_[c] for c in (Hn, L_, Kn, Fn)] + [pAH, pLK],
                 f"{Hn}{L_} is parallel to {Kn}{Fn} and {L_}{Kn} to {Fn}{Hn}: {Hn}{L_}{Kn}{Fn} is a parallelogram")
    p1 = t.step("def.parallelogram_from", [R_[c] for c in (Hn, A, B, Gn)] + [pHB, pEB],
                f"{Hn}{A} is parallel to {Gn}{B} and {Hn}{Gn} to {A}{B}: {Hn}{A}{B}{Gn} is a parallelogram")
    p2 = t.step("def.parallelogram_from", [R_[c] for c in (Kn, M_, B, En)] + [pKM, pEF],
                f"{Kn}{M_} is parallel to {B}{En} and {M_}{B} to {Kn}{En}: {Kn}{M_}{B}{En} is a parallelogram")
    i43 = t.step("I.43", [big, p1, p2] + [R_[c] for c in (Hn, L_, Kn, Fn, A, M_, En, Gn, B)],
                 f"{Hn}{A}{B}{Gn} and {Kn}{M_}{B}{En} are the parallelograms about the diameter {Hn}{Kn} of {Hn}{L_}{Kn}{Fn}: the complements {A}{L_}{M_}{B}, {Gn}{B}{En}{Fn} are equal")
    w = t.step("ax.trans", [i43, area42], f"and {Fn}{En}{B}{Gn} equals the triangle {Zn}{Tn}{B}: so {A}{B}{M_}{L_} equals it")
    area = t.step("ax.trans", [w, eTri], f"which equals the triangle {Pn}{Qn}{Rn}: the parallelogram {A}{B}{M_}{L_} equals the triangle {Pn}{Qn}{Rn}")
    pg = t.step("def.parallelogram_from", [R_[c] for c in (A, B, M_, L_)] + [pKL, pHB],
                f"{A}{B} is parallel to {M_}{L_} and {B}{M_} to {L_}{A}: {A}{B}{M_}{L_} is a parallelogram")
    v15 = t.step("I.15", [R_[c] for c in (Gn, M_, En, A, B)], f"{Gn}{M_} and {En}{A} cut one another at {B}: the vertical angles {Gn}{B}{En}, {M_}{B}{A} are equal")
    angle = t.step("ax.trans", [v15, eEBG], f"so the angle {A}{B}{M_} equals the angle {U}{V}{W}")
    return [pg, area, angle]


# ---------------------------------------------------------------- I.45

@proof("c.I45")
def c_i45(t, inputs, result):
    """Euclid I.45: to construct, in a given angle, a parallelogram equal to a given rectilineal figure, here
    applied to the given straight line AB (as I.44 applies I.42). Cut the figure into triangles by the
    diameters from its first corner. Apply to AB, in the angle UVW, a parallelogram equal to the first triangle
    (I.44), and to the side opposite AB of each parallelogram so made, in the same angle, one equal to the next
    triangle (I.44). Each new parallelogram's sides at that side are in one straight line with the old one's
    (the angles there together equal two right angles: I.29, I.14), so the opposite sides of the whole are
    parallel (I.30) and it is one parallelogram, made of the parts, so equal to the figure; its angle at B is
    the first one's, UVW."""
    A, B, U, V, W = (x.value["pt"] for x in inputs[:5])
    poly = [x.value["pt"] for x in inputs[5:]]
    X, Y = list(result["points"])
    R_ = t.points
    n = len(poly)
    # the diameters are drawn from the corner whose least triangle is the greatest, so that no parallelogram is
    # thinner than it need be
    m = t.coords
    fan = lambda i: [(poly[i], poly[(i + k) % n], poly[(i + k + 1) % n]) for k in range(1, n - 1)]
    i0 = max(range(n), key=lambda i: min(abs(P.cross(P.sub(m[b], m[a]), P.sub(m[c], m[a]))) for a, b, c in fan(i)))
    poly = poly[i0:] + poly[:i0]
    tris = fan(0)
    # ---- the figure is the triangles together
    for c in poly[2:-1]:
        _d_join(t, poly[0], c)
    rest = list(poly)
    whole = None
    for k in range(n - 3):
        rule = "fig.area_split" if len(rest) <= 4 else "fig.area_split_any"
        s = t.step(rule, [R_[c] for c in rest] + [R_[rest[0]], R_[rest[2]]],
                   f"{rest[0]}{rest[2]} cuts the figure {''.join(rest)} into the triangle {''.join(rest[:3])} and the figure {rest[0]}{''.join(rest[2:])}" if len(rest) > 4 else
                   f"{rest[0]}{rest[2]} cuts the figure {''.join(rest)} into the triangles {''.join(rest[:3])} and {rest[0]}{''.join(rest[2:])}")
        whole = s if whole is None else t.step("ax.subst", [whole, s], f"put its parts for the figure {''.join(rest)}",
                                               out=_d_area([rest[i] for i in range(len(rest))]))
        rest = [rest[0]] + rest[2:]
    # ---- the parallelograms, laid side by side along AB
    names_ = lambda k: tuple(_d_fresh(t, 2)) if k < len(tris) - 1 else (X, Y)
    x, y = names_(0)
    first = t.tool("c.I44", [R_[c] for c in (A, B, U, V, W) + tris[0]], x + y,
                   f"to {A}{B} apply, in the angle {U}{V}{W}, the parallelogram {A}{B}{x}{y} equal to the triangle {''.join(tris[0])}")
    pg, area, angB = (_d_fact(first, f) for f in P.facts_of(first.value))
    pAB = t.step("def.parallelogram", [pg], f"the opposite sides {A}{B}, {x}{y} of {A}{B}{x}{y} are parallel", result=_d_par(A + B, x + y))
    pBX = t.step("def.parallelogram", [pg], f"and so are {B}{x}, {A}{y}", result=_d_par(B + x, A + y))
    xp, yp = x, y
    for k in range(1, len(tris)):
        xn, yn = names_(k)
        s = t.tool("c.I44", [R_[c] for c in (yp, xp, U, V, W) + tris[k]], xn + yn,
                   f"to {yp}{xp} apply, in the angle {U}{V}{W}, the parallelogram {yp}{xp}{xn}{yn} equal to the triangle {''.join(tris[k])}")
        pgS, areaS, angS = (_d_fact(s, f) for f in P.facts_of(s.value))
        # B, xp, xn are in one straight line
        i29 = t.step("I.29.int", [pAB] + [R_[c] for c in (B, A, xp, yp, B, xp)],
                     f"{B}{xp} falls on the parallels {A}{B}, {yp}{xp}: the angles {A}{B}{xp}, {B}{xp}{yp} together equal two right angles")
        e1 = t.step("ax.trans", [angS, angB], f"the angles {yp}{xp}{xn} and {A}{B}{xp} are each equal to {U}{V}{W}, so to one another")
        w = t.step("ax.subst", [i29, e1], f"put the angle {yp}{xp}{xn} for its equal {A}{B}{xp}", out=ang(A, B, xp))
        lX = t.step("I.14", [w] + [R_[c] for c in (yp, xp, B, xn)],
                    f"the angles {B}{xp}{yp}, {yp}{xp}{xn} together equal two right angles: {B}{xp}, {xp}{xn} are in one straight line")
        # A, yp, yn are in one straight line
        k34 = _d_i34(t, pg, f"{A}{B}{xp}{yp}", f"{A}{B}{xp}{yp} is a parallelogram: its opposite angles are equal")
        e2 = t.step("ax.trans", [e1, _d_fact(k34, eq([ang(A, B, xp)], [ang(xp, yp, A)]))],
                    f"and {A}{B}{xp} equals the opposite angle {xp}{yp}{A}: so {yp}{xp}{xn} equals {xp}{yp}{A}")
        pS = t.step("def.parallelogram", [pgS], f"the opposite sides {yp}{yn}, {xp}{xn} of {yp}{xp}{xn}{yn} are parallel", result=_d_par(yp + yn, xp + xn))
        i29b = t.step("I.29.int", [pS] + [R_[c] for c in (yp, yn, xp, xn, yp, xp)],
                      f"{yp}{xp} falls on the parallels {yp}{yn}, {xp}{xn}: the angles {yn}{yp}{xp}, {yp}{xp}{xn} together equal two right angles")
        w2 = t.step("ax.subst", [i29b, e2], f"put the angle {xp}{yp}{A} for its equal {yp}{xp}{xn}", out=ang(yp, xp, xn))
        lY = t.step("I.14", [w2] + [R_[c] for c in (xp, yp, yn, A)],
                    f"the angles {yn}{yp}{xp}, {xp}{yp}{A} together equal two right angles: {A}{yp}, {yp}{yn} are in one straight line")
        # the whole ABxnyn is a parallelogram, its angle at B the angle UVW, equal to the triangles together
        pS2 = t.step("def.parallelogram", [pgS], f"the opposite sides {yp}{xp}, {yn}{xn} of {yp}{xp}{xn}{yn} are parallel", result=_d_par(yp + xp, yn + xn))
        pAB = t.step("I.30", _d_i30(t, pAB, pS2), f"{A}{B} and {xn}{yn} are both parallel to {yp}{xp}: they are parallel to one another")
        q = t.step("fig.par_on_line", [pBX] + [R_[c] for c in (B, xp, xn)] + [lX], f"{xn} is on {B}{xp} produced, so {B}{xn} is parallel to {A}{yp}")
        pBX = t.step("fig.par_on_line", [q] + [R_[c] for c in (A, yp, yn)] + [lY], f"{yn} is on {A}{yp} produced, so {A}{yn} is parallel to {B}{xn}")
        pg = t.step("def.parallelogram_from", [R_[c] for c in (A, B, xn, yn)] + [pAB, pBX],
                    f"{A}{B} is parallel to {xn}{yn} and {B}{xn} to {A}{yn}: {A}{B}{xn}{yn} is a parallelogram")
        sa = t.step("fig.same_angle", [R_[c] for c in (xp, B, A, xn)] + [lX], f"{xn} is on {B}{xp} produced, so the angle {A}{B}{xn} is the angle {A}{B}{xp}")
        angB = t.step("ax.trans", [sa, angB], f"so the angle {A}{B}{xn} equals the angle {U}{V}{W}")
        sp = t.step("fig.area_split_any", [R_[c] for c in (A, B, xn, yn, xp, yp)] + [lX, lY],
                    f"{xp}{yp} cuts {A}{B}{xn}{yn} into the parallelograms {A}{B}{xp}{yp} and {yp}{xp}{xn}{yn}")
        w = t.step("ax.subst", [sp, area], f"put for {A}{B}{xp}{yp} the triangles {', '.join(''.join(x) for x in tris[:k])} it equals" if k > 1 else
                   f"put for {A}{B}{xp}{yp} the triangle {''.join(tris[0])} it equals", out=_d_quad(A, B, xp, yp))
        area = t.step("ax.subst", [w, areaS], f"and the triangle {''.join(tris[k])} for its equal {yp}{xp}{xn}{yn}", out=_d_quad(yp, xp, xn, yn))
        xp, yp = xn, yn
    area = t.step("ax.trans", [area, whole], f"the triangles together are the figure {''.join(poly)}: the parallelogram {A}{B}{X}{Y} equals it")
    return [pg, area, angB]
