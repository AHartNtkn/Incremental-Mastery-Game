"""Helpers the lemmas (and some solutions) share. No lemma here: each lemma is in its own file, named as it is
called (lem:<name>), and is written on its own figure (Trace.use with inputs). New points take names from
trace.fresh (solve.fresh_names) and from nothing else."""


# ---------------------------------------------------------------- radii

def _radius_cache(t):
    """The radii already found in the figure being written: a step of one figure is never reused in another (each
    lemma's and each cited proof's figure is its own, Trace.use)."""
    return t.__dict__.setdefault("radii_found", {}).setdefault(t.open[-1] if t.open else None, {})


def radius_to(t, k, O, P_, X, ons=None, reason=None):
    """OX equals OP, P the point the circle k (centre O) was drawn through and X on it (ons: name -> the step or
    datum saying a point is on k, for a point not marked or taken on it). None where X is P."""
    On, Pn, Xn = (x.value["pt"] for x in (O, P_, X))
    if Xn == Pn:
        return None
    seen = _radius_cache(t)
    if (On, Pn, Xn) not in seen:
        on = (ons or {}).get(Xn)
        seen[(On, Pn, Xn)] = t.step("def.circle", [k, O, P_, X] + ([on] if on is not None else []),
                                    reason or f"{Xn} is on the circle with centre {On}: {On}{Xn} equals {On}{Pn}")
    return seen[(On, Pn, Xn)]


def equal_radii(t, k, O, P_, X, Y, ons=None):
    """OX equals OY, X and Y on the circle k with centre O drawn through P."""
    On, Pn, Xn, Yn = (x.value["pt"] for x in (O, P_, X, Y))
    if Xn == Pn:
        return radius_to(t, k, O, P_, Y, ons)
    if Yn == Pn:
        return radius_to(t, k, O, P_, X, ons)
    seen = _radius_cache(t)
    key = (On, Pn) + tuple(sorted((Xn, Yn)))
    if key not in seen:
        a = radius_to(t, k, O, P_, X, ons)
        b = radius_to(t, k, O, P_, Y, ons)
        seen[key] = t.step("ax.trans", [a, b], f"{On}{Xn} and {On}{Yn} both equal the radius {On}{Pn}: they are equal")
    return seen[key]


def ons_of(ons):
    """The steps or data saying points are on a circle, as a lemma's inputs."""
    return list((ons or {}).values())


def ray_circle(m, a, q, c, p):
    """Where the straight line from a through q meets the circle about c through p, beyond a."""
    A_, Q_, C_ = m[a], m[q], m[c]
    r = math.dist(C_, m[p])
    d = (Q_[0] - A_[0], Q_[1] - A_[1])
    L = math.hypot(*d)
    d = (d[0] / L, d[1] / L)
    w = (A_[0] - C_[0], A_[1] - C_[1])
    b = d[0] * w[0] + d[1] * w[1]
    cc = w[0] ** 2 + w[1] ** 2 - r * r
    s = -b + math.sqrt(b * b - cc)
    if s < 1e-9:
        s = -b - math.sqrt(b * b - cc)
    return (A_[0] + s * d[0], A_[1] + s * d[1])


# ---------------------------------------------------------------- cutting off

