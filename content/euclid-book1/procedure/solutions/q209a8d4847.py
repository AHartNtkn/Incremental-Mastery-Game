KIND = "locus"

# Given two straight lines AB, CD (the bases, given in length and position) and an area (the triangle XYZ), the
# vertex P of the triangles ABP, CDP whose areas together equal the area lies on a straight line.
#
# The method. Where the bases' straight lines meet, at O, cut off on the arms of the angle the vertex lies in OE
# equal to AB and OF equal to CD: the triangle on AB with vertex P equals OEP (I.38, through P the parallel to AB),
# and the one on CD equals OFP. So OEP, OPF together equal the area. Where the area is greater than the triangle
# OEF the vertex lies beyond EF, where it is less within the triangle OEF (each read from the given vertex V), and
# the triangles EVF, EWF of two such vertices V, W are equal, so VW is parallel to EF (I.39); every point of VW in
# the angle is such a vertex (I.37). Where the area equals OEF (a boundary, stated as the given h3, with no vertex
# given) the locus in the angle is EF itself: every point of EF is such a vertex, a point beyond EF makes the
# triangles together greater than the area, a point within OEF less. The four angles the lines make are each searched
# in turn: which is the arm of each line is part of the configuration below.
# Where the bases' straight lines are parallel (stated as the given h0), with DG (or DH) on CD's straight line equal
# to AB, ABDG (ABHD) is a parallelogram: the vertex between the parallels makes ABQ, GDQ together half of it (lemma),
# so the triangles ABQ, CDQ together are ABG and CGQ; the vertex beyond AB makes DHQ the triangles ABQ, ABD together
# (lemma), so CHQ is ABQ, CDQ and ABD together. Either way two such vertices V, W stand on one base (CG, CH) with
# equal triangles, VW is parallel to it (I.39), and every point of VW is such a vertex (I.37).
#
# The configurations, each its own figure (LOG 11). Where the lines meet: the area greater than OEF, less, or equal;
# and for each base, where O lies on its straight line and on which side of the other base's straight line the
# vertex (or the angle searched) is:
#   cut     O beyond A (O, A, B in order), the vertex on B's side: OE is cut off from OB (OB greater than AB)
#   out     O beyond A, the vertex on the other side: BA produced beyond A, AE cut off equal to BO, so OE is AB
#   in      O between A and B, the vertex on B's side: AB produced beyond B, BE cut off equal to AO, so OE is AB
#   end     O at A (A on CD's straight line, a boundary stated as the given l0), the vertex on B's side: E is B
#   endout  O at A, the vertex on the other side: BA produced beyond A, AE cut off equal to AB
# and how O is found: beyond both bases (Postulate 5, through the parallel AK to CD), within one of them (seen
# where the lines are drawn), or given (A on CD's straight line, or the bases drawn from one point A). The
# lettering takes A as the end nearer O (or, O within AB, B on the vertex's side), and AB for the base whose class
# comes first. A pair left out is the letter exchange of a written one, or has the steps of a written one less
# some (O within both bases: no straight line is produced to find O).
# Where the bases' straight lines are parallel: the vertex between them, CD the greater (stated as the given h4; the
# other way round is the letter exchange), or beyond AB's straight line (beyond CD's is the letter exchange). With
# the bases equal and the vertex between the parallels the item's assertion fails: G falls on C, and the triangles
# together equal the triangle ABC for every point between the parallels, so the vertices make no straight line.

import math

PAIRS = [("post5", "cut", "cut"), ("post5", "cut", "out"), ("post5", "out", "out"),
         ("direct", "cut", "in"), ("direct", "out", "in"),
         ("atA", "end", "cut"), ("atA", "end", "out"), ("atA", "end", "in"),
         ("atA", "endout", "cut"), ("atA", "endout", "out"), ("atA", "endout", "in"),
         ("common", "end", "end"), ("common", "end", "endout"), ("common", "endout", "endout")]
AREAS = ("greater", "less", "equal")
MEET_NAME = {"post5": "lines_meet_beyond_both_bases", "direct": "lines_meet_within_a_base", "atA": "lines_meet_at_an_end",
             "common": "bases_from_one_point"}

# the place of each base's ends along its straight line from O, the vertex's side positive
POS = {"cut": (0.15, 0.45), "out": (-0.15, -0.45), "in": (-0.12, 0.18), "end": (0.0, 0.3), "endout": (0.0, -0.3)}
L1, L2 = 0.3, 0.24
TURN, OPEN = 8.0, 64.0
K_AREA = {"greater": 1.38, "less": 0.62, "equal": 1.0}
S_V, S_W, S_P = 0.3, 0.66, 0.86


def _place(local, extra=()):
    """Turn the figure and fit it in the unit square."""
    th = math.radians(TURN)
    rot = lambda q: (q[0] * math.cos(th) - q[1] * math.sin(th), q[0] * math.sin(th) + q[1] * math.cos(th))
    pts = {k: rot(v) for k, v in local.items()}
    allp = list(pts.values()) + [rot(q) for q in extra]
    xs, ys = [q[0] for q in allp], [q[1] for q in allp]
    k = 0.84 / max(max(xs) - min(xs), max(ys) - min(ys))
    return {n: (0.08 + k * (q[0] - min(xs)), 0.08 + k * (q[1] - min(ys))) for n, q in pts.items()}