def cut_off_beyond(t, A, V, X, Y, name):
    """On the straight line AV produced beyond V cut off VN equal to XY (I.3), N named `name`. Where the straight
    line is not yet drawn beyond V, AV is produced (Post. 2) and the part cut off (c.I3). Where a drawn straight line
    of the figure already runs on beyond V, I.3 is done as Euclid does it: at V the straight line VM equal to XY is
    placed (I.2), the circle about V through M is described, and N is marked where it meets the drawn line (produced
    beyond its end, where the circle falls beyond it). Returns the step concluding VN equals XY."""
    a, v, x, y = (p.value["pt"] for p in (A, V, X, Y))
    m = t.coords
    u = P.sub(m[v], m[a])
    L = math.hypot(*u)
    u = (u[0] / L, u[1] / L)
    ell = math.dist(m[x], m[y])
    near = P.add_at(m[v], u, 1e-3 * t.scale)
    if t.on_drawn(a, v, near) is None and (t.segs.get("".join(sorted(a + v))) or not t.drawn(a, v)):
        ray = t.produce(A, V, f"produce {a}{v} beyond {v}")
        N = t.tool("c.I3", [ray, A, V, X, Y], name, f"cut off {v}{name} equal to {x}{y}")
        return pick(N, eq([seg(v, name)], [seg(x, y)]))
    R = t.points
    mn = fresh_names(t, 1, avoid=name)[0]
    M = t.tool("c.I2", [V, X, Y], mn, f"at {v} place {v}{mn} equal to {x}{y}")
    c = t.step("g.circle", [V, M], f"with centre {v} and distance {v}{mn} describe a circle")
    at = P.add_at(m[v], u, ell)
    obj = t.on_drawn(a, v, at)
    if obj is None:
        # the drawn straight line beyond V ends short of the circle: produce it beyond that end
        ends = [o for o in t.objs if o[0] == "seg" and P.collinear(m[a], m[v], m[o[1]]) and P.collinear(m[a], m[v], m[o[2]])]
        far = max((p for o in ends for p in o[1:3]), key=lambda p: P.dot(P.sub(m[p], m[v]), u))
        other = [p for o in ends for p in o[1:3] if p != far and (far in o[1:3])][0]
        obj = t.produce(R[other], R[far], f"produce {other}{far} beyond {far}")
        ends_ = (other, far)
    else:
        ends_ = tuple(obj.value.get("seg") or obj.value.get("ray"))
    N = t.step("g.mark", [c, obj, V, M] + [R[p] for p in ends_], f"mark {name}, where the circle meets {a}{v} produced beyond {v}",
               result=pt(name, *at))
    r = t.step("def.circle", [c, V, M, N], f"{name} is on the circle: {v}{name} equals {v}{mn}")
    return t.step("ax.trans", [r, pick(M, eq([seg(v, mn)], [seg(x, y)]))], f"and {v}{mn} equals {x}{y}: so {v}{name} equals {x}{y}")


# ---------------------------------------------------------------- conclusions and parallels

def conclusion_naming(ref, term):
    """The conclusion of a step with several conclusions that names the term."""
    for f in P.facts_of(ref.value):
        if any(term in side for side in f[1:]):
            return pick(ref, f)
    raise AssertionError(f"no conclusion names {term}")


def parallel_line(t, Pr, Ar, Br, aux, reason, meets=()):
    """Through P draw the parallel to AB (I.31), its naming point `aux` kept apart from where it will meet the
    straight lines `meets` (pairs of point refs); the line as parallel_meet takes it."""
    m = t.coords
    k0 = P.WANT["c.I31.line"]([Pr.value, Ar.value, Br.value], aux)[0]
    pn = Pr.value["pt"]
    hits = [_line_meet(m[pn], k0, m[c.value["pt"]], m[d.value["pt"]])[0] for c, d in meets]
    K = free_point(t, "c.I31.line", [Pr, Ar, Br], aux, reason, avoid=[h for h in hits if h is not None],
                   avoid_lines=[(m[c.value["pt"]], m[d.value["pt"]]) for c, d in meets])
    return {"K": K, "aux": aux, "fact": pick(K, P.par(pn + aux, Ar.value["pt"] + Br.value["pt"])), "rays": {}}


def parallel_to_meet(t, Pr, Ar, Br, Cr, Dr, reason, then=(), line=None, name=None, avoid=""):
    """Through P draw the parallel to AB (I.31) and mark where it meets the straight line CD (parallel_meet).
    `name` names the meeting point (by default a letter no point uses); the point naming the parallel takes a
    letter no point uses and none in `avoid` (names the caller gives points it makes later); `then`: the straight
    lines a later call meets with this parallel. `line`: the parallel drawn by an earlier call. Returns (the
    point, the fact PE parallel to AB, the line)."""
    if line is None:
        aux = fresh_names(t, 1, avoid=avoid + (name or ""))[0]
        line = parallel_line(t, Pr, Ar, Br, aux, reason, meets=[(Cr, Dr)] + list(then))
    name = name or fresh_names(t, 1, avoid=avoid)[0]
    return parallel_meet(t, Pr, Ar, Br, Cr, Dr, name, None, line=line)


def parallel_extras(t, facts, named):
    """The points the parallels `facts` (one or a list) are written with that the step does not name
    (P.extra_names)."""
    facts = facts if isinstance(facts, (list, tuple)) else [facts]
    order = "".join(P.one_fact(f.value)[1] + P.one_fact(f.value)[2] for f in facts)
    return [t.points[n] for n in dict.fromkeys(order) if n not in named]


def left_of(t, a, b, x):
    """Whether the point named x is on the left of the direction from a to b (the side c.I46 and c.I11 build on
    when given a, b in that order)."""
    m = t.coords
    return P.cross(P.sub(m[b], m[a]), P.sub(m[x], m[a])) > 0