def _xyz(local, area, at):
    """X, Y, Z: a triangle of the given area, its base XY 0.3 long, beside the figure at `at`."""
    h = 2 * area / 0.3
    local["X"], local["Y"] = at, (at[0] + 0.3, at[1])
    local["Z"] = (at[0] + 0.11, at[1] + h)


def _meet_figure(meet, c1, c2, area):
    """The given points, and the places of the points the solution takes (P, and Q, S where the area equals OEF)."""
    u1 = (1.0, 0.0)
    u2 = (math.cos(math.radians(OPEN)), math.sin(math.radians(OPEN)))
    at = lambda u, s: (s * u[0], s * u[1])
    a, b = POS[c1]
    c, d = (L2 / L1 * x for x in POS[c2])
    loc = {"A": at(u1, a), "B": at(u1, b), "D": at(u2, d)}
    if meet != "common":
        loc["C"] = at(u2, c)
    E0, F0 = at(u1, L1), at(u2, L2)
    on = lambda k, s: (k * ((1 - s) * E0[0] + s * F0[0]), k * ((1 - s) * E0[1] + s * F0[1]))
    k = K_AREA[area]
    spots = {}
    if area != "equal":
        loc["V"], loc["W"] = on(k, S_V), on(k, S_W)
        spots["P"] = on(k, S_P)
    else:
        spots.update(P=on(1, 0.55), Q=on(K_AREA["greater"], 0.4), S=on(K_AREA["less"], 0.42))
    oef = 0.5 * abs(P.cross(E0, F0))
    pts = list(loc.values()) + list(spots.values()) + [E0, F0, (0.0, 0.0)]
    _xyz(loc, k * oef, (max(q[0] for q in pts) + 0.12, min(q[1] for q in pts)))
    names_ = list(spots)
    placed = _place(dict(loc, **{"_" + n: spots[n] for n in names_}), extra=[(0.0, 0.0), E0, F0])
    return {n: q for n, q in placed.items() if not n.startswith("_")}, {n: placed["_" + n] for n in names_}


def solve():
    out = []
    g0 = goal0 = None
    for meet, c1, c2 in PAIRS:
        for area in AREAS:
            g, t = _meet_trace(meet, c1, c2, area)
            if g0 is None:
                g0, goal0 = g, t.goal
            out.append((f"{MEET_NAME[meet]}_{c1}_{c2}_area_{area}", t))
    for where in PARALLEL:
        g, t = _par_trace(where)
        if g0 is None:
            g0, goal0 = g, t.goal
        out.append((f"parallel_bases_vertex_{where}", t))
    g0["goal"] = goal0    # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g0, out


PARALLEL = ("between", "beyond")


def _meet_trace(meet, c1, c2, area):
    common = meet == "common"
    c_ = "A" if common else "C"
    o = "O" if meet in ("post5", "direct") else "A"
    e = "B" if c1 == "end" else "E"
    f = "D" if c2 == "end" else "F"
    m0, spots = _meet_figure(meet, c1, c2, area)
    g = {n: pt(n, *p) for n, p in m0.items()}
    vs = ["V", "W"] if area != "equal" else []
    g.update(segs("AB", c_ + "D", "XY", "YZ", "XZ", *[q + x for q in vs for x in sorted({"A", "B", c_, "D"})]))
    if area != "equal":
        # two vertices V, W for which the triangles on AB and CD together equal the given triangle XYZ
        g.update(h1=eq([tri("V", "A", "B"), tri("V", c_, "D")], [tri("X", "Y", "Z")]),
                 h2=eq([tri("W", "A", "B"), tri("W", c_, "D")], [tri("X", "Y", "Z")]))
    if meet == "atA":
        # the boundary: A on the straight line CD, in the order the figure has
        g.update(l0=["line", P.order_on_line(["A", "C", "D"], m0)])
    if area == "equal":
        # the boundary: the given area equal to the triangle the method's OE, OF cut off (the vertex then on EF);
        # where that triangle is ABD itself (the bases from one point, the vertex on B's and D's sides) it is drawn
        g.update(h3=eq([tri("X", "Y", "Z")], [tri(o, e, f)]))
        if o + e + f == "ABD":
            g.update(segs("BD"))
    goal_area = eq([tri("P", "A", "B"), tri("P", c_, "D")], [tri("X", "Y", "Z")])
    goal = [P.par("VW", e + f), goal_area] if area != "equal" else \
        [goal_area, P.gt([tri("Q", "A", "B"), tri("Q", c_, "D")], [tri("X", "Y", "Z")]),
         P.gt([tri("X", "Y", "Z")], [tri("S", "A", "B"), tri("S", c_, "D")])]
    t = Trace(g)
    t.goal = goal
    R = t.points
    m = t.coords
    A, B, D = (R[n] for n in "ABD")
    C = R[c_]
    V, W = R.get("V"), R.get("W")
    t.__dict__.setdefault("reserved", []).extend([n for n in "OEFPQS" if n not in m])
    if common:
        t.__dict__["reserved"].append("C")
    if area == "equal":
        t.plan(list(AREAS), area, "how the given area compares with the triangle OEF that OE, OF cut off, OE equal to AB and OF to CD on the arms of the angle searched: the vertices then lie beyond EF, within the triangle OEF, or on EF",
               f"the given area is equal to the triangle {o}{e}{f} (the given h3)")

    # ---- the angle the vertex lies in: on which arm of each base's straight line from O
    arm = {"cut": "same", "in": "same", "end": "same", "out": "opposite", "endout": "opposite"}
    if area != "equal":
        sAB = t.step("rec.side", [C, D, B, V], "", decision=(["same", "opposite"], f"whether V lies on B's side of the straight line {c_}D or on the other: the arm of AB's straight line that bounds the angle V lies in"))
        t.steps[-1]["reason"] = f"V lies on {'the same side of' if sAB.value == 'same' else 'the other side of'} {c_}D {'as' if sAB.value == 'same' else 'from'} B"
        sCD = t.step("rec.side", [A, B, D, V], "", decision=(["same", "opposite"], "whether V lies on D's side of the straight line AB or on the other: the arm of CD's straight line that bounds the angle V lies in"))
        t.steps[-1]["reason"] = f"V lies on {'the same side of' if sCD.value == 'same' else 'the other side of'} AB {'as' if sCD.value == 'same' else 'from'} D"
        assert (sAB.value, sCD.value) == (arm[c1], arm[c2])
    else:
        # no vertex is given: the solution takes each of the four angles the straight lines make in turn, and this
        # trace the one on these sides
        side = lambda x, ln, pt_: f"on {pt_}'s side of {ln}" if x == "same" else f"on the other side of {ln} from {pt_}"
        opts = [f"{side(x, c_ + 'D', 'B')}, {side(y, 'AB', 'D')}" for x in ("same", "opposite") for y in ("same", "opposite")]
        t.plan(opts, f"{side(arm[c1], c_ + 'D', 'B')}, {side(arm[c2], 'AB', 'D')}",
               "which of the four angles the straight lines of the bases make is searched for the vertex: each in turn",
               f"search the angle {side(arm[c1], c_ + 'D', 'B')} and {side(arm[c2], 'AB', 'D')}")

    # ---- O, where the bases' straight lines meet
    if meet == "post5":
        K = free_point(t, "c.I31.line", [A, C, D], trace_fresh(t, 1, prefer="K")[0], "through A draw a straight line parallel to CD")
        t.step("g.join", [A, K], f"join A{K.value['pt']}")
        O = line_meet(t, B, A, D, C, "O")
    elif meet == "direct":
        O = line_meet(t, B, A, D, C, "O")
    else:
        O = A

    def ray_of(p, q):
        for kind, x, y, ref in t.objs:
            if kind == "ray" and (x, y) == (p, q):
                return ref
        return None

    def cut(a, b, cls, name):
        """OE on the vertex's arm of the straight line ab, equal to ab: E and the fact OE = ab (None where E is b)."""
        Ar, Br = R[a], R[b]
        if cls == "end":
            return Br, None
        if cls == "cut":
            if not t.drawn(o, a):
                # O given on the straight line ab (A on CD's straight line): the line is drawn to it
                t.produce(Br, Ar, f"produce {b}{a} beyond {a}: it reaches {o}, which is on the straight line {a}{b} (the given l0)")
            s = t.step("fig.seg_sum", [O, Ar, Br], f"{a} is on {o}{b}: {o}{b} is {o}{a}, {a}{b} together")
            s = pick(t.step("ax.whole_part_sum", [s], f"the whole {o}{b} is greater than its part {a}{b}"), P.gt([seg(o, b)], [seg(a, b)]))
            E = t.tool("c.I3.on", [Br, O, Ar, Br, s], name, f"{o}{b} is greater than {a}{b}: from {o} along {o}{b} cut off {o}{name} equal to {a}{b}")
            return E, pick(E, P.facts_of(E.value)[0])
        if cls == "endout":
            ray = ray_of(b, a) or t.produce(Br, Ar, f"produce {b}{a} beyond {a}")
            E = t.tool("c.I3", [ray, Br, Ar, Ar, Br], name, f"from {b}{a} produced beyond {a} cut off {a}{name} equal to {a}{b}")
            return E, pick(E, P.facts_of(E.value)[0])
        if cls == "out":
            ray = ray_of(b, a) or t.produce(Br, Ar, f"produce {b}{a} beyond {a}")
            E = t.tool("c.I3", [ray, Br, Ar, Br, O], name, f"from {b}{a} produced beyond {a} cut off {a}{name} equal to {b}{o}: it reaches past {o}, {b}{o} being greater than {a}{o}")
            f0 = pick(E, P.facts_of(E.value)[0])
            x1 = t.step("fig.seg_sum", [Ar, O, E], f"{o} is on {a}{name}: {a}{name} is {a}{o}, {o}{name} together")
            x2 = t.step("fig.seg_sum", [Br, Ar, O], f"{a} is on {b}{o}: {b}{o} is {b}{a}, {a}{o} together")
            w = t.step("ax.trans", [x1, f0], f"{a}{name} equals {b}{o}: so {a}{o}, {o}{name} together equal {b}{o}")
            w = t.step("ax.trans", [w, x2], f"and so equal {b}{a}, {a}{o} together")
            return E, t.step("ax.cancel", [w], f"take away {a}{o}: {o}{name} equals {a}{b}")
        # in: O between a and b
        ray = t.produce(Ar, Br, f"produce {a}{b} beyond {b}")
        E = t.tool("c.I3", [ray, Ar, Br, Ar, O], name, f"from {a}{b} produced beyond {b} cut off {b}{name} equal to {a}{o}")
        f0 = pick(E, P.facts_of(E.value)[0])
        x1 = t.step("fig.seg_sum", [O, Br, E], f"{b} is on {o}{name}: {o}{name} is {o}{b}, {b}{name} together")
        x2 = t.step("fig.seg_sum", [Ar, O, Br], f"{o} is on {a}{b}: {a}{b} is {a}{o}, {o}{b} together")
        w = t.step("ax.subst", [x1, f0], f"{b}{name} equals {a}{o}: {o}{name} is {o}{b}, {a}{o} together", out=seg(b, name))
        return E, t.step("ax.trans", [w, x2], f"so {o}{name} equals {a}{b}")

    E, oe = cut("A", "B", c1, "E")
    F, of = cut(c_, "D", c2, "F")
    if not t.drawn(e, f):
        t.step("g.join", [E, F], f"join {e}{f}")

    def corners(q, x, y, u, w):
        """The places on the parallel through q where I.38's proof puts a corner of its parallelograms (each
        base's end moved by the vector from the other end to q): the point taken on the parallel is kept apart
        from them, so that it is not one of the proof's points by accident."""
        out = []
        for X_, Y_ in ((x, y), (y, x), (u, w), (w, u)):
            out.append((m[X_][0] + m[q][0] - m[Y_][0], m[X_][1] + m[q][1] - m[Y_][1]))
        return out

    def join(p, q):
        if not t.drawn(p, q):
            t.step("g.join", [R[p], R[q]], f"join {p}{q}")

    def to_bases(Q):
        """Through Q the parallels to AB and CD: the triangles on AB and CD with vertex Q equal the triangles OEQ,
        OFQ (I.38). Returns (ABQ = OEQ, CDQ = OFQ), each None where the base is OE itself; Q joined to O, E, F."""
        q = Q.value["pt"]
        res = []
        for (a, b), Er, fact in (((A, B), E, oe), ((C, D), F, of)):
            if fact is None:
                res.append(None)
                continue
            an, bn, en = a.value["pt"], b.value["pt"], Er.value["pt"]
            k = trace_fresh(t, 1)[0]
            Kq = free_point(t, "c.I31.line", [Q, a, b], k, f"through {q} draw {q}{k} parallel to {an}{bn}",
                            avoid=corners(q, an, bn, o, en), avoid_lines=[(m[an], m[bn])])
            res.append(t.step("I.38", [fact, pick(Kq, P.facts_of(Kq.value)[0]), a, b, O, Er, Q, Q, Kq],
                              f"{an}{bn} equals {o}{en}, in one straight line, and {q} is on the parallel {q}{k}: the triangles {an}{bn}{q} and {o}{en}{q} are equal"))
        for x in (o, e, f):
            join(q, x)
        return res

    def parts(Q):
        """The triangles OEQ, OQF, EQF and the triangle OEF: beyond EF, OEQ and OQF make up the figure OEQF, which
        is OEF and EQF; within the triangle OEF, OEF is OEQ, OQF and EQF."""
        q = Q.value["pt"]
        if area == "greater":
            a1 = t.step("fig.area_split", [O, E, Q, F, O, Q], f"{o}{q} cuts the figure {o}{e}{q}{f} into the triangles {o}{e}{q}, {o}{q}{f}")
            a2 = t.step("fig.area_split", [O, E, Q, F, E, F], f"{e}{f} cuts the figure {o}{e}{q}{f} into the triangles {o}{e}{f}, {e}{q}{f}")
            return a1, a2
        gn = trace_fresh(t, 1)[0]
        G_ = line_meet(t, O, Q, E, F, gn)
        s1 = t.step("fig.area_split_tri", [O, E, F, G_], f"{gn} is on {e}{f}: the triangle {o}{e}{f} is the triangles {o}{e}{gn}, {o}{gn}{f}")
        s2 = t.step("fig.area_split_tri", [E, O, G_, Q], f"{q} is on {o}{gn}: the triangle {e}{o}{gn} is the triangles {e}{o}{q}, {e}{q}{gn}")
        s3 = t.step("fig.area_split_tri", [F, O, G_, Q], f"{q} is on {o}{gn}: the triangle {f}{o}{gn} is the triangles {f}{o}{q}, {f}{q}{gn}")
        s4 = t.step("fig.area_split_tri", [Q, E, F, G_], f"{gn} is on {e}{f}: the triangle {q}{e}{f} is the triangles {q}{e}{gn}, {q}{gn}{f}")
        w = t.step("ax.subst", [s1, s2], f"so the triangle {o}{e}{f} is the triangles {e}{o}{q}, {e}{q}{gn}, {o}{gn}{f}", out=tri(e, o, gn))
        w = t.step("ax.subst", [w, s3], f"and the triangles {e}{o}{q}, {e}{q}{gn}, {f}{o}{q}, {f}{q}{gn}", out=tri(f, o, gn))
        w = t.step("ax.subst", [w, s4], f"the triangles {e}{q}{gn}, {f}{q}{gn} make up the triangle {e}{q}{f}: the triangle {o}{e}{f} is the triangles {o}{e}{q}, {o}{q}{f}, {e}{q}{f}",
                   out=tri(e, q, gn))
        return (w,)

    def to_oef(w0, t1, t2, q, sub=None):
        """From the triangles ABq, CDq together equal to XYZ (w0) to OEq, OFq together equal to XYZ."""
        s = sub or t
        w = w0
        if t1 is not None:
            w = s.step("ax.subst", [w, t1], f"the triangle AB{q} equals {o}{e}{q}", out=tri("A", "B", q))
        if t2 is not None:
            w = s.step("ax.subst", [w, t2], f"the triangle {c_}D{q} equals {o}{f}{q}", out=tri(c_, "D", q))
        if w is not w0:
            s.steps[-1]["reason"] += f": the triangles {o}{e}{q}, {o}{f}{q} together equal XYZ"
        return w

    def with_area(Q, w0, t1, t2, sp):
        """Beyond EF, OEF and EQF together equal XYZ; within, OEF equals XYZ and EQF together."""
        q = Q.value["pt"]
        w = to_oef(w0, t1, t2, q)
        if area == "greater":
            a1, a2 = sp
            w = t.step("ax.subst", [w, a1], f"the triangles {o}{e}{q}, {o}{q}{f} make up the figure {o}{e}{q}{f}: it equals XYZ")
            return t.step("ax.subst", [w, a2], f"so the triangles {o}{e}{f}, {e}{q}{f} together equal XYZ")
        (s_,) = sp
        return t.step("ax.subst", [s_, w], f"put XYZ for the triangles {o}{e}{q}, {o}{q}{f}: the triangle {o}{e}{f} equals XYZ and {e}{q}{f} together")

    if area != "equal":
        # ---- V and W: the triangles EVF, EWF are equal, so VW is parallel to EF
        base = {}
        for Q in (V, W):
            q = Q.value["pt"]
            if q == "W":
                t.step("rec.inside", [O, E, F, W], f"W lies within the angle {e}{o}{f}",
                       decision=(["inside", "outside", "opposite"], f"where W lies with respect to the angle {e}{o}{f}: in the angle V lies in, or another"))
            t.step("rec.side", [E, F, O, Q], f"{q} and {o} lie on {'opposite sides' if area == 'greater' else 'the same side'} of {e}{f}",
                   decision=(["opposite", "same"], f"whether {q} lies beyond {e}{f} from {o} or on {o}'s side"))
            t1, t2 = to_bases(Q)
            base[q] = with_area(Q, t.g("h1" if q == "V" else "h2"), t1, t2, parts(Q))
        if area == "greater":
            w = t.step("ax.trans", [base["V"], base["W"]], f"the triangles {o}{e}{f}, {e}V{f} together equal the triangles {o}{e}{f}, {e}W{f} together")
            w = t.step("ax.cancel", [w], f"take away the triangle {o}{e}{f}: the triangles {e}V{f}, {e}W{f} are equal")
        else:
            w = t.step("ax.trans", [base["V"], base["W"]], f"XYZ and {e}V{f} together equal XYZ and {e}W{f} together, each being the triangle {o}{e}{f}")
            w = t.step("ax.cancel", [w], f"take away XYZ: the triangles {e}V{f}, {e}W{f} are equal")
        par_ = t.step("I.39", [w, w, E, F, E, F, V, W], f"the equal triangles {e}V{f}, {e}W{f} are on the same base {e}{f} and on the same side of it: they are between the same parallels, VW parallel to {e}{f}")
        # ---- every point of the straight line VW within the angle is such a vertex
        t.step("g.join", [V, W], "join VW")
        ray = t.produce(V, W, "produce VW beyond W")
        Vm, Wm = m["V"], m["W"]
        k = (S_P - S_V) / (S_W - S_V)
        pat = (Vm[0] + k * (Wm[0] - Vm[0]), Vm[1] + k * (Wm[1] - Vm[1]))
        inside = f"within the angle {e}{o}{f}" if area == "greater" else f"within the triangle {o}{e}{f}"
        Pp = t.step("g.point", [ray, V, W], f"take any point P on VW produced, {inside}", result=pt("P", *pat),
                    free=f"any point of the straight line VW {inside}: the same argument")
        t.step("rec.inside", [O, E, F, Pp], f"P lies within the angle {e}{o}{f}",
               decision=(["inside", "outside", "opposite"], f"where P lies with respect to the angle {e}{o}{f}"))
        t.step("rec.side", [E, F, O, Pp], f"P and {o} lie on {'opposite sides' if area == 'greater' else 'the same side'} of {e}{f}",
               decision=(["opposite", "same"], f"whether P lies beyond {e}{f} from {o} or on {o}'s side"))
        for x in sorted({"A", "B", c_, "D"}):
            join("P", x)
        e_ = t.step("I.37", [par_, E, F, V, Pp], f"the triangles {e}{f}V, {e}{f}P are on the same base {e}{f} and between the same parallels {e}{f}, VW: they are equal")
        t1, t2 = to_bases(Pp)
        sp_ = parts(Pp)
        if area == "greater":
            a1, a2 = sp_
            w = t.step("ax.subst", [base["V"], e_], f"the triangle {e}V{f} equals {e}P{f}: so the triangles {o}{e}{f}, {e}P{f} together equal XYZ", out=tri(e, f, "V"))
            w = t.step("ax.subst", [w, a2], f"the triangles {o}{e}{f}, {e}P{f} make up the figure {o}{e}P{f}: it equals XYZ")
            w = t.step("ax.subst", [w, a1], f"the figure {o}{e}P{f} is the triangles {o}{e}P, {o}P{f}: they together equal XYZ")
        else:
            (s_,) = sp_
            w = t.step("ax.subst", [base["V"], e_], f"the triangle {e}V{f} equals {e}P{f}: so the triangle {o}{e}{f} equals XYZ and {e}P{f} together", out=tri(e, f, "V"))
            w = t.step("ax.trans", [w, s_], f"and it is the triangles {o}{e}P, {o}P{f}, {e}P{f}: so XYZ and {e}P{f} together equal the triangles {o}{e}P, {o}P{f}, {e}P{f}")
            w = t.step("ax.cancel", [w], f"take away the triangle {e}P{f}: XYZ equals the triangles {o}{e}P, {o}P{f} together")
        _back(t, w, t1, t2, o, e, f, c_, "the straight line VW")
        return g, t

    # ---- the area equal to OEF: every point of EF is such a vertex, no point beyond EF or within OEF is
    def taken(name, where, reason, free):
        Q = t.step("g.point", [], reason, result=pt(name, *spots[name]), free=free)
        t.step("rec.inside", [O, E, F, Q], f"{name} lies within the angle {e}{o}{f}",
               decision=(["inside", "outside", "opposite"], f"where {name} lies with respect to the angle {e}{o}{f}"))
        t.step("rec.side", [E, F, O, Q], f"{name} and {o} lie on {'opposite sides' if where == 'beyond' else 'the same side'} of {e}{f}",
               decision=(["opposite", "same"], f"whether {name} lies beyond {e}{f} from {o} or on {o}'s side"))
        for x in sorted({"A", "B", c_, "D"}):
            join(name, x)
        return Q

    ef = next(ref for kind, x, y, ref in t.objs if kind == "seg" and {x, y} == {e, f})
    Pp = t.step("g.point", [ef, R[ef.value["seg"][0]], R[ef.value["seg"][1]]], f"take any point P on {e}{f}",
                result=pt("P", *spots["P"]), free=f"any point of {e}{f}: the same argument")
    for x in sorted({"A", "B", c_, "D"}):
        join("P", x)
    t1, t2 = to_bases(Pp)
    s_ = t.step("fig.area_split_tri", [O, E, F, Pp], f"P is on {e}{f}: the triangle {o}{e}{f} is the triangles {o}{e}P, {o}P{f}")
    w = t.step("ax.trans", [t.g("h3"), s_], f"XYZ equals the triangle {o}{e}{f}: so XYZ equals the triangles {o}{e}P, {o}P{f} together")
    _back(t, w, t1, t2, o, e, f, c_, "", "P")
    _tail(t, t1, t2, f"so XYZ equals the triangles ABP, {c_}DP together", f"every point of {e}{f} is such a vertex")
    # a point beyond EF
    Q = taken("Q", "beyond", f"take any point Q within the angle {e}{o}{f}, beyond {e}{f}", f"any point of the angle beyond {e}{f}: the same argument")
    t1, t2 = to_bases(Q)
    a1 = t.step("fig.area_split", [O, E, Q, F, O, Q], f"{o}Q cuts the figure {o}{e}Q{f} into the triangles {o}{e}Q, {o}Q{f}")
    a2 = t.step("fig.area_split", [O, E, Q, F, E, F], f"{e}{f} cuts the figure {o}{e}Q{f} into the triangles {o}{e}{f}, {e}Q{f}")
    w = pick(t.step("ax.whole_part_sum", [a2], f"the whole {o}{e}Q{f} is greater than its part {o}{e}{f}"), P.gt([P.quad(o, e, "Q", f)], [tri(o, e, f)]))
    w = t.step("ax.subst", [w, t.g("h3")], f"the triangle {o}{e}{f} equals XYZ: the figure {o}{e}Q{f} is greater than XYZ", out=tri(o, e, f))
    w = t.step("ax.subst", [w, a1], f"the figure {o}{e}Q{f} is the triangles {o}{e}Q, {o}Q{f}: they together are greater than XYZ")
    _back(t, w, t1, t2, o, e, f, c_, "", "Q")
    _tail(t, t1, t2, f"so the triangles ABQ, {c_}DQ together are greater than XYZ", f"no point beyond {e}{f} is such a vertex")
    # a point within the triangle OEF
    S_ = taken("S", "within", f"take any point S within the triangle {o}{e}{f}", f"any point within the triangle {o}{e}{f}: the same argument")
    t1, t2 = to_bases(S_)
    (s_,) = parts(S_)
    w = t.step("ax.whole_part_parts", [s_], f"the whole triangle {o}{e}{f} is greater than its parts {o}{e}S, {o}S{f} together",
               result=P.gt([tri(o, e, f)], [tri(o, e, "S"), tri(o, "S", f)]))
    w = t.step("ax.subst", [w, t.g("h3")], f"the triangle {o}{e}{f} equals XYZ: XYZ is greater than the triangles {o}{e}S, {o}S{f} together", out=tri(o, e, f))
    _back(t, w, t1, t2, o, e, f, c_, "", "S")
    _tail(t, t1, t2, f"so XYZ is greater than the triangles ABS, {c_}DS together",
          f"no point within the triangle {o}{e}{f} is such a vertex: the locus is the straight line {e}{f}")
    return g, t