# ---------------------------------------------------------------- a parallelogram and a point off its sides

def parallelogram_doubles_from_point(t, pg, A, B, Y, X, Q, beyond):
    """pg: ABYX a parallelogram (corners in order); Q between the straight lines AB, XY, or beyond AB from XY
    (`beyond`). Through Q the parallel to AB meets XA, YB (produced beyond A, B where Q is beyond) at M, N; ABNM and
    MNYX are parallelograms, double of the triangles QAB and QXY on the same bases and in the same parallels
    (I.41). Returns the refs the two lemmas read, by name."""
    a, b, y, x, q = (r.value["pt"] for r in (A, B, Y, X, Q))
    m_, n_ = trace_fresh(t, 2, prefer="MN")
    pr = " produced" if beyond else ""
    pAB = t.step("def.parallelogram", [pg], f"the opposite sides {a}{b} and {x}{y} of the parallelogram are parallel", result=P.par(a + b, x + y))
    pAX = t.step("def.parallelogram", [pg], f"the opposite sides {a}{x} and {b}{y} of the parallelogram are parallel", result=P.par(a + x, b + y))
    M, fQM, line = parallel_meet(t, Q, A, B, *((X, A) if beyond else (A, X)), m_, None,
                                 line_reason=f"through {q} draw a straight line parallel to {a}{b}", then=[(Y, B) if beyond else (B, Y)])
    N = line_meet(t, Q, line["K"], *((Y, B) if beyond else (B, Y)), n_)
    pMN = t.step("fig.par_on_line", [fQM, M, Q, N], f"{n_} is on {m_}{q} produced, so {m_}{n_} is parallel to {a}{b}")

    def at_x():
        pXM = t.step("fig.par_on_line", [pAX, X, A, M], f"{m_} is on {x}{a}{pr}, so {x}{m_} is parallel to {b}{y}")
        return pXM, t.step("fig.par_on_line", [pXM, Y, B, N], f"{n_} is on {y}{b}{pr}, so {y}{n_} is parallel to {x}{m_}")

    def at_a():
        pAM = t.step("fig.par_on_line", [pAX, A, X, M], f"{m_} is on {x}{a}{pr}, so {a}{m_} is parallel to {b}{y}")
        return pAM, t.step("fig.par_on_line", [pAM, B, Y, N], f"{n_} is on {y}{b}{pr}, so {b}{n_} is parallel to {a}{m_}")
    if beyond:
        (_, pYN), (_, pBN) = at_x(), at_a()
    else:
        (_, pBN), (_, pYN) = at_a(), at_x()
    pMNXY = t.step("I.30", i30(t, pMN, pAB), f"{m_}{n_} and {x}{y} are both parallel to {a}{b}, so they are parallel to one another")
    q1 = t.step("def.parallelogram_from", [A, B, N, M, pMN, pBN], f"{a}{b} is parallel to {m_}{n_} and {b}{n_} to {a}{m_}: {a}{b}{n_}{m_} is a parallelogram")
    q2 = t.step("def.parallelogram_from", [M, N, Y, X, pMNXY, pYN], f"{m_}{n_} is parallel to {x}{y} and {y}{n_} to {x}{m_}: {m_}{n_}{y}{x} is a parallelogram")
    for p_ in (a, b, x, y):
        if not t.drawn(q, p_):
            t.step("g.join", [Q, t.points[p_]], f"join {q}{p_}")
    d1 = t.step("I.41", [pMN, q1, A, B, N, M, Q],
                f"the parallelogram {a}{b}{n_}{m_} and the triangle {q}{a}{b} are on the same base {a}{b} and between the same parallels {a}{b}, {m_}{n_}: the parallelogram is double of the triangle")
    d2 = t.step("I.41", [pMNXY, q2, X, Y, N, M, Q],
                f"the parallelogram {x}{y}{n_}{m_} and the triangle {q}{x}{y} are on the same base {x}{y} and between the same parallels {x}{y}, {m_}{n_}: the parallelogram is double of the triangle")
    return dict(M=M, N=N, m=m_, n=n_, d1=d1, d2=d2)