def _tail(t, t1, t2, said, then):
    """End the last step's reason: what the substitutions gave (where there were any), then what follows."""
    t.steps[-1]["reason"] += (f": {said}, and {then}" if (t1, t2) != (None, None) else f", and {then}")


def _back(t, w, t1, t2, o, e, f, c_, locus, q="P"):
    """From XYZ and the triangles OEq, OqF together back to the triangles ABq, CDq."""
    if t1 is not None:
        w = t.step("ax.subst", [w, t1], f"the triangle {o}{e}{q} equals AB{q}", out=tri(o, e, q))
    if t2 is not None:
        w = t.step("ax.subst", [w, t2], f"the triangle {o}{f}{q} equals {c_}D{q}", out=tri(o, f, q))
    if locus and t1 is None and t2 is None:
        t.steps[-1]["reason"] += f", and the locus is {locus}"
    elif locus:
        t.steps[-1]["reason"] += f": so the triangles AB{q}, {c_}D{q} together equal XYZ, and the locus is {locus}"


def _par_figure(where):
    """AB on the upper straight line, CD on the lower, A to B and C to D the same way; V, W, the point P the solution
    takes, and X, Y, Z a triangle of the area the triangles ABV, CDV make together."""
    if where == "between":
        loc = {"A": (0.0, 0.32), "B": (0.26, 0.32), "C": (-0.12, 0.0), "D": (0.36, 0.0),
               "V": (-0.1, 0.14), "W": (0.16, 0.14)}
        spot = (0.46, 0.14)
    else:
        loc = {"A": (0.0, 0.25), "B": (0.26, 0.25), "C": (-0.1, 0.0), "D": (0.3, 0.0),
               "V": (-0.05, 0.4), "W": (0.2, 0.4)}
        spot = (0.45, 0.4)
    tri_ = lambda p, q, r: 0.5 * abs(P.cross(P.sub(q, p), P.sub(r, p)))
    area = tri_(loc["A"], loc["B"], loc["V"]) + tri_(loc["C"], loc["D"], loc["V"])
    pts = list(loc.values()) + [spot, (loc["D"][0] + 0.26, 0.0)]
    _xyz(loc, area, (max(q[0] for q in pts) + 0.12, 0.0))
    placed = _place(dict(loc, _P=spot), extra=[(loc["D"][0] + 0.26, 0.0)])
    return {n: q for n, q in placed.items() if n != "_P"}, placed["_P"]


def _par_trace(where):
    m0, spot = _par_figure(where)
    g = {n: pt(n, *p) for n, p in m0.items()}
    g.update(segs("AB", "CD", "XY", "YZ", "XZ", *[q + x for q in "VW" for x in "ABCD"]))
    g.update(h0=P.par("AB", "CD"),
             h1=eq([tri("V", "A", "B"), tri("V", "C", "D")], [tri("X", "Y", "Z")]),
             h2=eq([tri("W", "A", "B"), tri("W", "C", "D")], [tri("X", "Y", "Z")]))
    if where == "between":
        g.update(h4=P.gt([seg("C", "D")], [seg("A", "B")]))
    t = Trace(g)
    k_ = "G" if where == "between" else "H"
    t.goal = [P.par("VW", "C" + k_), eq([tri("P", "A", "B"), tri("P", "C", "D")], [tri("X", "Y", "Z")])]
    R = t.points
    A, B, C, D, V, W = (R[n] for n in "ABCDVW")
    h0 = t.g("h0")
    t.__dict__.setdefault("reserved", []).extend("GHP")
    t.plan(["meet", "parallel"], "parallel", "whether the straight lines of the bases meet, or are parallel",
           "the straight lines of the bases are parallel (the given h0)")
    for Q in (V, W):
        q = Q.value["pt"]
        t.step("rec.side", [A, B, D, Q], f"{q} lies on {'the same side of AB as D' if where == 'between' else 'the other side of AB from D'}",
               decision=(["same", "opposite"], f"whether {q} lies on D's side of AB, towards CD, or beyond AB"))
        if where == "between":
            t.step("rec.side", [C, D, A, Q], f"{q} lies on the same side of CD as A: between the parallels",
                   decision=(["same", "opposite"], f"whether {q} lies on A's side of CD or beyond CD"))
    lem = (triangles_on_opposite_sides_of_parallelogram_from_point_between_together_half_of_it if where == "between" else
           triangle_on_far_side_of_parallelogram_exceeds_one_on_near_side_by_half_of_it)
    if where == "between":
        # the parallelogram ABDG, GD cut off from DC equal to AB
        K = t.tool("c.I3.on", [C, D, A, B, t.g("h4")], "G", "DC is greater than AB (the given h4): from D along DC cut off DG equal to AB")
        eK = pick(K, P.facts_of(K.value)[0])
        pK = t.step("fig.par_on_line", [h0, D, C, K], "G is on DC, so DG is parallel to AB")
        t.step("g.join", [A, K], "join AG")
        t.step("g.join", [B, D], "join BD")
        p2 = pick(t.step("I.33", [eK, pK, A, B, K, D], "AB and GD are equal and parallel, and AG, BD join their ends towards the same parts: AG is parallel to BD"),
                  P.par("AG", "BD"))
        pg = t.step("def.parallelogram_from", [A, B, D, K, pK, p2], "AB is parallel to GD and AG to BD: ABDG is a parallelogram")
        Y_, X_ = D, K
    else:
        # the parallelogram ABHD, DH cut off from CD produced equal to AB
        ray = t.produce(C, D, "produce CD beyond D")
        K = t.tool("c.I3", [ray, C, D, A, B], "H", "from CD produced beyond D cut off DH equal to AB")
        eK = pick(K, P.facts_of(K.value)[0])
        pK = t.step("fig.par_on_line", [h0, D, C, K], "H is on CD produced, so DH is parallel to AB")
        t.step("g.join", [A, D], "join AD")
        t.step("g.join", [B, K], "join BH")
        p2 = pick(t.step("I.33", [eK, pK, A, B, D, K], "AB and DH are equal and parallel, and AD, BH join their ends towards the same parts: AD is parallel to BH"),
                  P.par("AD", "BH"))
        pg = t.step("def.parallelogram_from", [A, B, K, D, pK, p2], "AB is parallel to DH and AD to BH: ABHD is a parallelogram")
        Y_, X_ = K, D
    x_, y_ = X_.value["pt"], Y_.value["pt"]
    half = tri("A", "B", x_)

    def identity(Q):
        """Between: the triangles ABQ, CDQ together equal ABG and CGQ together. Beyond: the triangle CHQ equals ABQ,
        CDQ and ABD together."""
        q = Q.value["pt"]
        if not t.drawn(q, k_):
            t.step("g.join", [Q, K], f"join {q}{k_}")
        if where == "between":
            s1 = lem(t, pg, A, B, Y_, X_, Q, f"{q} lies between AB and GD: the triangles AB{q}, GD{q} together are half the parallelogram ABDG, the triangle ABG")
            s2 = t.step("fig.area_split_tri", [Q, C, D, K], f"G is on CD: the triangle {q}CD is the triangles {q}CG, {q}GD")
            w = t.step("ax.add", [s1, s2], f"add these equals: the triangles AB{q}, GD{q}, CD{q} together equal the triangles ABG, CG{q}, GD{q} together",
                       result=eq([tri(q, "A", "B"), tri(q, "G", "D"), tri(q, "C", "D")], [half, tri(q, "C", "G"), tri(q, "G", "D")]))
            return t.step("ax.cancel", [w], f"take away the triangle {q}GD: the triangles AB{q}, CD{q} together equal the triangles ABG, CG{q} together")
        s1 = lem(t, pg, A, B, Y_, X_, Q, f"{q} lies beyond AB from DH: the triangle DH{q} is the triangle AB{q} and half the parallelogram ABHD, the triangle ABD, together")
        s2 = t.step("fig.area_split_tri", [Q, C, K, D], f"D is on CH: the triangle {q}CH is the triangles {q}CD, {q}DH")
        return t.step("ax.subst", [s2, s1], f"put AB{q}, ABD for {q}DH: the triangle {q}CH is the triangles {q}CD, AB{q}, ABD together", out=tri(q, "D", "H"))

    base = {}
    for Q in (V, W):
        q = Q.value["pt"]
        i_ = identity(Q)
        if where == "between":
            base[q] = t.step("ax.trans", [t.g("h1" if q == "V" else "h2"), i_], f"the triangles AB{q}, CD{q} together equal XYZ: so XYZ equals the triangles ABG, CG{q} together")
        else:
            base[q] = t.step("ax.subst", [i_, t.g("h1" if q == "V" else "h2")], f"the triangles AB{q}, CD{q} together equal XYZ: the triangle C{k_}{q} equals XYZ and ABD together")
    w = t.step("ax.trans", [base["V"], base["W"]], "both equal " + ("XYZ: the triangles ABG, CGV together equal ABG, CGW together" if where == "between" else "XYZ and ABD together: the triangles CHV, CHW are equal"))
    if where == "between":
        w = t.step("ax.cancel", [w], "take away the triangle ABG: the triangles CGV, CGW are equal")
    par_ = t.step("I.39", [w, w, C, K, C, K, V, W], f"the equal triangles C{k_}V, C{k_}W are on the same base C{k_} and on the same side of it: VW is parallel to C{k_}")
    # every point of the straight line VW is such a vertex
    t.step("g.join", [V, W], "join VW")
    ray = t.produce(V, W, "produce VW beyond W")
    inside = "between the parallels" if where == "between" else "beyond AB"
    Pp = t.step("g.point", [ray, V, W], "take any point P on VW produced", result=pt("P", *spot), free=f"any point of the straight line VW ({inside}): the same argument")
    for x in "ABCD":
        t.step("g.join", [Pp, R[x]], f"join P{x}")
    pCD = t.step("fig.par_on_line", [par_, C, K, D], f"D is on C{k_}" + (" produced" if where == "beyond" else "") + ": VW is parallel to CD")
    pAB = t.step("I.30", i30(t, pCD, h0), "VW and AB are both parallel to CD, so they are parallel to one another")
    e1 = t.step("I.37", [pAB, A, B, V, Pp], "the triangles ABV, ABP are on the same base AB and between the same parallels AB, VW: they are equal")
    e2 = t.step("I.37", [pCD, C, D, V, Pp], "the triangles CDV, CDP are on the same base CD and between the same parallels CD, VW: they are equal")
    w = t.step("ax.subst", [t.g("h1"), e1], "the triangle ABV equals ABP", out=tri("A", "B", "V"))
    t.step("ax.subst", [w, e2], "the triangle CDV equals CDP: so the triangles ABP, CDP together equal XYZ, and the locus is the straight line VW", out=tri("C", "D", "V"))
    return g, t