def parallelogram_double_of_triangle_on_diameter(t, pg, A, B, Y, X):
    """ABYX a parallelogram (pg): its diameter BX, joined if need be, bisects it (I.34), so it is double of the
    triangle ABX. Returns the step."""
    a, b, y, x = (r.value["pt"] for r in (A, B, Y, X))
    if not t.drawn(b, x):
        t.step("g.join", [B, X], f"join {b}{x}")
    h = pick(t.step("I.34", [pg], f"the diameter {b}{x} bisects the parallelogram {a}{b}{y}{x}: the triangles {a}{b}{x}, {b}{y}{x} are equal"),
             eq([tri(a, b, x)], [tri(b, y, x)]))
    s = t.step("fig.area_split", [A, B, Y, X, B, X], f"{b}{x} cuts the parallelogram {a}{b}{y}{x} into the triangles {a}{b}{x}, {b}{y}{x}")
    return t.step("ax.subst", [s, h], f"put {a}{b}{x} for its equal {b}{y}{x}: the parallelogram {a}{b}{y}{x} is double of the triangle {a}{b}{x}", out=tri(b, y, x))


# ---------------------------------------------------------------- squares

def square_out(t, a, b, other):
    """Describe the square on ab on the side away from the point `other` (c.I46) and join its sides. Returns the
    step, the square's name (its corners in order round it), the corner next to a and the corner next to b."""
    n1, n2 = fresh_names(t, 2)
    # c.I46 puts the square on the left of the direction from its first point to its second
    x, y = (b, a) if left_of(t, a, b, other) else (a, b)
    sq = t.tool("c.I46", [t.points[x], t.points[y]], n1 + n2,
                f"on {x}{y} describe the square {x}{y}{n1}{n2}, on the side away from {other}")
    for u, w in ((y, n1), (n1, n2), (n2, x)):
        t.step("g.join", [t.points[u], t.points[w]], f"join {u}{w}, a side of the square")
    return (sq, x + y + n1 + n2) + ((n2, n1) if x == a else (n1, n2))


def square_cut_about_diameter(t, A, C, B, flip):
    """Euclid's figure of Book II.4 and II.7 on the straight line AB cut at C, in the lemma's own figure: on AB the
    square ABED (I.46, on the left of the direction A to B, or on the right if `flip`), its diameter BD, the
    parallel through C to AD cutting BD at G and DE at F, the parallel through G to AB cutting AD at H and BE at K;
    and what the figure shows: CBKG the square on CB, HGFD the square on HG, which equals AC, and the complements
    ACGH, GKEF each the rectangle AC, CB. Returns the refs the two lemmas read, by name."""
    a, c, b = (x.value["pt"] for x in (A, C, B))
    e, d, gg, f, h, k, x1, x2 = fresh_names(t, 8)
    if flip:
        sq = t.tool("c.I46", [B, A], d + e, f"on {a}{b} describe the square {a}{b}{e}{d}")
    else:
        sq = t.tool("c.I46", [A, B], e + d, f"on {a}{b} describe the square {a}{b}{e}{d}")
    E, D = t.points[e], t.points[d]
    R = {a: A, b: B, c: C, e: E, d: D}
    for x, y in ((b, e), (e, d), (d, a)):
        t.step("g.join", [R[x], R[y]], f"join {x}{y}")
    t.step("g.join", [B, D], f"join the diameter {b}{d}")
    sqf = pick(sq, ["sq", P.fig_name("sq", a + b + e + d)])
    pg, right, (pAD_BE, pAB_DE) = square_is_pg(t, sqf, a + b + e + d, R, pars=True)
    # the parallel through C to AD cuts BD at G and DE at F
    lineC = parallel_line(t, C, A, D, x1, f"through {c} draw a straight line parallel to {a}{d}", [(B, D), (D, E)])
    G, pCG, _ = parallel_meet(t, C, A, D, B, D, gg, None, line=lineC)
    F, pCF, _ = parallel_meet(t, C, A, D, D, E, f, None, line=lineC)
    R.update({gg: G, f: F})
    # the parallel through G to AB cuts AD at H and BE at K
    lineG = parallel_line(t, G, A, B, x2, f"through {gg} draw a straight line parallel to {a}{b}", [(A, D), (B, E)])
    H, pGH, _ = parallel_meet(t, G, A, B, A, D, h, None, line=lineG)
    K, pGK, _ = parallel_meet(t, G, A, B, B, E, k, None, line=lineG)
    R.update({h: H, k: K})
    # CBKG is the square on CB
    eAB = t.step("def.square", [sqf], f"{a}{b} equals {a}{d}, sides of the square", result=eq([seg(a, b)], [seg(a, d)]))
    s1 = t.step("I.5", [eAB], f"{a}{b} equals {a}{d}, so the angles {a}{b}{d} and {a}{d}{b} are equal")
    s2 = t.step("I.29.ext", [pCG, F, C, D, A, G, D, B],
                f"{b}{d} falls on the parallels {c}{f} and {a}{d}: the exterior angle {b}{gg}{c} equals the interior opposite angle {gg}{d}{a}")
    s3 = t.step("fig.same_angle", [B, D, A, G], f"{gg} is on {d}{b}, so the angle {gg}{d}{a} is the angle {b}{d}{a}")
    s4 = t.step("fig.same_angle", [A, B, D, C], f"{c} is on {b}{a}, so the angle {a}{b}{d} is the angle {c}{b}{d}")
    s5 = t.step("fig.same_angle", [D, B, C, G], f"{gg} is on {b}{d}, so the angle {c}{b}{d} is the angle {c}{b}{gg}")
    x = t.step("ax.trans", [s2, s3], f"so the angle {b}{gg}{c} equals the angle {b}{d}{a}")
    x = t.step("ax.trans", [x, s1], f"which equals the angle {a}{b}{d}")
    x = t.step("ax.trans", [x, s4], f"which is the angle {c}{b}{d}")
    x = t.step("ax.trans", [x, s5], f"which is the angle {c}{b}{gg}: the angles {c}{gg}{b} and {c}{b}{gg} are equal")
    eCB_CG = t.step("I.6", [x], f"so {c}{b} equals {c}{gg}")
    pCG_BE = t.step("I.30", i30(t, pCG, pAD_BE), f"{c}{gg} and {b}{e} are both parallel to {a}{d}, so they are parallel to one another")
    pgC = t.step("def.parallelogram_from", [C, B, K, G, pGK, pCG_BE],
                 f"{c}{b} is parallel to {gg}{k} and {c}{gg} to {b}{k}: {c}{b}{k}{gg} is a parallelogram")
    i34C = t.step("I.34", [pgC], f"the opposite sides and angles of the parallelogram {c}{b}{k}{gg} are equal")
    y = t.step("fig.same_angle", [A, B, E, C], f"{c} is on {b}{a}, so the angle {a}{b}{e} is the angle {c}{b}{e}")
    y = t.step("ax.trans", [right[ang(a, b, e)], y], f"so the angle {c}{b}{e} is a right angle")
    y2 = t.step("fig.same_angle", [E, B, C, K], f"{k} is on {b}{e}, so the angle {c}{b}{e} is the angle {c}{b}{k}")
    rB = t.step("ax.trans", [y, y2], f"so the angle {c}{b}{k} is a right angle")
    z = t.step("I.29.int", [pCG_BE, C, G, B, K, C, B],
               f"{c}{b} falls on the parallels {c}{gg} and {b}{k}: the interior angles {gg}{c}{b}, {c}{b}{k} together equal two right angles")
    z = t.step("ax.subst", [z, rB], f"the angle {c}{b}{k} is a right angle", out=ang(c, b, k))
    rC = t.step("ax.cancel", [z], f"take a right angle from both: the angle {gg}{c}{b} is a right angle")
    rK = t.step("ax.trans", [rC, conclusion_naming(i34C, ang(b, c, gg))], f"the opposite angle {b}{k}{gg} equals it: it is a right angle")
    rG = t.step("ax.trans", [rB, conclusion_naming(i34C, ang(c, b, k))], f"the opposite angle {c}{gg}{k} equals the angle {c}{b}{k}: it is a right angle")
    sqC = t.step("def.square_from", [C, B, K, G, eCB_CG, conclusion_naming(i34C, seg(b, c)), conclusion_naming(i34C, seg(c, gg)),
                                     rC, rB, rK, rG],
                 f"the four sides of {c}{b}{k}{gg} are equal and its four angles right angles: it is a square")
    # HGFD is a square, on HG
    w = t.step("I.29.ext", [pGH, K, H, B, A, G, B, D],
               f"{d}{b} falls on the parallels {h}{k} and {a}{b}: the exterior angle {d}{gg}{h} equals the interior opposite angle {gg}{b}{a}")
    w1 = t.step("fig.same_angle", [D, B, A, G], f"{gg} is on {b}{d}, so the angle {gg}{b}{a} is the angle {d}{b}{a}")
    w3 = t.step("fig.same_angle", [A, D, G, H], f"{h} is on {d}{a}, so the angle {gg}{d}{a} is the angle {gg}{d}{h}")
    w = t.step("ax.trans", [w, w1], f"so the angle {d}{gg}{h} equals the angle {d}{b}{a}")
    w = t.step("ax.trans", [w, s1], f"which equals the angle {b}{d}{a}")
    w = t.step("ax.trans", [w, s3], f"which is the angle {gg}{d}{a}")
    w = t.step("ax.trans", [w, w3], f"which is the angle {gg}{d}{h}: the angles {d}{gg}{h} and {gg}{d}{h} are equal")
    eHD_HG = t.step("I.6", [w], f"so {h}{d} equals {h}{gg}")
    pHG_DE = t.step("I.30", i30(t, pGH, pAB_DE), f"{gg}{h} and {d}{e} are both parallel to {a}{b}, so they are parallel to one another")
    pgH = t.step("def.parallelogram_from", [H, G, F, D, pHG_DE, pCF],
                 f"{h}{gg} is parallel to {d}{f} and {gg}{f} to {h}{d}: {h}{gg}{f}{d} is a parallelogram")
    i34H = t.step("I.34", [pgH], f"the opposite sides and angles of the parallelogram {h}{gg}{f}{d} are equal")
    v = t.step("fig.same_angle", [A, D, E, H], f"{h} is on {d}{a}, so the angle {a}{d}{e} is the angle {h}{d}{e}")
    rD0 = t.step("def.square", [sqf], f"{a}{b}{e}{d} is a square, so its angle {a}{d}{e} is a right angle", result=eq([ang(a, d, e)], ["R"]))
    v = t.step("ax.trans", [rD0, v], f"so the angle {h}{d}{e} is a right angle")
    v2 = t.step("fig.same_angle", [E, D, H, F], f"{f} is on {d}{e}, so the angle {h}{d}{e} is the angle {h}{d}{f}")
    rD = t.step("ax.trans", [v, v2], f"so the angle {h}{d}{f} is a right angle")
    z = t.step("I.29.int", [pHG_DE, H, G, D, F, H, D],
               f"{h}{d} falls on the parallels {h}{gg} and {d}{f}: the interior angles {gg}{h}{d}, {h}{d}{f} together equal two right angles")
    z = t.step("ax.subst", [z, rD], f"the angle {h}{d}{f} is a right angle", out=ang(h, d, f))
    rH = t.step("ax.cancel", [z], f"take a right angle from both: the angle {gg}{h}{d} is a right angle")
    rF = t.step("ax.trans", [rH, conclusion_naming(i34H, ang(d, h, gg))], f"the opposite angle {gg}{f}{d} equals it: it is a right angle")
    rG2 = t.step("ax.trans", [rD, conclusion_naming(i34H, ang(h, d, f))], f"the opposite angle {h}{gg}{f} equals the angle {h}{d}{f}: it is a right angle")
    sqH = t.step("def.square_from", [H, G, F, D, eHD_HG, conclusion_naming(i34H, seg(h, gg)), conclusion_naming(i34H, seg(gg, f)),
                                     rH, rG2, rF, rD],
                 f"the four sides of {h}{gg}{f}{d} are equal and its four angles right angles: it is a square")
    # the complement ACGH is the rectangle AC, CB
    pgA = t.step("def.parallelogram_from", [A, C, G, H, pGH, pCG],
                 f"{a}{c} is parallel to {h}{gg} and {a}{h} to {c}{gg}: {a}{c}{gg}{h} is a parallelogram")
    i34A = t.step("I.34", [pgA], f"the opposite sides of the parallelogram {a}{c}{gg}{h} are equal")
    u = t.step("fig.same_angle", [B, A, D, C], f"{c} is on {a}{b}, so the angle {d}{a}{b} is the angle {d}{a}{c}")
    u = t.step("ax.trans", [right[ang(d, a, b)], u], f"so the angle {d}{a}{c} is a right angle")
    u2 = t.step("fig.same_angle", [D, A, C, H], f"{h} is on {a}{d}, so the angle {d}{a}{c} is the angle {h}{a}{c}")
    rA = t.step("ax.trans", [u, u2], f"so the angle {h}{a}{c} is a right angle")
    eAH = t.step("ax.trans", [conclusion_naming(i34A, seg(a, h)), eCB_CG], f"{a}{h} equals {c}{gg}, which equals {c}{b}: {a}{h} equals {c}{b}")
    rect1 = t.step("def.II.1", [pgA, rA, eAH],
                   f"{a}{c}{gg}{h} is right-angled at {a}: it is contained by {a}{c}, {a}{h}, and {a}{h} equals {c}{b}, so it is the rectangle {a}{c}, {c}{b}")
    # the complement GKEF is the rectangle AC, CB
    pgK = t.step("def.parallelogram_from", [G, K, E, F, pHG_DE, pCG_BE],
                 f"{gg}{k} is parallel to {f}{e} and {gg}{f} to {k}{e}: {gg}{k}{e}{f} is a parallelogram")
    i34K = t.step("I.34", [pgK], f"the opposite sides of the parallelogram {gg}{k}{e}{f} are equal")
    o = t.step("fig.same_angle", [B, E, D, K], f"{k} is on {e}{b}, so the angle {b}{e}{d} is the angle {k}{e}{d}")
    o = t.step("ax.trans", [right[ang(b, e, d)], o], f"so the angle {k}{e}{d} is a right angle")
    o2 = t.step("fig.same_angle", [D, E, K, F], f"{f} is on {e}{d}, so the angle {k}{e}{d} is the angle {k}{e}{f}")
    rE = t.step("ax.trans", [o, o2], f"so the angle {k}{e}{f} is a right angle")
    eEF = t.step("ax.trans", [conclusion_naming(i34K, seg(e, f)), conclusion_naming(i34C, seg(gg, k))], f"{e}{f} equals {gg}{k}, which equals {c}{b}")
    eEK = t.step("ax.trans", [conclusion_naming(i34K, seg(e, k)), conclusion_naming(i34H, seg(gg, f))], f"{e}{k} equals {gg}{f}, which equals {h}{d}")
    eEK = t.step("ax.trans", [eEK, eHD_HG], f"which equals {h}{gg}")
    eEK = t.step("ax.trans", [eEK, conclusion_naming(i34A, seg(a, c))], f"which equals {a}{c}: {e}{k} equals {a}{c}")
    rect2 = t.step("def.II.1", [pgK, rE, eEF, eEK],
                   f"{gg}{k}{e}{f} is right-angled at {e}: it is contained by {e}{f}, {e}{k}, which equal {c}{b}, {a}{c}, so it is the rectangle {a}{c}, {c}{b}")
    return dict(names=(e, d, gg, f, h, k), R=R, sqf=sqf, right=right, pAD_BE=pAD_BE, pAB_DE=pAB_DE, pGH=pGH, pCG=pCG,
                pCG_BE=pCG_BE, rCBE=y, eCB_CG=eCB_CG, i34A=i34A, i34C=i34C, sqC=sqC, sqH=sqH, rect1=rect1, rect2=rect2)


# ---------------------------------------------------------------- the half-right-angled figure of Book II.9 and II.10

def right_isosceles_on_half(t, X, Y, O, half, left, circle=None):
    """O the middle of XY (half: OX equal to OY): at O set up OE at right angles to XY and equal to OX, on the left
    of the direction X to Y if `left` (else on the right), and join EX, EY; `circle`, a circle with centre O
    through X that the figure has already, is used rather than drawn again. Each of the angles OEX, OEY is half a
    right angle (I.5, I.32), so XEY is right. Returns the refs the two lemmas read, by name."""
    x, y, o = (r.value["pt"] for r in (X, Y, O))
    A_ = ang
    nK = fresh_names(t, 1)[0]
    m = t.coords
    r = math.dist(m[o], m[x])
    base = [O, X, Y] if left else [O, Y, X]
    u = P.WANT["c.I11"]([b.value for b in base], nK)[0]
    d = (u[0] - m[o][0], u[1] - m[o][1])
    k = r / math.hypot(*d)
    E0 = (m[o][0] + k * d[0], m[o][1] + k * d[1])
    K = free_point(t, "c.I11", base, nK, f"at {o} draw {o}{nK} at right angles to {x}{y}", avoid=[E0], past=[E0])
    jK = t.step("g.join", [O, K], f"join {o}{nK}")
    c = circle or t.step("g.circle", [O, X], f"with centre {o} and distance {o}{x} describe a circle")
    nE = fresh_names(t, 1)[0]
    E = t.step("g.mark", [c, jK, O, X, O, K], f"mark {nE} where the circle meets {o}{nK}", result=pt(nE, *E0))
    eOE = t.step("def.circle", [c, O, X, E], f"{nE} is on the circle with centre {o} through {x}: {o}{nE} equals {o}{x}")
    eOEY = t.step("ax.trans", [eOE, half], f"{o}{x} equals {o}{y}, so {o}{nE} equals {o}{y}")
    t.step("g.join", [E, X], f"join {nE}{x}")
    t.step("g.join", [E, Y], f"join {nE}{y}")
    V1, V2 = (X, Y) if left else (Y, X)
    v1, v2 = V1.value["pt"], V2.value["pt"]
    s = t.step("fig.same_angle", [K, O, V1, E], f"{nE} is on {o}{nK}, so the angle {v1}{o}{nE} is the angle {v1}{o}{nK}")
    r1 = t.step("ax.trans", [s, pick(K, K.value["facts"][0])], f"so the angle {v1}{o}{nE} is a right angle")
    s = t.step("I.13", [E, O, X, Y], f"{nE}{o} stands on {x}{y}: the angles {nE}{o}{x}, {nE}{o}{y} together equal two right angles")
    s = t.step("ax.subst", [s, r1], f"the angle {nE}{o}{v1} is a right angle", out=A_(nE, o, v1))
    r2 = t.step("ax.cancel", [s], f"take a right angle from both: the angle {nE}{o}{v2} is a right angle")
    rX, rY = (r1, r2) if left else (r2, r1)

    def half_right(V, rV, eq_):
        """In the triangle V O E, right-angled at O with OV equal to OE: twice the angle OEV is a right angle."""
        v = V.value["pt"]
        i5 = t.step("I.5", [eq_], f"{o}{v} equals {o}{nE}: the angles {o}{v}{nE} and {o}{nE}{v} are equal")
        s = t.step("I.32.sum", [O, V, E], f"the three angles of the triangle {o}{v}{nE} together equal two right angles")
        s = t.step("ax.subst", [s, rV], f"the angle at {o} is a right angle", out=A_(v, o, nE))
        s = t.step("ax.cancel", [s], f"take a right angle from both: the angles {o}{v}{nE}, {o}{nE}{v} together make a right angle")
        return i5, t.step("ax.subst", [s, i5], f"they are equal: so twice the angle {o}{nE}{v} is a right angle", out=A_(o, v, nE))

    _, hX = half_right(X, rX, eOE)
    i5Y, hY = half_right(Y, rY, eOEY)
    w = t.step("fig.ang_sum", [X, E, Y, O], f"{nE}{o} lies within the angle {x}{nE}{y}: it is made up of the angles {x}{nE}{o}, {o}{nE}{y}")
    w = t.step("ax.doubles", [w], f"so twice the angle {x}{nE}{y} is twice the angles {x}{nE}{o}, {o}{nE}{y}")
    w = t.step("ax.subst", [w, hX], f"twice the angle {x}{nE}{o} is a right angle", out=A_(x, nE, o))
    w = t.step("ax.subst", [w, hY], f"and so is twice the angle {o}{nE}{y}: twice the angle {x}{nE}{y} is two right angles", out=A_(o, nE, y))
    rE = t.step("ax.halves", [w], f"halves of equals are equal: the angle {x}{nE}{y} is a right angle")
    return dict(E=E, nE=nE, eOE=eOE, rX=rX, rY=rY, i5Y=i5Y, hY=hY, rE=rE)


def isosceles_from_half_right(t, V, W, U, rW, h, why):
    """The triangle V W U, right-angled at W, with twice the angle at V a right angle (h): WV equals WU (I.32, I.6)."""
    v, w_, u = (r.value["pt"] for r in (V, W, U))
    s = t.step("I.32.sum", [W, V, U], f"the three angles of the triangle {w_}{v}{u} together equal two right angles")
    s = t.step("ax.subst", [s, rW], f"the angle at {w_} is a right angle", out=ang(v, w_, u))
    s = t.step("ax.cancel", [s], f"take a right angle from both: the angles at {v} and {u} together make a right angle")
    s = t.step("ax.trans", [s, h], f"and twice the angle at {v} makes a right angle")
    s = t.step("ax.cancel", [s], f"take the angle at {v} from both: the angle {w_}{u}{v} equals the angle {w_}{v}{u}")
    return t.step("I.6", [s], why)


def twice_angle_moved(t, h, sames):
    """h: twice an angle is a right angle; each (same, old) in `sames` says the angle `old` is another angle:
    twice that other angle is a right angle (put the one for the other, in both places)."""
    for sm, old in sames:
        f = P.facts_of(sm.value)[0]
        other = [x for x in f[1] + f[2] if x != old][0]
        h = t.step("ax.subst", [h, sm], f"the angle {old[2:]} is the angle {other[2:]}: put the one for the other", out=old)
        h = t.step("ax.subst", [h, sm], f"and again: twice the angle {other[2:]} is a right angle", out=old)
    return h
