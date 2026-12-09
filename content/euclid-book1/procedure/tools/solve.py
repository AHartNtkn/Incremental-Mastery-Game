"""Worked solutions for the bank (P step 2), written as a careful teacher writes
a rider's proof: every construction line drawn, every fact stated with the
rule that gives it.

    python3 content/euclid-book1/procedure/tools/solve.py   # writes procedure/bank/

One bank problem per family in the support of D (DOMAIN.md), on a figure
drawn from the family's declared parameters (readings of one item part that
share a family share its problem). Each admitted method
is its own trace (§7.16 rule 11).

Palette and decisions (§7.16 rule 10, §7.12 items 3 and 7, §7.15 item 13,
note 54). Each family declares its palette in families.json
(`palette`: the full set of productions in productions.py, less a `mask`
where the item withholds a result). The learner's open choices under it are
of four kinds, and each is on the trace:
- Which inference to make. At every inference, recognition or taught
  construction, tools/menus.py (run at the end of this script) computes the
  menu: the palette's productions with a binding on what is accessible
  there that conclude a statement of the same kind. Where the menu holds a
  rival, the step carries `pick: {goal, menu}` (note 54 C1-C3).
- Which argument the figure calls for. Where a point or a line falls
  settles the steps that follow, the learner classifies the figure among
  candidates: a recognition, stored as a `decision` step with its options
  and the deciding feature (`rec.*` productions), and the trace's `case`.
- Which method. Where an item admits several methods, each has its own
  trace. A `plan` decision whose options are the methods is written and
  then dropped where every option is a method stored here, since no option
  is wrong there (note 140); a plan with an option outside them stays.
- Where to construct, and what for. Every join, production, circle and
  point taken is made for a later step; tools/purposes.py (run as each
  problem is written) finds the first proposition, taught construction or
  lemma its objects reach, stores it as the step's `aux` and says it in the
  step's reason; the unit is aux:<operation> (note 151 §4), what it is for
  going into the reason and the anchor, not the key.
- Which of equivalent witnesses (which letter to give a point, which of two
  marked meetings to name first): a free pick, with no decision.
"""
import copy
import itertools
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import trace  # noqa: E402
from trace import P, Ref, Trace, pt, fresh as trace_fresh  # noqa: E402
import purposes  # noqa: E402

E, eq, gt, seg, ang, tri = P.E, P.eq, P.gt, P.seg, P.ang, P.tri


def rot(points, turn_deg, cx=0.5, cy=0.5):
    """Turn a figure about its centroid by turn_deg and centre it on the canvas."""
    t = math.radians(turn_deg)
    xs = [p[1][0] for p in points]
    ys = [p[1][1] for p in points]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    out = {}
    for name, (x, y) in points:
        x, y = x - mx, y - my
        out[name] = pt(name, cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t))
    return out


SOLVERS = {}
SNAP = {}          # family id -> its snap of the parameters (note 61 F4)
FIGURE = {}        # family id -> its given figure from the parameters, for a snap's move (note 65 K2)
ANSWER = {}        # family id -> the construction its statement fixes, from the given figure (note 65 K1)
MARGIN_DEG = P.MARGIN_DEG   # the domain's angle margin (DOMAIN.md; note 61 F4)
FAMILIES = {f["id"]: f for f in json.loads((HERE.parent / "families.json").read_text())}


def solver(fid):
    """Register a family's solver. Every trace it makes is refused if it has
    a step a learner does not take: a line produced and never used beyond its
    end (trace review 5 S1; note 56: the guard runs where the trace is made)."""
    def d(f):
        def run(params):
            fam = FAMILIES.get(fid, {})
            for ok, what, _ in P.param_bounds(params, fam):
                if not ok:
                    raise OutsideBox(f"{what} (the family's stated bounds)")
            # the figure snaps to an exact relation it fails by less than the
            # margin, in place, so that the caller's check reads the same
            # parameters (note 61 F4)
            if fid in SNAP:
                before = FIGURE[fid](params)
                params.update(SNAP[fid](dict(params)))
                # the move, measured on the points (note 65 K2)
                after = FIGURE[fid](params)
                pts_ = lambda g_: {k: tuple(v["at"]) for k, v in g_.items() if P.is_point(v)}
                d, k = P.snap_move(pts_(before), pts_(after), P.figure_scale(before))
                if not P.within_margin(d):
                    raise OutsideBox(f"the snap moves {k} {d:.3f}° at the figure's scale, more than the margin (note 64 J4, note 65 K2)")
                # a snap is closed under the stated bounds (note 70 L2)
                for ok, what, _ in P.param_bounds(params, fam):
                    if not ok:
                        raise OutsideBox(f"the snap puts {what} (note 70 L2)")
            # the collapses the box leaves out with their margin, tested where
            # the given figure is made (Trace)
            hyp = FAMILIES.get(fid, {}).get("hyp")
            P.BOX.update(collapse=FAMILIES.get(fid, {}).get("collapse"),
                         lines=P._case(hyp.get("lines", []), params) if isinstance(hyp, dict) else None,
                         answer=ANSWER.get(fid), family=FAMILIES.get(fid), snaps=fid in SNAP)
            try:
                g, traces = f(params)
            finally:
                P.BOX.update(collapse=None, lines=None, answer=None, family=None, snaps=None)
            for m, t in traces:
                dead = t.dead_produces()
                if dead:
                    raise ValueError(f"{fid} {m}: steps {dead} produce a line no later step uses beyond its end")
                # a stored solution is the shortest (note 134 C4): a statement concluded and never used on the way
                # to the end is not part of it, so it is dropped where the solution is written
                prune_idle(t.steps)
            # a choice of method whose every option is a method stored here has no wrong option: the learner
            # resolves nothing, and the traces part at their first step that differs (note 140)
            methods = {m for m, _ in traces}
            for _, t in traces:
                t.steps[:] = [x for x in t.steps if not (x.get("rule") == "plan" and set(x.get("options") or []) <= methods)]
            return g, traces
        SOLVERS[fid] = run
        return run
    return d


def idle_steps(steps):
    """The inferences and recognitions (not readings) of a scope (and of each scope within it) that no step leading to the
    scope's last step reads: what they conclude is never used. Constructions and base gestures are left to
    `dead_produces` and the figure, since a point or line can be used by being on the figure."""
    out = []
    byid = {x["id"]: x for x in steps}

    def prunable(x):
        role = P.PRODUCTIONS.get(x["rule"], {}).get("role")
        return (x["rule"] not in P.BASE and role in ("infer", "recognize") and not x["rule"].startswith("rec.")
                and x.get("kind") not in ("suppose", "decision"))
    # what the last step reads is used, and so is what every step kept for another reason reads (a decision,
    # a construction, a gesture): only a conclusion nothing kept reads is idle
    need, todo = set(), ([steps[-1]["id"]] if steps else []) + [x["id"] for x in steps if not prunable(x)]
    while todo:
        y = todo.pop()
        if y in need or y not in byid:
            continue
        need.add(y)
        todo += [str(i).partition("#")[0][5:] for i in byid[y].get("inputs") or [] if str(i).startswith("step:")]
    for x in steps:
        if x["id"] not in need and prunable(x):
            out.append(x["id"])
        if x.get("expansion"):
            out += [f"{x['id']}/{i}" for i in idle_steps(x["expansion"])]
    return out


def prune_idle(steps):
    """Drop `idle_steps` from a scope and each scope within it, until none is left, renumbering the steps
    and the references to them."""
    for x in steps:
        if x.get("expansion"):
            prune_idle(x["expansion"])
    while True:
        idle = {i for i in idle_steps(steps) if "/" not in i}
        if not idle:
            return steps
        keep = [x for x in steps if x["id"] not in idle]
        new = {x["id"]: f"s{n + 1}" for n, x in enumerate(keep)}
        for x in keep:
            ins = []
            for r in x.get("inputs") or []:
                head, sep, comp = str(r).partition("#")
                if head.startswith("step:"):
                    head = "step:" + new[head[5:]]
                ins.append(head + sep + comp)
            x["inputs"] = ins
            x["id"] = new[x["id"]]
        steps[:] = keep


# ---------------------------------------------------------------- snapping (note 61 F4)

def _gap_deg(gap, scale):
    """A gap in the figure as the angle it subtends from as far away as the
    figure's shortest given length (note 61 F4)."""
    return P.gap_deg(gap, scale)


def _line_gap(p, x, y):
    """The distance of the point p from the straight line xy."""
    u, w = (p[0] - x[0], p[1] - x[1]), (y[0] - x[0], y[1] - x[1])
    return abs(u[0] * w[1] - u[1] * w[0]) / math.hypot(*w)


OutsideBox = P.OutsideBox


_CORNERS = {"A": (0, 0), "B": (1, 0), "C": (1, 1), "D": (0, 1)}
# the straight lines of a frame A + u*AB + v*AD: (name, a, b, c) with a*u + b*v = c
_SIDES = [("AB", 0, 1, 0), ("DC", 0, 1, 1), ("AD", 1, 0, 0), ("BC", 1, 0, 1)]
_DIAGONALS = [("AC", 1, -1, 0), ("BD", 1, 1, 1)]


def _on(u, v, x, y, e="E"):
    """The point (u, v) of the frame on the straight line xy, as a stated
    straight line in order: "XEY", "EXY" or "XYE" (note 61 F2)."""
    (x0, y0), (x1, y1) = _CORNERS[x], _CORNERS[y]
    d = (x1 - x0, y1 - y0)
    s_ = ((u - x0) * d[0] + (v - y0) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return x + e + y if 0 < s_ < 1 else (e + x + y if s_ < 0 else x + y + e)


def _frame_snap(params, frame, lines, scale_at, crossing_ok=True, e="E"):
    """Snap the point E = frame(u, v) onto the straight lines of the frame it
    is within the margin of, each measured by note 64 J1 (E's gap from the
    line, at the figure's scale `scale_at(u, v)`, J5). E moves in the figure
    to the foot of its perpendicular on the line (J4). Within the margin of
    two lines that cross, E moves to where they meet only if that move is
    itself within the margin (note 62 G4); otherwise, or where the meeting
    is degenerate (`crossing_ok` false), the box leaves the configuration
    out. The item's readings and the snap's move are tested where the
    family's solver runs (note 65 K1-K2). Writes the stated straight lines
    to "on"."""
    o = frame(0, 0)
    e1, e2 = [(frame(*c)[0] - o[0], frame(*c)[1] - o[1]) for c in ((1, 0), (0, 1))]
    det0 = e1[0] * e2[1] - e1[1] * e2[0]

    def back(q):
        x, y = q[0] - o[0], q[1] - o[1]
        return (x * e2[1] - y * e2[0]) / det0, (e1[0] * y - e1[1] * x) / det0

    def foot(q, name):
        x, y = frame(*_CORNERS[name[0]]), frame(*_CORNERS[name[1]])
        return P._foot(q, x, y)

    u, v = params["u"], params["v"]
    p = frame(u, v)
    scale = scale_at(u, v)
    hit = sorted((P.off_line_deg(p, frame(*_CORNERS[n[0]]), frame(*_CORNERS[n[1]]), scale), (n, a, b, c))
                 for n, a, b, c in lines)
    hit = [h for d, h in hit if P.within_margin(d)]
    # the snap is closed (note 70 L2): after the move every line is measured
    # again, and one then within the margin snaps jointly with the first, or
    # the box leaves the configuration out (note 62 G4)
    S = list(hit)
    q = p
    for _ in range(len(lines) + 1):
        if not S:
            break
        n1, a1, b1, c1 = S[0]
        cross = [h for h in S[1:] if abs(a1 * h[2] - h[1] * b1) > 1e-12]
        if not cross:
            q = foot(p, n1)
        else:
            n2, a2, b2, c2 = cross[0]
            det = a1 * b2 - a2 * b1
            q = frame((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)
            ok = crossing_ok(n1, n2) if callable(crossing_ok) else crossing_ok
            if not ok or not P.within_margin(P.apart_deg(p, q, scale)):
                raise OutsideBox(f"{e} is within the margin of two straight lines, and {'their meeting is degenerate' if not ok else 'not of where they meet'} (note 62 G4)")
        qu, qv = back(q)
        if any(abs(a * qu + b * qv - c) > 1e-9 for n, a, b, c in S):
            raise OutsideBox(f"{e} is within the margin of three straight lines that do not meet at one point (note 62 G4)")
        new = [(n, a, b, c) for n, a, b, c in lines if (n, a, b, c) not in S and abs(a * qu + b * qv - c) > 1e-9
               and P.within_margin(P.off_line_deg(q, frame(*_CORNERS[n[0]]), frame(*_CORNERS[n[1]]), scale))]
        if not new:
            break
        S += new
    if S:
        u, v = (round(x, 12) for x in back(q))
        params["u"], params["v"] = u, v
    on = [n for n, a, b, c in lines if abs(a * u + b * v - c) < 1e-9]
    on = [_on(u, v, *n, e=e) for n in on]
    if on and (u, v) not in _CORNERS.values():
        params["on"] = on
    else:
        params.pop("on", None)
    return params


def _snap_rect(p):
    w, h = p["width"], p["height"]
    frame = lambda u, v: (u * w, v * h)

    def scale_at(u, v):
        q = frame(u, v)
        return P.scale_of([w, h] + [math.dist(q, frame(*c)) for c in _CORNERS.values()])
    # P on the straight line of a side or of a diagonal is on it (the item
    # joins P to the corners, so PA and PC, or PB and PD, may be one straight
    # line, note 62 G1). A corner is degenerate: P at a corner is left out
    # with its margin; the diagonals meet at the centre, a case of the item
    return _frame_snap(p, frame, _SIDES + _DIAGONALS, scale_at,
                       crossing_ok=lambda n1, n2: {n1, n2} == {"AC", "BD"}, e="P")


def _bp_frame(p):
    ab, ad, th = p["AB"], p["AD"], math.radians(p["angle_A_deg"])
    B0, D0 = (ab, 0), (ad * math.cos(th), ad * math.sin(th))
    return lambda u, v: (u * B0[0] + v * D0[0], u * B0[1] + v * D0[1])


def _snap_bp(p):
    frame = _bp_frame(p)
    return _frame_snap(p, frame, _SIDES + _DIAGONALS, lambda u, v: P.scale_of([p["AB"], p["AD"]]))


def _bp_answer(g):
    """The construction the statement fixes (note 65 K1): the straight line
    through E and the centre, drawn across the parallelogram and to E, with
    the points where it meets the sides. None where E is the centre (every
    line through it is an answer, so none is the item's)."""
    pg = next(v[1] for v in g.values() if P.is_fact(v) and v[0] == "pg")
    m = {k: tuple(v["at"]) for k, v in g.items() if P.is_point(v)}
    if "E" in pg:
        i = pg.index("E")
        return {"pts": {}, "segs": [("E", pg[(i + 2) % 4])], "lines": []}
    O = tuple((m[pg[0]][j] + m[pg[2]][j]) / 2 for j in (0, 1))
    e = m["E"]
    if P.same_place(e, O):
        return None
    # E stated on a diagonal: the answer is that diagonal, drawn to E
    for x, z in ((pg[0], pg[2]), (pg[1], pg[3])):
        if any(P.is_fact(v) and v[0] == "line" and {"E", x, z} <= set(v[1]) for v in g.values()):
            ends = sorted([x, z, "E"], key=lambda n: P.dot(P.sub(m[n], m[x]), P.sub(m[z], m[x])))
            return {"pts": {}, "segs": [(ends[0], ends[-1])], "lines": []}
    u = (O[0] - e[0], O[1] - e[1])
    hits = []
    for i in range(4):
        x, y = pg[i], pg[(i + 1) % 4]
        w = (m[y][0] - m[x][0], m[y][1] - m[x][1])
        den = u[0] * w[1] - u[1] * w[0]
        if abs(den) < 1e-15:
            continue
        r = ((m[x][0] - e[0]) * w[1] - (m[x][1] - e[1]) * w[0]) / den
        s_ = ((m[x][0] - e[0]) * u[1] - (m[x][1] - e[1]) * u[0]) / den
        if -1e-9 <= s_ <= 1 + 1e-9:
            at = (e[0] + r * u[0], e[1] + r * u[1])
            hits.append((r, at, x + y))
    # where it meets the sides, a place already named keeps its name
    pts, names_, lines = {}, [], []
    for r, at, side in sorted(hits):
        # (the givens are placed to 1e-9, so a meeting at one is found to
        # within that rounding)
        n = next((k for k, q in m.items() if math.dist(q, at) < 1e-7), None) \
            or next((k for k, q in pts.items() if math.dist(q, at) < 1e-7), None)
        if n is None:
            n = "XY"[len(pts)] if len(pts) < 2 else None
            pts[n] = at
        if n not in names_:
            names_.append(n)
        if n not in side:
            lines.append(side + n)
    ends = sorted(set(names_) | {"E"}, key=lambda n: ((pts.get(n) or m[n])[0] - e[0]) * u[0] + ((pts.get(n) or m[n])[1] - e[1]) * u[1])
    lines.append("".join(ends))
    return {"pts": pts, "segs": [(ends[0], ends[-1])], "lines": lines}


def _iso_points(params):
    """The given points of isosceles_perpendiculars_sum, before any is named
    once: E, F the feet of the perpendiculars from D on AC, BC."""
    b, th, r = params["base"], math.radians(params["base_angle_deg"]), params["AD_over_AB"]
    A0, B0, C0, D0 = (0, 0), (b, 0), (b / 2, b / 2 * math.tan(th)), (r * b, 0)
    return {"A": A0, "B": B0, "C": C0, "D": D0, "E": _foot(D0, A0, C0), "F": _foot(D0, B0, C0)}


def _iso_figure(params):
    """The given figure of isosceles_perpendiculars_sum before any point is
    named once: the sides, each produced beyond C as far as its foot, and
    the perpendiculars (note 64 J5, note 65 K2)."""
    m = _iso_points(params)
    beyond = lambda X, Y: math.dist(m[X], m[Y]) > math.dist(m[X], m["C"]) + 1e-9
    g = {k: {"pt": k, "at": list(x)} for k, x in m.items()}
    for x in ("AB", "AE" if beyond("A", "E") else "CA", "BF" if beyond("B", "F") else "BC", "DE", "DF"):
        g["s" + x] = {"seg": x}
    return g


def _snap_iso(p):
    # the angle C, 180° less twice the base angle, within the margin of right
    if P.within_margin(abs((180 - 2 * p["base_angle_deg"]) - 90)):
        p["base_angle_deg"] = 45
    # a foot of a perpendicular from D within the margin of C is at C (trace
    # review 8 S1): DC is then at right angles to AC (or BC), so that
    # AD/AB = (1 + tan²θ)/2 (or (1 - tan²θ)/2), measured at the figure's
    # scale (note 64 J5). The move of both snaps is measured where the solver
    # runs (note 65 K2)
    m = _iso_points(p)
    scale = P.figure_scale(_iso_figure(p))
    t2 = math.tan(math.radians(p["base_angle_deg"])) ** 2
    for foot, r in (("E", (1 + t2) / 2), ("F", (1 - t2) / 2)):
        if P.within_margin(P.apart_deg(m[foot], m["C"], scale)):
            p["AD_over_AB"] = r
    return p


def _frame_figure(frame, extra, joins):
    """A figure in a frame's corners A, B, C, D and the point `extra` = (name,
    (u, v)), with the sides and the segments `joins` drawn."""
    g = {c: {"pt": c, "at": list(frame(*_CORNERS[c]))} for c in "ABCD"}
    g[extra[0]] = {"pt": extra[0], "at": list(frame(*extra[1]))}
    for x in ("AB", "BC", "CD", "DA") + tuple(joins):
        g["s" + x] = {"seg": x}
    return g


def _rect_figure(p):
    w, h = p["width"], p["height"]
    return _frame_figure(lambda u, v: (u * w, v * h), ("P", (p["u"], p["v"])), ("PA", "PB", "PC", "PD"))


def _bp_figure(p):
    return _frame_figure(_bp_frame(p), ("E", (p["u"], p["v"])), ())


SNAP.update({"rectangle_point_squares": _snap_rect, "rectangle_point_squares_oblong": _snap_rect,
             "bisect_parallelogram_from_point": _snap_bp, "isosceles_perpendiculars_sum": _snap_iso})
FIGURE.update({"rectangle_point_squares": _rect_figure, "rectangle_point_squares_oblong": _rect_figure,
               "bisect_parallelogram_from_point": _bp_figure, "isosceles_perpendiculars_sum": _iso_figure})
ANSWER["bisect_parallelogram_from_point"] = _bp_answer


def _square_answer(g):
    """The square on the given diagonal AC, unique (note 70 L1): B and D."""
    a, c = (tuple(g[k]["at"]) for k in "AC")
    o, h = ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2), ((c[0] - a[0]) / 2, (c[1] - a[1]) / 2)
    pts = {"B": (o[0] + h[1], o[1] - h[0]), "D": (o[0] - h[1], o[1] + h[0])}
    return {"pts": pts, "segs": [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")], "lines": []}


def _cut_off_answer(g):
    """AD cut off from AC equal to AB, unique (note 70 L1): D, with BD."""
    a, b, c = (tuple(g[k]["at"]) for k in "ABC")
    k = math.dist(a, b) / math.dist(a, c)
    return {"pts": {"D": (a[0] + k * (c[0] - a[0]), a[1] + k * (c[1] - a[1]))}, "segs": [("B", "D")], "lines": ["ADC"]}


ANSWER.update(square_on_diagonal=_square_answer, right_triangle_cut_off=_cut_off_answer)


# ---------------------------------------------------------------- kite_right_angles

@solver("kite_right_angles")
def kite(params):
    ab, ac, turn = params["AB"], params["AC"], params["turn_deg"]
    bx = ab * ab / ac
    by = ab * math.sqrt(1 - (ab / ac) ** 2)
    g = rot([("A", (0, 0)), ("B", (bx, by)), ("C", (ac, 0)), ("D", (bx, -by))], turn)
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=eq([seg("A", "B")], [seg("A", "D")]),
             h2=eq([ang("A", "B", "C")], ["R"]),
             h3=eq([ang("A", "D", "C")], ["R"]),
             goal=eq([seg("C", "B")], [seg("C", "D")]))
    out = []

    # Method 1: join BD; the base angles of ABD are equal; take them from the right angles.
    t = Trace(g)
    A, B, C, D = (t.g(x) for x in "ABCD")
    t.plan(["isosceles", "squares"], "isosceles", "isosceles: AB equals AD, so joining BD makes a triangle with two equal sides; squares: the right angles at B and D both stand opposite AC, so joining AC makes two right-angled triangles on it",
           "use the equal sides AB, AD: the triangle ABD has equal base angles")
    t.step("g.join", [B, D], "join BD, so that ABD is a triangle with two equal sides")
    s2 = t.step("I.5", [t.g("h1")], "AB equals AD, so the angles at the base BD of the triangle ABD are equal")
    s3 = t.step("fig.ang_sum", [A, B, C, D], "BD lies inside the angle ABC, so that angle is made up of the angles ABD and DBC")
    s4 = t.step("fig.ang_sum", [A, D, C, B], "DB lies inside the angle ADC, so that angle is made up of the angles ADB and BDC")
    s5 = t.step("ax.trans", [t.g("h2"), t.g("h3")], "both are right angles, so the angles ABC and ADC are equal")
    s6 = t.step("ax.subst", [s5, s3], "write the angle ABC as its two parts")
    s7 = t.step("ax.subst", [s6, s4], "write the angle ADC as its two parts")
    s8 = t.step("ax.subtract", [s7, s2], "take the equal angles ABD and ADB from the equal wholes: the remainders DBC and BDC are equal")
    t.step("I.6", [s8], "the angles DBC and BDC of the triangle BCD are equal, so the sides opposite them, CD and CB, are equal")
    out.append(("isosceles", t))

    # Method 2: join AC; the squares on the sides (I.47) in both right-angled triangles.
    t = Trace(g)
    A, B, C, D = (t.g(x) for x in "ABCD")
    t.plan(["isosceles", "squares"], "squares", "isosceles: AB equals AD, so joining BD makes a triangle with two equal sides; squares: the right angles at B and D both stand opposite AC, so joining AC makes two right-angled triangles on it",
           "use the right angles: the triangles ABC and ADC are right-angled with the common side AC")
    t.step("g.join", [A, C], "join AC, the side opposite both right angles")
    s2 = t.step("I.47", [t.g("h2")], "ABC is right-angled at B, so the square on AC equals the squares on AB and BC")
    s3 = t.step("I.47", [t.g("h3")], "ADC is right-angled at D, so the square on AC equals the squares on AD and DC")
    s4 = t.step("ax.trans", [s2, s3], "both equal the square on AC, so the squares on AB, BC together equal the squares on AD, DC")
    s5 = t.step("lem.sq_of_equal", [t.g("h1")], "AB equals AD, so the squares on them are equal")
    s6 = t.step("ax.subtract", [s4, s5], "take the equal squares on AB and AD away: the squares on BC and DC are equal")
    t.step("lem.equal_squares", [s6], "equal squares stand on equal straight lines, so CB equals CD")
    out.append(("squares", t))
    return g, out



def line_through(t, Xr, Yr, at, towards=""):
    """A drawn straight line of the line XY on which the place `at` lies,
    drawing only what is needed (trace review 5 S1): a straight line already
    drawn there is reused; else XY is joined when `at` is between X and Y;
    else the drawn segment of the line nearest to `at` is produced beyond its
    end towards `at` (XY joined first if none is drawn)."""
    Xn, Yn = Xr.value["pt"], Yr.value["pt"]
    obj = t.on_drawn(Xn, Yn, at)
    if obj is not None:
        return obj
    m = t.coords
    if P.between(m[Xn], at, m[Yn]) or P.same_place(at, m[Xn]) or P.same_place(at, m[Yn]):
        return t.step("g.join", [Xr, Yr], f"join {Xn}{Yn}")
    best = None
    for kind, a, b, _ in t.objs:
        if kind != "seg" or not (P.collinear(m[Xn], m[Yn], m[a]) and P.collinear(m[Xn], m[Yn], m[b])):
            continue
        for u, w in ((a, b), (b, a)):
            if P.on_ray(at, m[u], m[w]) and not P.between(m[u], at, m[w]):
                if best is None or P.dist(m[w], at) < P.dist(m[best[1]], at):
                    best = (u, w)
    if best is None:
        best = (Xn, Yn) if P.on_ray(at, m[Xn], m[Yn]) else (Yn, Xn)
    u, w = best
    return t.produce(t.points[u], t.points[w], f"produce {u}{w} beyond {w}{towards}")


def draw_line(t, Cr, Dr, at):
    """Draw the straight line CD as far as the place `at` (line_through)."""
    return line_through(t, Cr, Dr, at)


def seen_order(t, p, q, r):
    """Record that q lies between p and r on one straight line, as an earlier
    recognition showed: from q, p and r are on opposite rays; from p (or r),
    the other two on the same ray."""
    k = t.__dict__.setdefault("rays", {})
    k[(q, p, r)] = k[(q, r, p)] = "opposite"
    k[(p, q, r)] = k[(p, r, q)] = k[(r, q, p)] = k[(r, p, q)] = "same"


def seen_ray(t, v, a, x, side):
    """Record that x lies on the ray from v through a ("same") or opposite."""
    k = t.__dict__.setdefault("rays", {})
    k[(v, a, x)] = k[(v, x, a)] = side


def ray_side(t, R, V, A, X):
    """Whether X, on the straight line VA, lies on the ray VA or the ray
    opposite: a recognition, unless an earlier one already showed it."""
    known = t.__dict__.get("rays", {}).get((V, A, X))
    if known is not None:
        return known
    r = t.step("rec.ray", [R[V], R[A], R[X]], f"{X} lies on the straight line {V}{A}: on the ray {V}{A}, or beyond {V}",
               decision=(["same", "opposite"], f"whether {X} lies on the ray from {V} through {A} or on the ray opposite"))
    seen_ray(t, V, A, X, r.value)
    return r.value


def stated(g, params):
    """The straight lines the problem states (the snap's "on", note 61 F2), as
    givens d1, d2, ...; returns their names."""
    keys = []
    for i, x in enumerate(params.get("on", [])):
        g[f"d{i + 1}"] = P.norm(["line", x])
        keys.append(f"d{i + 1}")
    return keys


def line_meet(t, Pr, K, Cr, Dr, name, side_key=None, rays=None, data=()):
    """The straight line through P and K meets CD: _line_meet_marked, with the name the caller chose for the meeting
    point kept while it runs, so that no point its own steps take (post5_meets, trace.fresh) takes that name."""
    kept = t.__dict__.setdefault("reserved", [])
    kept.append(name)
    try:
        return _line_meet_marked(t, Pr, K, Cr, Dr, name, side_key, rays, data)
    finally:
        kept.remove(name)


def _line_meet_marked(t, Pr, K, Cr, Dr, name, side_key=None, rays=None, data=()):
    """The straight line through P and K (drawn by a construction) meets the
    straight line CD: see where (a recognition), draw each line only as far
    as that needs, and mark the meeting point (a base step). Returns the point.
    `data`: the stated straight lines; the recognition reads those that put
    an end of one line on the other (note 61 F2)."""
    m = t.coords
    Pn, Kn, Cn, Dn = (x.value["pt"] for x in (Pr, K, Cr, Dr))
    reads = [d for d in data if any({x, *o} <= set(d.value[1]) for x, o in
                                    ((Pn, (Cn, Dn)), (Kn, (Cn, Dn)), (Cn, (Pn, Kn)), (Dn, (Pn, Kn))))]
    at0, s0 = _line_meet(m[Pn], m[Kn], m[Cn], m[Dn])
    k0 = _line_meet(m[Cn], m[Dn], m[Pn], m[Kn])[1]
    if at0 is not None and not (-1e-9 < s0 < 1 + 1e-9) and not (-1e-9 < k0 < 1 + 1e-9):
        # beyond both straight lines the figure does not show the meeting (note 157 R1), unless two other
        # drawn points of one line hold it between them: then it is read on those
        where = f"{P._place_on(at0, m[Pn], m[Kn], Pn, Kn)}, {P._place_on(at0, m[Cn], m[Dn], Cn, Dn)}"
        held = None
        for (X, Y), other in (((Cn, Dn), (Pn, Kn)), ((Pn, Kn), (Cn, Dn))):
            on_ = [Z for Z in sorted(t.points) if Z in (X, Y) or (P.collinear(m[X], m[Y], m[Z]) and _known_line(t, (X, Y, Z)))]
            for U, V in itertools.combinations(on_, 2):
                if P.between(m[U], at0, m[V]):
                    held = (other, (U, V))
                    break
            if held:
                break
        if held is None:
            # nor do any: Postulate 5 concludes it (note 157 R2)
            post5_meets(t, Pr, K, Cr, Dr, at0)
        else:
            (A1, A2), (B1, B2) = held
            R_ = t.points
            got = t.step("rec.meets", [R_[A1], R_[A2], R_[B1], R_[B2]], "",
                         decision=(P.meets_options(A1, A2, B1, B2),
                                   f"where the straight line {A1}{A2} meets the straight line {B1}{B2}: between {A1} and {A2}, beyond {A2}, beyond {A1} or at either, and between {B1} and {B2}, beyond either end or at either")).value
            t.steps[-1]["reason"] = f"the straight line {A1}{A2} meets {B1}{B2} {got}"
    else:
        where = t.step("rec.meets", [Pr, K, Cr, Dr] + reads, "",
                       decision=(P.meets_options(Pn, Kn, Cn, Dn),
                                 f"where the straight line {Pn}{Kn} meets the straight line {Cn}{Dn}: between {Pn} and {Kn}, beyond {Kn}, beyond {Pn} or at either, and between {Cn} and {Dn}, beyond either end or at either")).value
        t.steps[-1]["reason"] = f"the straight line {Pn}{Kn} meets {Cn}{Dn} {where.split(', ')[0]}, {where.split(', ')[1]}"
    forward = not where.startswith(f"beyond {Pn}")
    old = next((x[3:] for x in where.split(", ") if x.startswith("at ")), None)
    at = m[old] if old is not None else _line_meet(m[Pn], m[Kn], m[Cn], m[Dn])[0]
    o1 = line_through(t, Pr, K, at, f", towards {Cn}{Dn}")
    o2 = line_through(t, Cr, Dr, at)
    if old is not None:
        # the meeting point is a point already drawn: it keeps its one name
        # (note 59 D3, note 60)
        return t.points[old]
    seen_ray(t, Pn, Kn, name, "same" if forward else "opposite")
    # two meets on one line through P on opposite rays from P have P between
    # them (trace review 4 S6); on the same ray their order is still unread
    met = t.__dict__.setdefault("met", {}).setdefault((Pn, Kn), [])
    for other, fw in met:
        if fw != forward:
            seen_order(t, other, Pn, name)
    met.append((name, forward))
    how = where.split(", ")[1]
    if how.startswith("between"):
        seen_order(t, Cn, name, Dn)
    else:
        far, near = (Dn, Cn) if how == f"beyond {Dn}" else (Cn, Dn)
        seen_order(t, near, far, name)
    # a drawn line reused for either straight line may end at a point other
    # than the four that name the lines (DC's part DF, ED's part DH): the mark
    # reads where that drawn line's ends are, so they are its inputs too
    ends = [k for o in (o1, o2) for k in (o.value.get("seg") or o.value.get("ray") or [])]
    extra = [t.points[k] for k in dict.fromkeys(ends) if k not in (Pn, Kn, Cn, Dn)]
    return t.step("g.mark", [o1, o2, Pr, K, Cr, Dr] + extra, f"mark {name} where it meets {Cn}{Dn}", result=pt(name, *at))


def _par_refs(t):
    """Every parallel the trace holds, with the reference that states it."""
    out = []
    for k, v in t.givens.items():
        for f in P.facts_of(v) if (P.is_fact(v) or isinstance(v, (list, dict))) else []:
            if P.is_fact(f) and f[0] == "par":
                out.append(t.g(k) if P.is_fact(v) else pick(t.g(k), f))
    # a step inside a proof that has ended belongs to that proof's figure, not to this one, unless the proof
    # handed its conclusion back to this figure
    here = t.open[-1] if t.open else None
    given_back = {r.split("#")[0] for c in t.calls if c["parent"] == here and c["id"] not in t.open
                  for r in c.get("gives", [])}
    for st in t.steps:
        inn = st.get("in") or []
        if inn != list(t.open[:len(inn)]) and f"step:{st['id']}" not in given_back:
            continue
        r = st["result"]
        for f in P.facts_of(r) if (P.is_fact(r) or isinstance(r, (list, dict))) else []:
            if P.is_fact(f) and f[0] == "par":
                ref = Ref(f"step:{st['id']}", r)
                out.append(ref if P.is_fact(r) else pick(ref, f))
    # only parallels between points of the figure being worked in (a cited proof's figure is its own)
    return [x for x in out if all(c in t.coords for c in "".join(P.one_fact(x.value)[1:]))]


def _known_line(t, names_):
    """Whether the trace holds the named points on one straight line."""
    return len(set(names_)) < 3 or any(set(names_) <= set(L) for L in t.lines)


def post5_meets(t, Pr, K, Cr, Dr, at):
    """The straight lines PK and CD meet beyond both (at the place `at`), which only Postulate 5 shows. One of
    them, L1, is held parallel to a straight line L0 that the other, L2, meets at a drawn point F. A straight
    line from a point E of L1 to F falls on the parallels: the interior angles on the side of the meeting are
    two right angles (I.29); the angle at F between EF and L2 is part of the one between EF and L0 (axiom 5),
    so the interior angles EF makes with L1 and L2 on that side are less than two right angles, and L1 and L2
    meet there (Postulate 5). Euclid's own use of it (I.44). Where no drawn point of a line lies on the side
    of the meeting, the line is drawn on that side and a point taken on it."""
    m = t.coords
    Pn, Kn, Cn, Dn = (x.value["pt"] for x in (Pr, K, Cr, Dr))

    def on(line, X):
        a, b = line
        return X in line or (P.collinear(m[a], m[b], m[X]) and _known_line(t, (a, b, X)))

    def take(X, Y, frm, towards):
        """A point of the straight line XY, taken from `frm` a little way towards the place `towards`."""
        d = P.dist(m[frm], towards)
        k = min(t.scale, d / 2)
        place = (m[frm][0] + k * (towards[0] - m[frm][0]) / d, m[frm][1] + k * (towards[1] - m[frm][1]) / d)
        name = trace_fresh(t, 1, avoid=set(m), prefer="ZYXWVUTSQ")[0]
        obj = line_through(t, t.points[X], t.points[Y], place)
        ends = obj.value.get("seg") or obj.value.get("ray")
        t.step("g.point", [obj] + [t.points[c] for c in ends], f"take a point {name} on {X}{Y}", result=pt(name, *place))
        return name

    def attempt(create):
        for par in _par_refs(t):
            for L1, L2 in (((Pn, Kn), (Cn, Dn)), ((Cn, Dn), (Pn, Kn))):
                for i in (0, 1):
                    S1, S0 = par.value[1 + i], par.value[2 - i]
                    if not all(P.collinear(m[L1[0]], m[L1[1]], m[c]) for c in S1):
                        continue
                    pts = sorted(t.points)
                    on0 = [X for X in pts if on(tuple(S0), X)]
                    on2 = [X for X in pts if on(L2, X)]
                    for F in [X for X in on0 if X in on2]:
                        for E in [X for X in pts if on(L1, X)]:
                            saved = _snapshot(t) if create else None
                            try:
                                if _post5_try(t, par, S1, S0, L1, L2, E, F, at, on, take if create else None):
                                    return True
                            except (AssertionError, ValueError, IndexError):
                                pass
                            if saved is not None:
                                _restore(t, saved)
        return False

    if attempt(False) or attempt(True):
        return
    raise ValueError(f"{Pn}{Kn} and {Cn}{Dn} meet beyond both, and no parallel the trace holds shows it by Postulate 5")


def _post5_try(t, par, S1, S0, L1, L2, E, F, at, on, take):
    """`post5_meets` with the transversal EF: its points on the side of the meeting are drawn points, or,
    with `take`, points taken where none is drawn. True when its steps went through."""
    m = t.coords
    if P.collinear(m[E], m[F], at):
        return False

    def side(X):
        return not P.collinear(m[E], m[F], m[X]) and P.same_side(m[X], at, m[E], m[F])
    pts = sorted(t.points)
    Bs = [X for X in pts if on(L1, X) and X != E and side(X)]
    Ds = [X for X in pts if on(tuple(S0), X) and X != F and side(X)]
    Gs = [X for X in pts if on(L2, X) and X != F and side(X) and P.on_ray(m[X], m[F], at)]
    if take is None:
        if not (Bs and Ds and Gs):
            return False
        return any(_post5_steps(t, par, S1, S0, [X for X in pts if on(L1, X)], [X for X in pts if on(tuple(S0), X)],
                                E, F, B, D, G) for B, D, G in itertools.product(Bs, Ds, Gs))
    if Bs and Ds and Gs:
        return False                      # the drawn points were tried without taking any
    B = Bs[0] if Bs else take(L1[0], L1[1], E, at)
    G = Gs[0] if Gs else take(L2[0], L2[1], F, at)
    if not Ds:
        # along L0 from F, the direction on the side of the meeting
        a0, b0 = m[S0[0]], m[S0[1]]
        d = P.sub(b0, a0)
        step = (m[F][0] + d[0], m[F][1] + d[1])
        if not P.same_side(step, at, m[E], m[F]):
            step = (m[F][0] - d[0], m[F][1] - d[1])
        D = take(S0[0], S0[1], F, step)
    else:
        D = Ds[0]
    pts = sorted(t.points)
    return _post5_steps(t, par, S1, S0, [X for X in pts if on(L1, X)], [X for X in pts if on(tuple(S0), X)], E, F, B, D, G)


def _snapshot(t):
    return copy.deepcopy({k: v for k, v in t.__dict__.items() if k != "givens"}), copy.deepcopy(t.givens)


def _restore(t, saved):
    """Put the trace back as `_snapshot` saw it, in place, since callers hold its dicts and lists."""
    state, givens = saved
    for k, v in state.items():
        cur = t.__dict__.get(k)
        if isinstance(cur, dict) and isinstance(v, dict):
            cur.clear()
            cur.update(v)
        elif isinstance(cur, list) and isinstance(v, list):
            cur[:] = v
        else:
            t.__dict__[k] = v
    for k in [k for k in t.__dict__ if k not in state and k != "givens"]:
        del t.__dict__[k]
    t.givens.clear()
    t.givens.update(givens)


def _post5_steps(t, par, S1, S0, on1, on0, E, F, B, D, G):
    """The steps of `post5_meets` on one choice of its points, or nothing (and the trace as it was) where one
    of them reads the figure within the margin."""
    saved = _snapshot(t)
    R_ = t.points
    A = next((X for X in on1 if X not in (B,)), E)
    C = next((X for X in on0 if X not in (D,)), F)
    try:
        # the straight lines the angles stand on are drawn (§7.16 rule 1), as in I.44
        for x, y in ((E, F), (E, B), (F, D), (F, G)):
            if not t.drawn(x, y):
                t.step("g.join", [R_[x], R_[y]], f"join {x}{y}")
        e1 = t.step("I.29.int", [par, R_[A], R_[B], R_[C], R_[D], R_[E], R_[F]],
                    f"{E}{F} falls on the parallels {S1}, {S0}: the interior angles {B}{E}{F}, {E}{F}{D} on one side together equal two right angles")
        w = t.step("ax.whole_part_ang", [R_[E], R_[F], R_[D], R_[G]],
                   f"{G} is inside the angle {E}{F}{D}: the angle {E}{F}{D} is greater than the angle {E}{F}{G}")
        s_ = t.step("ax.add_unequal", [w, e1], f"add the angle {B}{E}{F} to each")
        c_ = t.step("ax.cancel", [s_], f"take the angle {E}{F}{D} from both: the angles {B}{E}{F}, {E}{F}{G} together are less than two right angles")
        where = P.PRODUCTIONS["post.5"]["run"]([c_.value, R_[B].value, R_[G].value, R_[E].value, R_[F].value])
        t.step("post.5", [c_, R_[B], R_[G], R_[E], R_[F]],
               f"{E}{F} falls on {E}{B} and {F}{G} making the interior angles on the side of {B} and {G} less than two right angles: produced, they meet on that side, {where}",
               decision=(P.meets_options(E, B, F, G),
                         f"where the straight lines {E}{B} and {F}{G}, which Postulate 5 says meet on the side of {B} and {G}, meet: between {E} and {B}, at {B} or beyond it, and between {F} and {G}, at {G} or beyond it"))
        return True
    except (AssertionError, ValueError):
        _restore(t, saved)
        return False


def parallel_meet(t, Pr, Ar, Br, Cr, Dr, name, side_key, line=None, line_reason=None, free=None, then=()):
    """Through P draw the parallel to AB (I.31, its own step, once per line).
    See where it meets the straight line CD (a recognition: towards K or away,
    between C and D or beyond an end), draw each line as far as that needs,
    mark the meeting point (a base step), and read that PE lies on the
    parallel. `then` names the lines a later call meets with this parallel,
    which its naming point also keeps away from (note 61 F3). Returns (the
    point, the fact PE parallel to AB, the line)."""
    m = t.coords
    Pn, An, Bn, Cn, Dn = (x.value["pt"] for x in (Pr, Ar, Br, Cr, Dr))
    if line is None:
        aux = trace_fresh(t, 1, avoid=set(m) | {Pn, An, Bn, Cn, Dn, name}, prefer="KLMNSTUVWXYZ")[0]
        # the point that names the parallel is taken away from where it will
        # meet CD (note 61 F3)
        k0 = P.WANT["c.I31.line"]([Pr.value, Ar.value, Br.value], aux)[0]
        hit = _line_meet(m[Pn], k0, m[Cn], m[Dn])[0]
        K = free_point(t, "c.I31.line", [Pr, Ar, Br], aux, line_reason or f"through {Pn} draw a straight line parallel to {An}{Bn}",
                       avoid=[hit], free=free, avoid_lines=[(m[Cn], m[Dn])] + [(m[c.value["pt"]], m[d.value["pt"]]) for c, d in then])
        line = {"K": K, "aux": aux, "fact": pick(K, P.par(Pn + aux, An + Bn)), "rays": {}}
    K, aux = line["K"], line["aux"]
    E = line_meet(t, Pr, K, Cr, Dr, name, side_key, rays=line["rays"])
    En = E.value["pt"]
    f = t.step("fig.par_on_line", [line["fact"], Pr, K, E], f"{En} is on the parallel through {Pn}, so {Pn}{En} is parallel to {An}{Bn}")
    return E, f, line


def _apart(t, k, x):
    """Whether the places k and x are at least the margin apart, by note 61
    F4's measure: their gap against the figure's shortest given length (the
    measure the snap and the reading check use; trace review 8 S3)."""
    return not P.within_margin(P.gap_deg(P.dist(k, x), t.scale))


def free_point(t, rule, inputs, name, reason, avoid=(), free=None, avoid_lines=(), past=()):
    """A construction whose point only names its line (P.FREE_ON): the point is
    taken where the learner chooses on that line (note 61 F3), at the default
    place when that is apart from every drawn point and every point in `avoid`
    (the points the method will mark), else at the first of a few places along
    the line that is. A point in `past` (one the method marks on the segment
    from the fixed point to this one) must fall between them, so the place is
    taken farther from the fixed point than each."""
    vals = [x.value for x in inputs]
    at0 = P.WANT[rule](vals, name)[0]
    o, ray = P.FREE_ON[rule]
    O = t.coords[vals[o]["pt"]]
    d = P.sub(at0, O)
    # a free extent is taken at least as far as the figure's scale from its
    # fixed point, so that what is read on it is read on an arm the scale
    # long (note 63 H4, note 65 K3; trace review 11 S5)
    f = max(1.0, t.scale / math.hypot(*d)) if math.hypot(*d) > 0 else 1.0
    d = (d[0] * f, d[1] * f)
    ks = [1, 1.5, 1.25, 2, 3, 4] + ([] if ray else [-1, -1.5, -1.25, -2, -3, -4])
    others = [c for c in list(t.coords.values()) + [a for a in avoid if a is not None]]
    # and away from the straight lines the method will read it against (note
    # 63 H4): its gap from each, by the one measure
    off = lambda at: all(not P.within_margin(_gap_deg(_line_gap(at, x, y), t.scale)) for x, y in avoid_lines)
    for k in ks:
        at = (O[0] + k * d[0], O[1] + k * d[1])
        if all(_apart(t, at, x) for x in others) and off(at) and \
                all(math.dist(at, O) > math.dist(x, O) for x in past):
            return t.tool(rule, inputs, name, reason, free=free, at=at)
    raise AssertionError(f"{rule}: no place on the line apart from the figure")


def setup(g, *names_):
    t = Trace(g)
    return t, [t.g(x) for x in names_]


def triangle_pts(params):
    return [(k, (params[k + "x"], params[k + "y"])) for k in "ABC"]


# ---------------------------------------------------------------- midpoints_line_parallel

@solver("midpoints_line_parallel")
def midpoints(params):
    A, B, C = [(k, (params[k + "x"], params[k + "y"])) for k in "ABC"]
    ax, ay = A[1]; bx, by = B[1]; cx, cy = C[1]
    g = {k: pt(k, *xy) for k, xy in (A, B, C)}
    g["D"] = pt("D", (ax + bx) / 2, (ay + by) / 2)
    g["E"] = pt("E", (ax + cx) / 2, (ay + cy) / 2)
    g.update(segs("AB", "BC", "CA", "DE"))
    g.update(h1=eq([seg("A", "D")], [seg("D", "B")]), h2=eq([seg("A", "E")], [seg("E", "C")]),
             goal=P.par("DE", "BC"))
    return g, [(m, _midpoints(g, m)) for m in MID_METHODS]


MID_METHODS = ["equal_triangles", "equal_and_parallel"]


def _midpoints(g, method):
    t, (A, B, C, D, Ee) = setup(g, "A", "B", "C", "D", "E")
    t.plan(MID_METHODS, method,
           "equal_triangles: the triangles on the halves of each side are equal (I.38), so DBE and DCE stand between the same parallels (I.39); "
           "equal_and_parallel: DE produced to twice its length makes a triangle equal to ADE (I.4), so CF is equal and parallel to DB (I.27, I.33)",
           {"equal_triangles": "use the equal triangles on the halves of the sides",
            "equal_and_parallel": "produce DE to twice its length and join its end to C"}[method])
    if method == "equal_and_parallel":
        ray = t.produce(D, Ee, "produce DE beyond E")
        F = t.tool("c.I3", [ray, D, Ee, D, Ee], "F", "from DE produced cut off EF equal to DE")
        t.step("g.join", [C, F], "join CF")
        eEF = pick(F, P.facts_of(F.value)[0])
        v = t.step("I.15", [D, F, A, C, Ee], "DF and AC cut at E: the vertical angles DEA and FEC are equal")
        k = t.step("I.4", [t.g("h2"), eEF, v], "AE, ED equal CE, EF and contain equal angles: the triangles AED and CEF are equal in every respect")
        fs = P.facts_of(k.value)
        aA = next(f for f in fs if f == eq([ang("D", "A", "E")], [ang("E", "C", "F")]))
        sAD = next(f for f in fs if f == eq([seg("A", "D")], [seg("C", "F")]))
        x1 = t.step("fig.same_angle", [Ee, A, D, C], "E is on AC, so the angle DAE is the angle DAC")
        x2 = t.step("fig.same_angle", [Ee, C, F, A], "E is on CA, so the angle ECF is the angle ACF")
        x3 = t.step("ax.trans", [x1, pick(k, aA)], "so the angle DAC equals the angle ECF")
        x4 = t.step("ax.trans", [x3, x2], "and so equals the angle ACF")
        p1 = t.step("I.27", [x4, D, B, C, F, A, C], "AC falls on AB and CF making the alternate angles DAC and ACF equal: DB is parallel to CF")
        e1 = t.step("ax.trans", [t.g("h1"), pick(k, sAD)], "DB and CF both equal AD, so DB equals CF")
        q = t.step("I.33", [e1, p1, D, B, F, C], "DB and FC are equal and parallel, so DF and BC, which join their ends, are equal and parallel")
        t.step("fig.par_on_line", [pick(q, P.par("BC", "DF")), D, F, Ee], "E is on DF, so DE is parallel to BC")
        return t
    t.step("g.join", [B, Ee], "join BE: the triangles ADE and DBE now stand on the halves of AB")
    t.step("g.join", [C, D], "join CD: the triangles ADE and EDC now stand on the halves of AC")
    K = free_point(t, "c.I31.line", [Ee, A, B], "K", "through E draw a straight line parallel to AB, so that ADE and DBE lie between the same parallels")
    L_ = free_point(t, "c.I31.line", [D, A, C], "L", "through D draw a straight line parallel to AC, so that ADE and EDC lie between the same parallels")
    t.step("g.join", [Ee, K], "draw the parallel EK")
    t.step("g.join", [D, L_], "draw the parallel DL")
    fK, fL = pick(K, P.par("EK", "AB")), pick(L_, P.par("DL", "AC"))
    s5 = t.step("I.38", [t.g("h1"), fK, A, D, D, B, Ee, Ee, K], "AD equals DB, on one straight line, and E is on the parallel to AB: the triangles ADE and DBE are equal")
    s6 = t.step("I.38", [t.g("h2"), fL, A, Ee, Ee, C, D, D, L_], "AE equals EC, on one straight line, and D is on the parallel to AC: the triangles ADE and EDC are equal")
    s7 = t.step("ax.trans", [s5, s6], "both equal the triangle ADE, so the triangles DBE and EDC are equal")
    t.step("I.39", [s7, s7, D, Ee, D, Ee, B, C], "the equal triangles DBE and DCE stand on the same base DE on the same side of it, so they are between the same parallels: DE is parallel to BC")
    return t


# ---------------------------------------------------------------- parallel_bisects_other_side

def pick(ref, fact):
    """The conclusion `fact` among a step's several conclusions, read by its place."""
    fs = P.facts_of(ref.value)
    k = fs.index(fact)
    if ref.parts is not None:
        return ref.parts[k]
    return Ref(f"{ref.ref}#{k}", fact)


def fresh_names(t, k, avoid=""):
    """k letters no point of the trace (or `avoid`) is named by, in order."""
    return trace_fresh(t, k, avoid=avoid, prefer="EFGHKLMNPQSTUVWXYZ")


def greater_square(t, fact, at=None):
    """The greater straight line has the greater square, proved where it is
    used, since Book I never states it: `fact` says BA is greater than CD.
    From BA cut off BE equal to CD (I.3); at E draw EK at right angles to BA
    (I.11); the circle with centre B through A meets EK at P, so that BP
    equals BA. The triangle BEP is right-angled at E, so the square on BP is
    the squares on BE, EP (I.47) and greater than the square on BE (the whole
    greater than its part); the squares on BP, BE are the squares on BA, CD.
    `at` names B, the end of the greater line the cut is made from (default
    an end the two lines share, else the first). Returns the step concluding
    the square on BA greater than the square on CD."""
    f = fact.value
    (x,), (y,) = f[1], f[2]
    big, small = P.letters(x), P.letters(y)
    b = at or next((c for c in big if c in small), big[0])
    a = big.replace(b, "", 1)
    c, d = (b, small.replace(b, "", 1)) if b in small else (small[0], small[1])
    B, A, C, D = (t.points[n] for n in (b, a, c, d))
    nE, nK, nP = fresh_names(t, 3)
    Ee = t.tool("c.I3.on", [A, B, C, D, fact], nE, f"from {b}{a} cut off {b}{nE} equal to {c}{d}")
    m = t.coords
    BA, BE = math.dist(m[b], m[a]), math.dist(m[b], m[nE])
    at0 = P.WANT["c.I11"]([Ee.value, B.value, A.value], nK)[0]
    u = P.sub(at0, m[nE])
    h = math.sqrt(BA * BA - BE * BE) / math.hypot(*u)
    P0 = (m[nE][0] + h * u[0], m[nE][1] + h * u[1])
    K = free_point(t, "c.I11", [Ee, B, A], nK, f"at {nE} draw {nE}{nK} at right angles to {b}{a}", avoid=[P0], past=[P0])
    jK = t.step("g.join", [Ee, K], f"join {nE}{nK}")
    circ = t.step("g.circle", [B, A], f"with centre {b} and distance {b}{a} describe a circle")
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


def greater_line(t, fact, reason):
    """The greater square stands on the greater straight line, proved where it
    is used: `fact` says the square on BA is greater than the square on CD.
    BA is not equal to CD, else their squares would be equal; nor less, else
    its square would be the less (greater_square, in the supposed figure);
    so it is greater. Returns the step concluding BA greater than CD."""
    f = fact.value
    (x,), (y,) = f[1], f[2]
    big, small = P.letters(x), P.letters(y)
    ns = list(dict.fromkeys(big + small))
    m = t.coords

    def figure(greater):
        # the supposed figure (note 51): the same points, the line supposed
        # the greater or equal drawn so, its end apart from the other line moved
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
        w = greater_square(sub, s_)
        sub.step("ax.absurd", [w, args[0]], f"but the square on {big} is greater than the square on {small}: impossible")

    n1 = t.suppose(eq([seg(*big)], [seg(*small)]), figure(None), [fact], f"suppose {big} were equal to {small}", equal)
    n2 = t.suppose(gt([seg(*small)], [seg(*big)]), figure("small"), [fact], f"suppose {big} were less than {small}", less)
    return t.step("ax.trichotomy", [n1, n2], reason)


@solver("parallel_bisects_other_side")
def parallel_bisects(params):
    (_, a), (_, b), (_, c) = triangle_pts(params)
    g = {k: pt(k, *xy) for k, xy in zip("ABC", (a, b, c))}
    g["D"] = pt("D", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    g["E"] = pt("E", (a[0] + c[0]) / 2, (a[1] + c[1]) / 2)
    g.update(segs("AB", "BC", "CA", "DE"))
    g.update(h1=eq([seg("A", "D")], [seg("D", "B")]), h2=P.par("DE", "BC"),
             goal=eq([seg("A", "E")], [seg("E", "C")]))
    return g, [(m, _parallel_bisects(g, m)) for m in PB_METHODS]


PB_METHODS = ["parallel_through_E", "parallel_through_C"]


def _parallel_bisects(g, method):
    t, (A, B, C, D, Ee) = setup(g, "A", "B", "C", "D", "E")
    t.plan(PB_METHODS, method,
           "parallel_through_E: the parallel to AB through E makes a parallelogram on DB; "
           "parallel_through_C: the parallel to AB through C meets DE produced and makes a parallelogram on DB",
           {"parallel_through_E": "through E draw a parallel to AB",
            "parallel_through_C": "through C draw a parallel to AB"}[method])
    if method == "parallel_through_C":
        F, fF, line = parallel_meet(t, C, A, B, D, Ee, "F", "sDE")
        pDF = t.step("fig.par_on_line", [t.g("h2"), D, Ee, F], "F is on DE produced, so DF is parallel to BC")
        pg = t.step("def.parallelogram_from", [D, B, C, F, fF, pDF, A, Ee], "DBCF has its opposite sides parallel, so it is a parallelogram")
        k = t.step("I.34", [pg], "the opposite sides of the parallelogram DBCF are equal")
        e1 = t.step("ax.trans", [t.g("h1"), pick(k, eq([seg("B", "D")], [seg("C", "F")]))], "AD and CF both equal DB, so AD equals CF")
        a1 = t.step("I.29.alt", [fF, B, D, C, F, A, C], "AC falls on the parallels AB and CF: the alternate angles BAC and ACF are equal")
        a2 = t.step("fig.same_angle", [B, A, C, D], "D is on AB, so the angle DAC is the angle BAC")
        a3 = t.step("fig.same_angle", [C, A, D, Ee], "E is on AC, so the angle DAE is the angle DAC")
        a4 = t.step("fig.same_angle", [A, C, F, Ee], "E is on CA, so the angle ECF is the angle ACF")
        a5 = t.step("ax.trans", [a3, a2], "so the angle DAE equals the angle BAC")
        a6 = t.step("ax.trans", [a5, a1], "and so equals the angle ACF")
        eA = t.step("ax.trans", [a6, a4], "and so equals the angle ECF")
        d1 = t.step("I.29.alt", [fF, A, B, line["K"], C, D, F], "DF falls on the parallels AB and CF: the alternate angles ADF and DFC are equal")
        d2 = t.step("fig.same_angle", [F, D, A, Ee], "E is on DF, so the angle ADE is the angle ADF")
        d3 = t.step("fig.same_angle", [D, F, C, Ee], "E is on FD, so the angle EFC is the angle DFC")
        d4 = t.step("ax.trans", [d2, d1], "so the angle ADE equals the angle DFC")
        eD = t.step("ax.trans", [d4, d3], "and so equals the angle EFC")
        t.step("I.26", [eA, eD, e1, A, D, Ee, C, F, Ee],
               "the triangles ADE and CFE have the angles at A and C equal, the angles at D and F equal, and the sides AD, CF, between the equal angles, equal: so AE equals CE")
        return t
    F, fF, _ = parallel_meet(t, Ee, A, B, B, C, "F", "sBC")
    s2 = t.step("def.parallelogram_from", [D, B, F, Ee, fF, t.g("h2"), A, C], "DBFE has its opposite sides parallel, so it is a parallelogram")
    s3 = t.step("I.34", [s2], "the opposite sides of the parallelogram DBFE are equal")
    s4 = t.step("ax.trans", [t.g("h1"), pick(s3, eq([seg("B", "D")], [seg("E", "F")]))], "AD and EF both equal DB, so AD equals EF")
    s5 = t.step("I.29.ext", [fF, Ee, F, A, B, Ee, A, C], "EF is parallel to AB and AC falls on them: the exterior angle CEF equals the interior opposite angle EAB")
    s6 = t.step("fig.same_angle", [B, A, Ee, D], "the angle BAE is the angle DAE, since D is on AB")
    s7 = t.step("ax.trans", [s5, s6], "so the angle CEF equals the angle DAE")
    s8 = t.step("I.29.ext", [t.g("h2"), D, Ee, B, C, D, B, A], "DE is parallel to BC and AB falls on them: the exterior angle ADE equals the interior opposite angle DBC")
    s9 = t.step("I.29.ext", [fF, F, Ee, B, A, F, B, C], "EF is parallel to AB and BC falls on them: the exterior angle CFE equals the interior opposite angle FBA")
    s10 = t.step("fig.same_angle", [A, B, C, D], "the angle DBC is the angle ABC, since D is on BA")
    s11 = t.step("fig.same_angle", [C, B, A, F], "the angle FBA is the angle CBA, since F is on BC")
    s12 = t.step("ax.trans", [s8, s10], "so the angle ADE equals the angle ABC")
    s13 = t.step("ax.trans", [s12, s11], "and so the angle ADE equals the angle FBA")
    s14 = t.step("ax.trans", [s13, s9], "and so the angle ADE equals the angle CFE")
    t.step("I.26", [s7, s14, s4, A, D, Ee, Ee, F, C],
           "the triangles ADE and EFC have the angles at A and E equal, the angles at D and F equal, and the sides AD, EF, between the equal angles, equal: so AE equals EC")
    return t



def place(points, turn=0.0, scale=1.0, cx=0.5, cy=0.5):
    out = rot([(k, (x * scale, y * scale)) for k, (x, y) in points], turn, cx, cy)
    return out


def i36(t, inputs):
    """I.35/I.36's inputs: then the points the parallel is written with that are
    not vertices, in the order written."""
    fp = P.one_fact(inputs[1].value)
    vert = [x.value["pt"] for x in inputs[4:12]]
    return list(inputs) + [t.points[k] for k in dict.fromkeys(fp[1] + fp[2]) if k not in vert]


def i30(t, f, g):
    """I.30's inputs: the two parallels, then the points they are written with."""
    fs = [P.one_fact(x.value) for x in (f, g)]
    order = list(dict.fromkeys(fs[0][1] + fs[0][2] + fs[1][1] + fs[1][2]))
    return [f, g] + [t.points[k] for k in order]


def segs(*names_):
    return {"s" + n: {"seg": "".join(sorted(n))} for n in names_}


# ---------------------------------------------------------------- isosceles_least_perimeter

@solver("isosceles_least_perimeter")
def least_perimeter(params):
    L, h, off, turn = params["AC"], params["height"], params["D_offset"], params["turn_deg"]
    g = place([("A", (0, 0)), ("C", (L, 0)), ("B", (L / 2, h)), ("D", (L / 2 + off, h))], turn)
    g.update(segs("AC", "AB", "BC", "AD", "DC", "BD"))
    g.update(h1=eq([seg("A", "B")], [seg("B", "C")]), h2=P.par("AC", "BD"),
             goal=gt([seg("A", "D"), seg("D", "C")], [seg("A", "B"), seg("B", "C")]))
    methods = ["produce_AB", "produce_CB"]
    feature = ("produce_AB: AB produced beyond B gives a point E with BE equal to BC; "
               "produce_CB: CB produced beyond B gives a point E with BE equal to AB; "
               "either way the triangle EBD is compared with the triangle on BD and the other equal side")
    out = []
    # Either equal side may be produced beyond B; the other end is then reflected in BD.
    for X, Y, name in (("A", "C", methods[0]), ("C", "A", methods[1])):
        t = Trace(g)
        t.plan(methods, name, feature, f"produce {X}B beyond B and cut off BE equal to {X}B, so that BE is equal to B{Y} too")
        Xr, Yr, B, D = t.g(X), t.g(Y), t.g("B"), t.g("D")
        ray = t.produce(Xr, B, f"produce {X}B beyond B")
        Ee = t.tool("c.I3", [ray, Xr, B, Xr, B], "E", f"from {X}B produced cut off BE equal to {X}B")
        t.step("g.join", [D, Ee], "join DE")
        near, far = "same", "opposite"
        case = t.step("rec.side", [Xr, Ee, D, Yr], "",
                      decision=([near, far], f"whether D lies on the same side of the straight line {X}E as {Y}, or on the other side"))
        if case.value == near:
            t.steps[-1]["reason"] = f"D is on the same side of {X}E as {Y}: BD lies inside the angle EB{Y}"
            s4 = t.step("I.29.ext", [t.g("h2"), B, D, Xr, Yr, B, Xr, Ee],
                        f"BD is parallel to {X}{Y} and {X}E falls on them: the exterior angle EBD equals the interior opposite angle B{X}{Y}")
            s5 = t.step("I.29.alt", [t.g("h2"), D, B, Yr, Xr, B, Yr],
                        f"BD is parallel to {X}{Y} and B{Y} falls on them: the alternate angles DB{Y} and B{Y}{X} are equal")
            s6 = t.step("I.5", [t.g("h1")], "AB equals BC, so the angles at the base AC of the triangle ABC are equal")
            s7 = t.step("ax.trans", [s4, s6], f"so the angle EBD equals the angle B{Y}{X}")
            s8 = t.step("ax.trans", [s7, s5], f"and so the angle EBD equals the angle DB{Y}")
        else:
            # a reason states only what holds in its own case (trace review 15 F1)
            t.steps[-1]["reason"] = f"D is on the other side of the straight line {X}E from {Y}"
            a1 = t.step("I.29.alt", [t.g("h2"), D, B, Xr, Yr, B, Xr],
                        f"BD is parallel to {X}{Y} and {X}E falls on them: the alternate angles DB{X} and B{X}{Y} are equal")
            a2 = t.step("I.13", [D, B, Ee, Xr], f"DB stands on the straight line {X}E: the angles DBE, DB{X} together equal two right angles")
            a3 = t.step("I.29.int", [t.g("h2"), B, D, Yr, Xr, B, Yr],
                        f"BD is parallel to {X}{Y} and B{Y} falls on them: the interior angles DB{Y}, B{Y}{X} on the same side together equal two right angles")
            a4 = t.step("I.5", [t.g("h1")], "AB equals BC, so the angles at the base AC of the triangle ABC are equal")
            a5 = t.step("ax.subst", [a2, a1], f"put the angle B{X}{Y} for its equal DB{X}", out=ang("D", "B", X))
            a6 = t.step("ax.subst", [a5, a4], f"put the angle B{Y}{X} for its equal B{X}{Y}", out=ang("B", X, Y))
            a7 = t.step("ax.trans", [a6, a3], f"both are two right angles: DBE, B{Y}{X} together equal DB{Y}, B{Y}{X} together")
            s8 = t.step("ax.cancel", [a7], f"take the common angle B{Y}{X} away: the angle EBD equals the angle DB{Y}")
        s9 = t.step("ax.trans", [Ee, t.g("h1")], f"BE equals {X}B, which equals B{Y}: so BE equals B{Y}")
        s10 = t.step("ax.common", [B, D], f"BD is a side of both triangles EBD and {Y}BD")
        s11 = t.step("I.4", [s9, s10, s8], f"the triangles EBD and {Y}BD have two sides and the included angle equal, so DE equals D{Y}")
        s12 = t.step("I.20", [Xr, D, Ee], f"in the triangle {X}DE, {X}D and DE together are greater than {X}E")
        s13 = t.step("fig.seg_sum", [Xr, B, Ee], f"{X}E is made up of {X}B and BE")
        s14 = t.step("ax.subst", [s12, s13], f"so {X}D and DE together are greater than {X}B and BE")
        s15 = t.step("ax.subst", [s14, s9], f"put B{Y} for its equal BE")
        t.step("ax.subst", [s15, pick(s11, eq([seg("D", "E")], [seg("D", Y)]))], f"put D{Y} for its equal DE: AD and DC together are greater than AB and BC")
        t.case = "D on the side of " + Y if case.value == near else "D on the far side from " + Y
        out.append((name, t))
    return g, out


# ---------------------------------------------------------------- two_isosceles_same_base

@solver("two_isosceles_same_base")
def two_isosceles(params):
    L, hc, hd, turn = params["AB"], params["hC"], params["hD"], params["turn_deg"]
    g = place([("A", (0, 0)), ("B", (L, 0)), ("C", (L / 2, hc)), ("D", (L / 2, hd))], turn)
    g.update(segs("AB", "CA", "CB", "DA", "DB", "CD"))
    g.update(h1=eq([seg("C", "A")], [seg("C", "B")]), h2=eq([seg("D", "A")], [seg("D", "B")]))
    t = Trace(g)
    # which vertex is nearer AB: the line from A to it lies inside the angle
    # between AB and the line to the other
    near = t.step("rec.between", [t.g("A"), t.g("B"), t.g("C"), t.g("D")], "",
                  decision=(["AC", "AD"], "which of C, D is nearer AB: AD lies inside the angle BAC, or AC inside the angle BAD"))
    V = near.value[1]
    U = "C" if V == "D" else "D"
    t.steps[-1]["reason"] = f"A{V} lies inside the angle BA{U}"
    t.case = f"{V} nearer AB"
    g["goal"] = [eq([ang("A", "E", U)], ["R"]), eq([ang("B", "E", U)], ["R"])]
    A, B, Ur, Vr = t.g("A"), t.g("B"), t.g(U), t.g(V)
    hU, hV = (t.g("h1"), t.g("h2")) if U == "C" else (t.g("h2"), t.g("h1"))
    s1 = t.step("ax.common", [Ur, Vr], f"{U}{V} is a side of both triangles A{U}{V} and B{U}{V}")
    s2 = t.step("I.8", [hU, s1, hV], f"the triangles A{U}{V} and B{U}{V} have their three sides equal, so the angles A{U}{V} and B{U}{V} are equal")
    ray = t.produce(Ur, Vr, f"produce {U}{V} beyond {V}")
    Ee = t.step("g.mark", [ray, t.g("sAB"), Ur, Vr, A, B], f"mark E where {U}{V} produced meets AB",
                result=pt("E", *_meet(t, U, V, "A", "B")))
    s5 = t.step("fig.same_angle", [Vr, Ur, A, Ee], f"E is on {U}{V} produced, so the angle A{U}E is the angle A{U}{V}")
    s6 = t.step("fig.same_angle", [Vr, Ur, B, Ee], f"and the angle B{U}E is the angle B{U}{V}")
    s7 = t.step("ax.trans", [s5, s2], f"so the angle A{U}E equals the angle B{U}{V}")
    s8 = t.step("ax.trans", [s7, s6], f"and so the angles A{U}E and B{U}E are equal")
    s9 = t.step("ax.common", [Ur, Ee], f"{U}E is a side of both triangles A{U}E and B{U}E")
    s10 = t.step("I.4", [hU, s9, s8], f"the triangles A{U}E and B{U}E have two sides and the included angle equal, so the angles A E{U} and B E{U} are equal".replace("A E", "AE").replace("B E", "BE"))
    t.step("def.right", [pick(s10, eq([ang("A", "E", U)], [ang("B", "E", U)])), A, Ee, B, Ur],
           f"{U}E stands on AB making the adjacent angles equal, so each is a right angle")
    return g, [("equal_angles", t)]


def _meet(t, p, q, r, s):
    m = t.coords
    a, b, c, d = m[p], m[q], m[r], m[s]
    u, w = P.sub(b, a), P.sub(d, c)
    k = P.cross(P.sub(c, a), w) / P.cross(u, w)
    return a[0] + k * u[0], a[1] + k * u[1]


# ---------------------------------------------------------------- right_triangle_cut_off

@solver("right_triangle_cut_off")
def right_cut_off(params):
    ab, bc, turn = params["AB"], params["BC"], params["turn_deg"]
    ac = math.hypot(ab, bc)
    d = (bc * ab / ac, ab - ab * ab / ac)
    g = place([("B", (0, 0)), ("A", (0, ab)), ("C", (bc, 0))], turn)
    g.update(segs("AB", "BC", "AC"))
    # the item instructs the cut-off, so it presupposes AC greater than AB
    g.update(h1=eq([ang("A", "B", "C")], ["R"]), h2=gt([seg("A", "C")], [seg("A", "B")]),
             goal=eq([ang("B", "A", "C")], [ang("C", "B", "D"), ang("C", "B", "D")]))
    t, (A, B, C) = setup(g, "A", "B", "C")
    D = t.tool("c.I3.on", [C, A, A, B, t.g("h2")], "D", "from AC, the greater, cut off AD equal to AB")
    t.step("g.join", [B, D], "join BD")
    s1 = t.step("I.5", [D], "AD equals AB, so the angles ADB and ABD at the base BD are equal")
    s2 = t.step("I.32.sum", [A, B, D], "the three angles of the triangle ABD together equal two right angles")
    s3 = t.step("ax.subst", [s2, s1], "put the angle ABD for its equal ADB",
                result=eq(["R", "R"], [ang("A", "B", "D"), ang("A", "B", "D"), ang("B", "A", "D")]))
    s4 = t.step("fig.ang_sum", [A, B, C, D], "BD lies inside the angle ABC, so that angle is made up of ABD and DBC")
    s5 = t.step("ax.subst", [t.g("h1"), s4], "the angle ABC is right, so ABD and DBC together make one right angle")
    s6 = t.step("ax.doubles", [s5], "doubling: twice ABD and twice DBC together make two right angles")
    s7 = t.step("ax.trans", [s3, s6], "both equal two right angles")
    s8 = t.step("ax.cancel", [s7], "take twice the angle ABD from both: the angle BAD is twice the angle DBC")
    s9 = t.step("fig.same_angle", [D, A, B, C], "D is on AC, so the angle BAD is the angle BAC")
    t.step("ax.subst", [s8, s9], "so the angle BAC is twice the angle CBD")
    return g, [("angle_sum", t)]


# ---------------------------------------------------------------- sss_equal_in_every_respect

@solver("sss_equal_in_every_respect")
def sss_every_respect(params):
    ab, ac, a_deg = params["AB"], params["AC"], params["angle_A_deg"]
    t1, t2, mirror = params["turn1_deg"], params["turn2_deg"], params["mirror"]
    th = math.radians(a_deg)
    tri1 = [("A", (0, 0)), ("B", (ab, 0)), ("C", (ac * math.cos(th), ac * math.sin(th)))]
    sgn = -1 if mirror else 1
    tri2 = [("D", (0, 0)), ("E", (ab, 0)), ("F", (ac * math.cos(th), sgn * ac * math.sin(th)))]
    g = rot(tri1, t1, 0.28, 0.5)
    g.update(rot(tri2, t2, 0.72, 0.5))
    g.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
    g.update(h1=eq([seg("A", "B")], [seg("D", "E")]), h2=eq([seg("A", "C")], [seg("D", "F")]),
             h3=eq([seg("B", "C")], [seg("E", "F")]),
             goal=[eq([ang("A", "B", "C")], [ang("D", "E", "F")]), eq([ang("A", "C", "B")], [ang("D", "F", "E")]),
                   eq([tri("A", "B", "C")], [tri("D", "E", "F")])])
    t = Trace(g)
    s1 = t.step("I.8", [t.g("h1"), t.g("h2"), t.g("h3")], "the three sides are equal each to each, so the angles BAC and EDF, contained by the equal sides, are equal")
    t.step("I.4", [t.g("h1"), t.g("h2"), s1], "two sides and the included angle are now equal, so the remaining angles are equal each to each and the triangles are equal")
    return g, [("sss_then_sas", t)]


# ---------------------------------------------------------------- perpendicular_shortest

PERP_METHODS = ["I.17", "I.16", "I.32"]
PERP_FEATURE = ("I.17: two angles of the triangle PQR are less than two right angles, and one of them is right; "
                "I.16: RQ produced beyond Q makes an exterior angle at Q, a right angle, greater than the angle at R; "
                "I.32: the three angles of PQR make two right angles, and one of them is right")


@solver("perpendicular_shortest")
def perp_shortest(params):
    d, qr, turn = params["dist"], params["QR"], params["turn_deg"]
    g = place([("B", (-0.9, 0)), ("C", (0.9, 0)), ("Q", (0, 0)), ("R", (qr, 0)), ("P", (0, d))], turn, 0.5)
    g.update(segs("BC", "PQ", "PR"))
    g.update(h1=eq([ang("P", "Q", "B")], ["R"]), h2=eq([ang("P", "Q", "C")], ["R"]))
    out = []
    for method in PERP_METHODS:
        t, (Pp, Q, Rr, B, C) = setup(g, "P", "Q", "R", "B", "C")
        side = t.step("rec.ray", [Q, C, Rr], "", decision=(["same", "opposite"], "whether R lies on the ray from Q through C or on the ray through B")).value
        X, h = ("C", t.g("h2")) if side == "same" else ("B", t.g("h1"))
        Y, hY = ("B", t.g("h1")) if X == "C" else ("C", t.g("h2"))
        t.steps[-1]["reason"] = f"R lies on Q{X}"
        t.case = f"R on Q{X}"
        x = t.step("fig.same_angle", [t.g(X), Q, Pp, Rr], f"R is on Q{X}, so the angle PQR is the angle PQ{X}")
        rQ = t.step("ax.trans", [h, x], "PQ is perpendicular to BC, so the angle PQR is a right angle")
        # the methods part here (note 54 C4; trace review 5 M1)
        t.plan(PERP_METHODS, method, PERP_FEATURE, {"I.17": "use I.17 in the triangle PQR",
                                                     "I.16": f"use I.16: RQ produced beyond Q is Q{Y}",
                                                     "I.32": "use I.32 in the triangle PQR"}[method])
        if method == "I.17":
            s1 = t.step("I.17", [Pp, Q, Rr], "the angles PQR and PRQ of the triangle PQR are together less than two right angles")
            s2 = t.step("ax.subst", [s1, rQ], "the angle PQR is a right angle",
                        result=gt(["R", "R"], ["R", ang("P", "R", "Q")]))
            s3 = t.step("ax.cancel", [s2], "take one right angle from both: the angle PRQ is less than a right angle")
        elif method == "I.16":
            s1 = t.step("I.16", [Pp, Rr, Q, t.g(Y)], f"RQ of the triangle PRQ is produced to {Y}: the exterior angle PQ{Y} is greater than the interior opposite angle PRQ")
            s3 = t.step("ax.subst", [pick(s1, gt([ang("P", "Q", Y)], [ang("P", "R", "Q")])), hY], f"the angle PQ{Y} is a right angle: so a right angle is greater than the angle PRQ",
                        out=ang("P", "Q", Y))
        else:
            s1 = t.step("I.32.sum", [Pp, Q, Rr], "the three angles of the triangle PQR together equal two right angles")
            s2 = t.step("ax.subst", [s1, rQ], "the angle PQR is a right angle", out=ang("P", "Q", "R"))
            s2b = t.step("ax.cancel", [s2], "take one right angle from both: the angles PRQ and QPR together equal a right angle")
            s3w = t.step("ax.whole_part_sum", [s2b], "a right angle, the whole, is greater than its part PRQ")
            s3 = pick(s3w, gt(["R"], [ang("P", "R", "Q")]))
        s4 = t.step("ax.subst", [s3, rQ], "so the angle PQR, a right angle, is greater than the angle PRQ",
                    result=gt([ang("P", "Q", "R")], [ang("P", "R", "Q")]))
        t.step("I.19", [s4], "the greater angle has the greater side opposite it: PR is greater than PQ")
        out.append((method, t))
    return g, out


# ---------------------------------------------------------------- square_opposite_sides_parallel

def square_pts(sd, turn, names_="ABCD"):
    a, b, c, d = names_
    return place([(a, (0, 0)), (b, (sd, 0)), (c, (sd, sd)), (d, (0, sd))], turn)


SQPAR_METHODS = ["interior_angles", "exterior_angle", "diagonal"]
SQPAR_FEATURE = ("interior_angles: a side falls on two sides making the interior angles on one side two right angles (I.28); "
                 "exterior_angle: a side produced makes an exterior angle equal to the interior opposite angle (I.28); "
                 "diagonal: a diagonal makes alternate angles equal (I.4, I.27)")


@solver("square_opposite_sides_parallel")
def square_parallel(params):
    g = square_pts(params["side"], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=["sq", "ABCD"], goal=[P.par("AB", "DC"), P.par("AD", "BC")])
    out = []
    for method in SQPAR_METHODS:
        t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
        R = {"A": A, "B": B, "C": C, "D": D}
        h = t.g("h1")
        t.plan(SQPAR_METHODS, method, SQPAR_FEATURE, {"interior_angles": "use the interior angles on one side of a side",
                                                       "exterior_angle": "produce a side and use the exterior angle",
                                                       "diagonal": "join a diagonal and use the alternate angles"}[method])
        right = {}

        def r(X, Y, Z):
            k = ang(X, Y, Z)
            if k not in right:
                right[k] = t.step("def.square", [h], f"a square has all its angles right angles: {X}{Y}{Z} is right", result=eq([k], ["R"]))
            return right[k]
        if method == "interior_angles":
            s1, s2, s3 = r("D", "A", "B"), r("A", "B", "C"), r("B", "C", "D")
            s4 = t.step("ax.add", [s1, s2], "so the angles DAB and ABC together make two right angles",
                        result=eq(["R", "R"], [ang("A", "B", "C"), ang("B", "A", "D")]))
            s5 = t.step("I.28", [s4, A, D, B, C, A, B], "AB falls on AD and BC making the interior angles on one side equal to two right angles, so AD is parallel to BC")
            s6 = t.step("ax.add", [s2, s3], "the angles ABC and BCD together make two right angles", side=["R", "R"])
            s7 = t.step("I.28", [s6, B, A, C, D, B, C], "BC falls on BA and CD making the interior angles on one side equal to two right angles, so AB is parallel to DC")
            t.step("g.state", [s7, s5], "both pairs of opposite sides are parallel")
        elif method == "exterior_angle":
            pars = []
            # AB produced beyond B to E: the exterior angle EBC and the interior DAB; then BC produced beyond C to F
            for (X, Y, Z, W, N) in (("A", "B", "C", "D", "E"), ("B", "C", "D", "A", "F")):
                Np = produced_point(t, R[X], R[Y], N, free="any side produced beyond either end: the same argument with the letters moved round" if N == "E" else None)
                R[N] = Np
                u1 = t.step("I.13", [R[Z], R[Y], R[X], Np], f"{Z}{Y} stands on the straight line {X}{N}: the angles {X}{Y}{Z} and {Z}{Y}{N} together equal two right angles")
                u2 = t.step("ax.subst", [u1, r(X, Y, Z)], f"the angle {X}{Y}{Z} is a right angle", out=ang(X, Y, Z))
                rN = t.step("ax.cancel", [u2], f"take one right angle from both: the angle {Z}{Y}{N} is a right angle")
                e = t.step("ax.trans", [rN, r(W, X, Y)], f"both are right angles: the exterior angle {N}{Y}{Z} equals the interior opposite angle {Y}{X}{W}")
                pars.append(t.step("I.28", [e, R[Y], R[Z], R[X], R[W], R[Y], R[X], Np],
                                   f"{X}{Y} produced makes the exterior angle {N}{Y}{Z} equal to the interior opposite angle {Y}{X}{W}: {Y}{Z} is parallel to {X}{W}"))
            t.step("g.state", [pars[1], pars[0]], "both pairs of opposite sides are parallel")
        else:
            t.step("g.join", [A, C], "join the diagonal AC", free="either diagonal: AC or BD, the same argument with the letters moved round")
            e1 = t.step("def.square", [h], "a square has all its sides equal: AB equals CD", result=eq([seg("A", "B")], [seg("C", "D")]))
            e2 = t.step("def.square", [h], "BC equals DA", result=eq([seg("A", "D")], [seg("B", "C")]))
            e3 = t.step("ax.trans", [r("A", "B", "C"), r("C", "D", "A")], "both are right angles, so the angles ABC and CDA are equal")
            k = t.step("I.4", [e1, e2, e3], "AB, BC equal CD, DA and contain equal angles: the triangles ABC and CDA are equal in every respect")
            fs = P.facts_of(k.value)
            a1 = next(f for f in fs if f == eq([ang("B", "A", "C")], [ang("A", "C", "D")]))
            a2 = next(f for f in fs if f == eq([ang("B", "C", "A")], [ang("C", "A", "D")]))
            p1 = t.step("I.27", [pick(k, a1), B, A, C, D, A, C], "AC falls on AB and CD making the alternate angles BAC and ACD equal: AB is parallel to CD")
            p2 = t.step("I.27", [pick(k, a2), B, C, A, D, C, A], "CA falls on CB and AD making the alternate angles BCA and CAD equal: BC is parallel to AD")
            t.step("g.state", [p1, p2], "both pairs of opposite sides are parallel")
        out.append((method, t))
    return g, out


# ---------------------------------------------------------------- square_on_hypotenuse_angles

@solver("square_on_hypotenuse_angles")
def square_hyp(params):
    ab, ac, turn = params["AB"], params["AC"], params["turn_deg"]
    A, B, C = (0, 0), (ab, 0), (0, ac)
    u = (C[0] - B[0], C[1] - B[1])
    n = (u[1], -u[0])          # points away from A
    if n[0] * (A[0] - B[0]) + n[1] * (A[1] - B[1]) > 0:
        n = (-n[0], -n[1])
    D = (B[0] + n[0], B[1] + n[1])
    Ee = (C[0] + n[0], C[1] + n[1])
    g = place([("A", A), ("B", B), ("C", C), ("D", D), ("E", Ee)], turn, 0.6)
    g.update(segs("AB", "AC", "BC", "BD", "DE", "EC", "AD"))     # "and AD be joined": the hypothesis draws it
    g.update(h1=eq([ang("B", "A", "C")], ["R"]), h2=["sq", P.fig_name("sq", "BDEC")],
             goal=eq([ang("B", "A", "D"), ang("B", "D", "A")], [ang("B", "C", "A")]))
    t, (Aa, Bb, Cc, Dd) = setup(g, "A", "B", "C", "D")
    s1 = t.step("I.32.sum", [Aa, Bb, Dd], "the three angles of the triangle ABD together equal two right angles")
    s2 = t.step("fig.ang_sum", [Aa, Bb, Dd, Cc], "BC lies inside the angle ABD, so that angle is made up of ABC and CBD")
    s3 = t.step("def.square", [t.g("h2")], "CBD is an angle of the square on BC, so it is a right angle", result=eq([ang("C", "B", "D")], ["R"]))
    s4 = t.step("ax.subst", [s2, s3], "so the angle ABD is the angle ABC and a right angle")
    s5 = t.step("ax.subst", [s1, s4], "put this for the angle ABD in the triangle ABD")
    s6 = t.step("I.32.sum", [Aa, Bb, Cc], "the three angles of the triangle ABC together equal two right angles")
    s7 = t.step("ax.subst", [s6, t.g("h1")], "the angle BAC is a right angle", out=ang("B", "A", "C"))
    s8 = t.step("ax.trans", [s5, s7], "both equal two right angles")
    t.step("ax.cancel", [s8], "take the angle ABC and a right angle from both: the angles BAD and BDA together equal the angle BCA")
    return g, [("angle_sums", t)]


# ---------------------------------------------------------------- rhombus_opposite_angles

@solver("rhombus_opposite_angles")
def rhombus(params):
    sd, a_deg, turn = params["side"], params["angle_A_deg"], params["turn_deg"]
    th = math.radians(a_deg)
    D = (sd * math.cos(th), sd * math.sin(th))
    g = place([("A", (0, 0)), ("B", (sd, 0)), ("C", (sd + D[0], D[1])), ("D", D)], turn)
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=["rh", "ABCD"], goal=[eq([ang("D", "A", "B")], [ang("B", "C", "D")]), eq([ang("A", "B", "C")], [ang("C", "D", "A")])])
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    h = t.g("h1")
    t.step("g.join", [B, D], "join BD, making the triangles ABD and CBD")
    s2 = t.step("def.rhombus", [h], "a rhombus has all its sides equal: AB equals BC", result=eq([seg("A", "B")], [seg("B", "C")]))
    s3 = t.step("def.rhombus", [h], "AD equals DC", result=eq([seg("A", "D")], [seg("C", "D")]))
    s4 = t.step("ax.common", [B, D], "BD is a side of both triangles")
    s5 = t.step("I.8", [s2, s3, s4], "the triangles ABD and CBD have their three sides equal, so the angles BAD and BCD are equal")
    t.step("g.join", [A, C], "join AC, making the triangles BAC and DAC")
    s7 = t.step("def.rhombus", [h], "BA equals AD", result=eq([seg("A", "B")], [seg("A", "D")]))
    s8 = t.step("def.rhombus", [h], "BC equals CD", result=eq([seg("B", "C")], [seg("C", "D")]))
    s9 = t.step("ax.common", [A, C], "AC is a side of both triangles")
    s10 = t.step("I.8", [s7, s8, s9], "the triangles BAC and DAC have their three sides equal, so the angles ABC and ADC are equal")
    t.step("g.state", [s5, s10], "both pairs of opposite angles are equal")
    return g, [("diagonals", t)]


# ---------------------------------------------------------------- bisecting_diagonals_parallelogram

@solver("bisecting_diagonals_parallelogram")
def diag_bisect(params):
    a, b, th, turn = params["half_AC"], params["half_BD"], math.radians(params["angle_deg"]), params["turn_deg"]
    g = place([("O", (0, 0)), ("A", (-a, 0)), ("C", (a, 0)), ("B", (b * math.cos(th), b * math.sin(th))),
               ("D", (-b * math.cos(th), -b * math.sin(th)))], turn)
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD"))
    g.update(h1=eq([seg("A", "O")], [seg("O", "C")]), h2=eq([seg("B", "O")], [seg("O", "D")]), goal=["pg", "ABCD"])
    t, (A, B, C, D, O) = setup(g, "A", "B", "C", "D", "O")
    s1 = t.step("I.15", [A, C, B, D, O], "AC and BD cut at O, so the vertical angles AOB and COD are equal")
    s2 = t.step("I.4", [t.g("h1"), t.g("h2"), s1], "the triangles AOB and COD have two sides and the included angle equal, so the angles OAB and OCD are equal")
    s3 = t.step("fig.same_angle", [C, A, B, O], "O is on AC, so the angle OAB is the angle CAB")
    s4 = t.step("fig.same_angle", [A, C, D, O], "and the angle OCD is the angle ACD")
    s5 = t.step("ax.trans", [s3, pick(s2, eq([ang("O", "A", "B")], [ang("O", "C", "D")]))], "so the angle CAB equals the angle OCD")
    s6 = t.step("ax.trans", [s5, s4], "and so the alternate angles CAB and ACD are equal")
    s7 = t.step("I.27", [s6, B, A, C, D, A, C], "AC falls on AB and CD making the alternate angles equal, so AB is parallel to CD")
    s8 = t.step("I.15", [A, C, D, B, O], "the vertical angles AOD and COB are equal")
    s9 = t.step("I.4", [t.g("h1"), t.g("h2"), s8], "the triangles AOD and COB have two sides and the included angle equal, so the angles OAD and OCB are equal")
    s10 = t.step("fig.same_angle", [C, A, D, O], "the angle OAD is the angle CAD")
    s11 = t.step("fig.same_angle", [A, C, B, O], "the angle OCB is the angle ACB")
    s12 = t.step("ax.trans", [s10, pick(s9, eq([ang("O", "A", "D")], [ang("O", "C", "B")]))], "so the angle CAD equals the angle OCB")
    s13 = t.step("ax.trans", [s12, s11], "and so the alternate angles CAD and ACB are equal")
    s14 = t.step("I.27", [s13, D, A, C, B, A, C], "AC falls on AD and CB making the alternate angles equal, so AD is parallel to BC")
    t.step("def.parallelogram_from", [A, B, C, D, s7, s14], "both pairs of opposite sides are parallel, so ABCD is a parallelogram")
    return g, [("alternate_angles", t)]


# ---------------------------------------------------------------- quad_sides_exceed_diagonals

@solver("quad_sides_exceed_diagonals")
def quad_sides(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABCD"}
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(goal=gt([seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A")], [seg("A", "C"), seg("B", "D")]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    t.step("g.join", [A, C], "join the diagonal AC")
    t.step("g.join", [B, D], "join the diagonal BD")
    s3 = t.step("I.20", [A, B, C], "in the triangle ABC, AB and BC together are greater than AC")
    s4 = t.step("I.20", [A, D, C], "in the triangle ADC, AD and DC together are greater than AC")
    s5 = t.step("I.20", [B, A, D], "in the triangle BAD, BA and AD together are greater than BD")
    s6 = t.step("I.20", [B, C, D], "in the triangle BCD, BC and CD together are greater than BD")
    s7 = t.step("ax.add_unequal", [s3, s4], "adding: the four sides are together greater than twice AC")
    s8 = t.step("ax.add_unequal", [s5, s6], "adding: the four sides are together greater than twice BD")
    s9 = t.step("ax.add_unequal", [s7, s8], "adding: twice the four sides are greater than twice AC and BD together")
    t.step("ax.halves_unequal", [s9], "halving: the four sides are together greater than the two diagonals")
    return g, [("triangles", t)]


# ---------------------------------------------------------------- square_secant_exceeds_diagonal

@solver("square_secant_exceeds_diagonal")
def square_secant(params):
    sd, turn, k = params["side"], params["turn_deg"], params["BE_over_side"]
    mirror = bool(params.get("mirror"))
    # X is the corner whose side is produced to F, Y the other (mirror: the line cuts DC)
    X, Y = ("D", "B") if not mirror else ("B", "D")
    E0, F0 = ((sd, k * sd), (sd / k, sd)) if not mirror else ((k * sd, sd), (sd, sd / k))
    pts_ = [("A", (0, 0)), ("B", (sd, 0)), ("C", (sd, sd)), ("D", (0, sd)), ("E", E0), ("F", F0)]
    g = place(pts_, turn, 0.75)
    g.update(segs("AB", "BC", "CD", "DA", "AF", "CF"))
    # the straight line through A meets the side produced beyond C at F: a
    # datum of the problem (note 61 F2), which the recognition reads
    g.update(h1=["sq", "ABCD"], h2=P.norm(["line", X + "CF"]))
    t, (A, B, C, D, Ee, F) = setup(g, "A", "B", "C", "D", "E", "F")
    on = t.step("rec.on_line", [F, D, C, B, C, t.g("h2")], "",
                decision=(["DC", "BC"], "which side of the square, produced beyond C, the point F lies on"))
    X = on.value[0]
    t.steps[-1]["reason"] = f"F is on the straight line {X}C"
    t.case = f"F on {X}C produced"
    Xr = {"B": B, "D": D}[X]
    t.step("g.join", [A, C], "join the diagonal AC")
    s2 = t.step("I.16", [A, Xr, C, F], f"{X}C of the triangle A{X}C is produced to F, so the exterior angle ACF is greater than the interior opposite angle A{X}C")
    s3 = t.step("def.square", [t.g("h1")], f"A{X}C is an angle of the square, a right angle", result=eq([ang("A", X, "C")], ["R"]))
    s4 = t.step("ax.subst", [pick(s2, gt([ang("A", "C", "F")], [ang("A", X, "C")])), s3], "so the angle ACF is greater than a right angle")
    s5 = t.step("I.17", [A, C, F], "the angles ACF and AFC of the triangle ACF are together less than two right angles")
    s6 = t.step("ax.common", [A, F, C], "the angle AFC")
    s7 = t.step("ax.add_unequal", [s4, s6], "add the angle AFC to both: ACF and AFC together are greater than a right angle and AFC")
    s8 = t.step("ax.trans_unequal", [s5, s7], "so two right angles are greater than a right angle and the angle AFC")
    s9 = t.step("ax.cancel", [s8], "take a right angle from both: the angle AFC is less than a right angle")
    s10 = t.step("ax.trans_unequal", [s4, s9], "so the angle ACF, greater than a right angle, is greater than the angle AFC")
    t.step("I.19", [s10], "the greater angle has the greater side opposite it: AF is greater than AC")
    return g, [("angles", t)]


# ---------------------------------------------------------------- quad_bisectors_angle

def quad_angle_sum(t, A, B, C, D):
    """The four angles of the four-sided figure ABCD, with no re-entrant angle, together equal four right
    angles: the diameter AC cuts it into the triangles ABC and ACD, whose angles make up its four (I.32 on
    each). Euclid states this for no figure but the triangle (the corollaries printed after I.32 are
    Proclus's, added in Simson's edition: Heath on I.32), so it is proved where it is used."""
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    if not t.drawn(a, c):
        t.step("g.join", [A, C], f"join {a}{c}, cutting the figure into the triangles {a}{b}{c} and {a}{c}{d}")
    s1 = t.step("I.32.sum", [A, B, C], f"the three angles of the triangle {a}{b}{c} together equal two right angles")
    s2 = t.step("I.32.sum", [A, C, D], f"and those of the triangle {a}{c}{d}")
    s = t.step("ax.add", [s1, s2], f"add the equals: the six angles of the two triangles together equal four right angles",
               result=eq([ang(c, a, b), ang(a, b, c), ang(a, c, b), ang(d, a, c), ang(a, c, d), ang(a, d, c)], ["R"] * 4))
    wa = t.step("fig.ang_sum", [D, A, B, C], f"{a}{c} lies inside the angle {d}{a}{b}, so that angle is made up of {d}{a}{c} and {c}{a}{b}")
    wc = t.step("fig.ang_sum", [B, C, D, A], f"{c}{a} lies inside the angle {b}{c}{d}, so that angle is made up of {b}{c}{a} and {a}{c}{d}")
    s = t.step("ax.subst", [s, wa], f"put the angle {d}{a}{b} for {d}{a}{c} and {c}{a}{b} together", out=ang(d, a, c))
    return t.step("ax.subst", [s, wc], f"and the angle {b}{c}{d} for {b}{c}{a} and {a}{c}{d}: the four angles of {a}{b}{c}{d} together equal four right angles",
                  out=ang(b, c, a))


@solver("quad_bisectors_angle")
def quad_bisectors(params):
    m = {k: (params[k + "x"], params[k + "y"]) for k in "ABCD"}
    g = {k_: pt(k_, *v) for k_, v in m.items()}
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(goal=eq([ang("A", "O", "B"), ang("A", "O", "B")], [ang("B", "C", "D"), ang("C", "D", "A")]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    # the points naming the bisectors are taken away from where the bisectors
    # meet and from the figure (note 61 F3; trace review 7 S1)
    ka = P.WANT["c.I9"]([D.value, A.value, B.value], "K")[0]
    kb = P.WANT["c.I9"]([A.value, B.value, C.value], "L")[0]
    at = _line_meet(m["A"], ka, m["B"], kb)[0]
    # and off the arms of the angle it bisects, which the method reads it
    # against (note 63 H4)
    Pa = free_point(t, "c.I9", [D, A, B], "K", "bisect the angle DAB: AK is its bisector", avoid=[at],
                    avoid_lines=[(m["B"], kb), (m["A"], m["D"]), (m["A"], m["B"])])
    Pb = free_point(t, "c.I9", [A, B, C], "L", "bisect the angle ABC: BL is its bisector", avoid=[at],
                    avoid_lines=[(m["A"], ka), (m["B"], m["A"]), (m["B"], m["C"])])
    # where the bisectors meet, recognized before either is drawn (trace
    # review 6 S2)
    O = line_meet(t, A, Pa, B, Pb, "O")
    rec = next(st for st in reversed(t.steps) if st["rule"] == "rec.meets")
    t.case = rec["reason"].replace("the straight line AK meets BL ", "the bisectors meet ")
    t.steps[-1]["reason"] = "mark O where the two bisectors meet"
    On = "O"
    def on_bisector(V, X, Y, K, Kn, Vn, Xn, Yn, tool):
        f = pick(tool, eq([ang(Xn, Vn, Kn)], [ang(Kn, Vn, Yn)]))
        x1 = t.step("fig.same_angle", [K, V, X, O], f"O is on {Vn}{Kn}, so the angle {Xn}{Vn}O is the angle {Xn}{Vn}{Kn}")
        x2 = t.step("fig.same_angle", [K, V, Y, O], f"and the angle O{Vn}{Yn} is the angle {Kn}{Vn}{Yn}")
        f = t.step("ax.subst", [f, x1], f"put {Xn}{Vn}O for {Xn}{Vn}{Kn}", out=ang(Xn, Vn, Kn))
        return t.step("ax.subst", [f, x2], f"put O{Vn}{Yn} for {Kn}{Vn}{Yn}: the angles {Xn}{Vn}O and O{Vn}{Yn} are equal", out=ang(Kn, Vn, Yn))
    hA = on_bisector(A, D, B, Pa, "K", "A", "D", "B", Pa)
    hB = on_bisector(B, A, C, Pb, "L", "B", "A", "C", Pb)
    s1 = t.step("fig.ang_sum", [D, A, B, O], f"A{On} lies inside the angle DAB, so that angle is made up of DA{On} and {On}AB")
    s4 = t.step("ax.subst", [s1, hA], f"put {On}AB for its equal DA{On}: the angle DAB is twice the angle {On}AB", out=ang("D", "A", On))
    s5 = t.step("fig.ang_sum", [A, B, C, O], f"B{On} lies inside the angle ABC, so that angle is made up of AB{On} and {On}BC")
    s8 = t.step("ax.subst", [s5, hB], f"put AB{On} for its equal {On}BC: the angle ABC is twice the angle AB{On}", out=ang(On, "B", "C"))
    s9 = quad_angle_sum(t, A, B, C, D)
    s10 = t.step("ax.subst", [s9, s4], f"put twice {On}AB for the angle DAB")
    s11 = t.step("ax.subst", [s10, s8], f"put twice AB{On} for the angle ABC")
    s12 = t.step("I.32.sum", [O, A, B], f"the three angles of the triangle A{On}B together equal two right angles")
    s13 = t.step("ax.doubles", [s12], "doubling: twice these three angles equal four right angles")
    s14 = t.step("ax.trans", [s11, s13], "both equal four right angles")
    t.step("ax.cancel", [s14], f"take twice {On}AB and twice AB{On} from both: twice the angle A{On}B equals the angles BCD and CDA together")
    return g, [("angle_sums", t)]

# ---------------------------------------------------------------- driver

# ---------------------------------------------------------------- square_on_diagonal

def _right_isosceles_halves(t, O, Xr, Vr, X, V, eqOX_OV, right_XOV):
    """In the triangle XOV with OX = OV and the angle XOV right, each base angle
    taken twice makes a right angle. Returns (OVX twice = R, OXV twice = R)."""
    s1 = t.step("I.32.sum", [Xr, O, Vr], f"the three angles of the triangle {X}O{V} together equal two right angles")
    s2 = t.step("ax.subst", [s1, right_XOV], f"the angle {X}O{V} is a right angle", out=ang(X, "O", V))
    s3 = t.step("ax.cancel", [s2], f"take one right angle from both: the angles O{X}{V} and O{V}{X} together make one right angle")
    s4 = t.step("I.5", [eqOX_OV], f"O{X} equals O{V}, so the angles O{X}{V} and O{V}{X} at the base are equal")
    s5 = t.step("ax.subst", [s3, s4], f"put the angle O{V}{X} for its equal O{X}{V}", out=ang("O", X, V))
    s6 = t.step("ax.subst", [s3, s4], f"put the angle O{X}{V} for its equal O{V}{X}", out=ang("O", V, X))
    return s5, s6


@solver("square_on_diagonal")
def square_on_diagonal(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "AC"}
    g.update(segs("AC"))                  # "the given segment AC"
    g.update(goal=["sq", P.fig_name("sq", "ABCD")])
    return g, [(m, _square_on_diagonal(g, m)) for m in ("I.1_and_I.8", "I.11")]


def _square_on_diagonal(g, method):
    t, (A, C) = setup(g, "A", "C")
    O = t.tool("c.I10", [A, C], "O", "bisect AC at O")
    eAO = pick(O, eq([seg("A", "O")], [seg("O", "C")]))
    t.plan(["I.1_and_I.8", "I.11"], method,
           "I.1_and_I.8: an equilateral triangle on AC and the line from its vertex to O; I.11: the perpendicular to AC at O",
           {"I.1_and_I.8": "make the right angles at O from an equilateral triangle on AC",
            "I.11": "draw the perpendicular to AC at O"}[method])
    if method == "I.11":
        # F only names the perpendicular: it is taken away from B and D, which
        # the circle will mark on it (note 61 F3)
        o, a = t.coords["O"], t.coords["A"]
        f0 = P.WANT["c.I11"]([O.value, A.value, C.value], "F")[0]
        r = P.dist(o, a)
        marks = [P.add_at(o, P.sub(f0, o), r), P.add_at(o, P.sub(o, f0), r)]
        F = free_point(t, "c.I11", [O, A, C], "F", "at O draw OF at right angles to AC", avoid=marks, free="either side of AC: the same argument")
        t.step("g.join", [O, F], "draw OF")
        rAOF = pick(F, eq([ang("A", "O", "F")], ["R"]))
        u1 = t.step("I.13", [F, O, A, C], "FO stands on the straight line AC: the angles AOF and COF together equal two right angles")
        u2 = t.step("ax.subst", [u1, rAOF], "the angle AOF is a right angle", out=ang("A", "O", "F"))
        rCOF = t.step("ax.cancel", [u2], "take one right angle from both: the angle COF is a right angle")
        return _square_on_diagonal_rest(t, A, C, O, F, eAO, rAOF, rCOF)
    F = t.tool("c.I1", [A, C], "F", "on AC describe the equilateral triangle AFC", free="either side of AC: the same argument")
    t.step("g.join", [A, F], "draw its side AF")
    t.step("g.join", [C, F], "draw its side CF")
    t.step("g.join", [F, O], "join FO")
    s4 = t.step("ax.trans", [pick(F, eq([seg("A", "F")], [seg("A", "C")])), pick(F, eq([seg("C", "F")], [seg("A", "C")]))],
                "FA and FC both equal AC, so FA equals FC")
    s5 = t.step("ax.common", [F, O], "FO is common to the triangles AOF and COF")
    s6 = t.step("I.8", [eAO, s5, s4], "AO, OF equal CO, OF, and the bases FA, FC are equal: the angles AOF and COF are equal")
    s7 = t.step("def.right", [s6, A, O, C, F], "FO stands on AC making the adjacent angles equal, so each is a right angle")
    rAOF, rCOF = pick(s7, eq([ang("A", "O", "F")], ["R"])), pick(s7, eq([ang("C", "O", "F")], ["R"]))
    return _square_on_diagonal_rest(t, A, C, O, F, eAO, rAOF, rCOF)


def _square_on_diagonal_rest(t, A, C, O, F, eAO, rAOF, rCOF):
    circ = t.step("g.circle", [O, A], "with centre O and radius OA describe a circle")
    ray = t.produce(F, O, "produce FO beyond O")
    B = t.step("g.mark", [circ, ray, O, A, F, O], "mark B where the circle meets OF",
               result=pt("B", *P.add_at(t.coords["O"], P.sub(t.coords["F"], t.coords["O"]), P.dist(t.coords["O"], t.coords["A"]))))
    D = t.step("g.mark", [circ, ray, O, A, F, O], "mark D where the circle meets FO produced",
               result=pt("D", *P.add_at(t.coords["O"], P.sub(t.coords["O"], t.coords["F"]), P.dist(t.coords["O"], t.coords["A"]))))
    eB = t.step("def.circle", [circ, O, A, B], "OB is drawn from the centre to the circle, so it equals OA")
    eD = t.step("def.circle", [circ, O, A, D], "OD is drawn from the centre to the circle, so it equals OA")
    for a, b in ("AB", "BC", "CD", "DA"):
        t.step("g.join", [t.g(a) if a in "AC" else {"B": B, "D": D}[a], t.g(b) if b in "AC" else {"B": B, "D": D}[b]], f"join {a}{b}")
    eOB, eOD = eB, eD
    # the four angles at O
    a1 = t.step("fig.same_angle", [F, O, A, B], "B is on OF, so the angle AOB is the angle AOF")
    rAOB = t.step("ax.trans", [a1, rAOF], "so the angle AOB is a right angle")
    a2 = t.step("fig.same_angle", [F, O, C, B], "B is on OF, so the angle COB is the angle COF")
    rCOB = t.step("ax.trans", [a2, rCOF], "so the angle COB is a right angle")
    a3 = t.step("I.13", [C, O, B, D], "CO stands on the straight line BD: the angles COB and COD together equal two right angles")
    a4 = t.step("ax.subst", [a3, rCOB], "the angle COB is a right angle", out=ang("B", "O", "C"))
    rCOD = t.step("ax.cancel", [a4], "take one right angle from both: the angle COD is a right angle")
    a5 = t.step("I.13", [A, O, B, D], "AO stands on the straight line BD: the angles AOB and AOD together equal two right angles")
    a6 = t.step("ax.subst", [a5, rAOB], "the angle AOB is a right angle", out=ang("A", "O", "B"))
    rAOD = t.step("ax.cancel", [a6], "take one right angle from both: the angle AOD is a right angle")
    # the four sides
    eOB_OC = t.step("ax.trans", [eOB, eAO], "OB and OC both equal OA, so OB equals OC")
    eOD_OC = t.step("ax.trans", [eOD, eAO], "OD and OC both equal OA, so OD equals OC")
    eOB_OD = t.step("ax.trans", [eOB, eOD], "OB and OD both equal OA, so OB equals OD")
    cOB = t.step("ax.common", [O, B], "OB is common to the triangles AOB and COB")
    cOC = t.step("ax.common", [O, C], "OC is common to the triangles BOC and DOC")
    cOD = t.step("ax.common", [O, D], "OD is common to the triangles COD and AOD")
    q1 = t.step("ax.trans", [rAOB, rCOB], "both are right angles, so the angles AOB and COB are equal")
    q2 = t.step("ax.trans", [rCOB, rCOD], "both are right angles, so the angles BOC and DOC are equal")
    q3 = t.step("ax.trans", [rCOD, rAOD], "both are right angles, so the angles COD and AOD are equal")
    k1 = t.step("I.4", [eAO, cOB, q1], "AO, OB equal CO, OB and contain equal angles: AB equals CB")
    k2 = t.step("I.4", [eOB_OD, cOC, q2], "BO, OC equal DO, OC and contain equal angles: BC equals DC")
    k3 = t.step("I.4", [eAO, cOD, q3], "CO, OD equal AO, OD and contain equal angles: CD equals AD")
    # the four angles of ABCD
    eOA_OB = eOB
    h = {}
    for X, V, e, r in (("A", "B", eOB, rAOB), ("C", "B", eOB_OC, rCOB), ("C", "D", eOD_OC, rCOD), ("A", "D", eOD, rAOD)):
        h[(X, V)], h[(V, X)] = _right_isosceles_halves(t, O, t.g(X), {"B": B, "D": D}[V], X, V, e, r)
    pts = {"A": A, "B": B, "C": C, "D": D}
    rights = []
    for X, V, Y in (("D", "A", "B"), ("A", "B", "C"), ("B", "C", "D"), ("C", "D", "A")):
        w = t.step("fig.ang_sum", [pts[X], pts[V], pts[Y], O], f"O lies inside the angle {X}{V}{Y}, so that angle is made up of {X}{V}O and O{V}{Y}")
        s_ = t.step("ax.add", [h[(X, V)], h[(Y, V)]], f"twice O{V}{X} and twice O{V}{Y} together make two right angles", side=["R", "R"])
        hh = t.step("ax.halves", [s_], f"halving: the angles O{V}{X} and O{V}{Y} together make one right angle")
        rights.append(t.step("ax.subst", [w, hh], f"so the angle {X}{V}{Y} is a right angle"))
    t.step("def.square_from", [A, B, C, D, k1, k2, k3, *rights],
           "ABCD has its four sides equal and its four angles right angles, so it is a square on the diagonal AC")
    return t


# ---------------------------------------------------------------- isosceles_perpendiculars_sum

def _foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    k = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + k * d[0], a[1] + k * d[1])


@solver("isosceles_perpendiculars_sum")
def isosceles_perps(params):
    turn = params["turn_deg"]
    # at a base angle of 45° (snapped to, note 61 F4) the angle C is right, a
    # datum of the problem (F2); the foot of the perpendicular from A is then C
    # and keeps that one name (note 60; families.json construct G)
    right_C = params["base_angle_deg"] == 45
    Gn = "C" if right_C else "G"
    m0 = _iso_points(params)
    # a foot from D snapped onto C is C, named once (families.json one_name;
    # note 60 E2): the given right angle at it is then at C
    En = "C" if P.same_place(m0["E"], m0["C"]) else "E"
    Fn = "C" if P.same_place(m0["F"], m0["C"]) else "F"
    g = place([(k, m0[k]) for k in "ABCD"] + [(x, m0[x]) for x, n in (("E", En), ("F", Fn)) if n == x], turn)
    # a perpendicular the hypothesis lets fall is part of the given figure, and
    # so is the side it falls on, produced beyond C when the foot lies there
    beyond = lambda X, Y: math.dist(m0[X], m0[Y]) > math.dist(m0[X], m0["C"]) + 1e-9
    g.update(segs("AB", "A" + En if beyond("A", "E") else "CA", "B" + Fn if beyond("B", "F") else "BC", "D" + En, "D" + Fn))
    g.update(h1=eq([seg("C", "A")], [seg("C", "B")]), h2=eq([ang("D", En, "A")], ["R"]), h3=eq([ang("D", Fn, "B")], ["R"]),
             goal=eq([seg("A", Gn)], [seg("D", En), seg("D", Fn)]))
    if right_C:
        g.update(h4=eq([ang("A", "C", "B")], ["R"]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    Ee, F = t.g(En), t.g(Fn)
    on = t.step("rec.foot", [A, B, C] + ([t.g("h4")] if right_C else []), "",
                decision=(P.foot_options("B", "C"), "where the perpendicular from A on BC will fall: between B and C, at C, or on BC produced beyond C")).value
    t.steps[-1]["reason"] = {"between B and C": "the perpendicular from A falls between B and C",
                             "beyond C": "the perpendicular from A falls on BC produced beyond C",
                             "at C": "the angle ACB is given right, so the perpendicular from A on BC is the side AC itself"}[on]
    t.case = t.steps[-1]["reason"]
    if not right_C:
        G = t.tool("c.I12", [A, B, C], "G", "from A let fall AG perpendicular to BC",
                   free="either extremity of the base: from A to BC, or from B to AC")
        draw_line(t, B, C, t.coords["G"])
        H, pDH, _ = parallel_meet(t, D, B, C, A, G, "H", "sAG")
        rAGB = pick(G, eq([ang("A", "G", "B")], ["R"]))
    else:
        # DE and BC both stand at right angles on AC: they are parallel (I.28),
        # and E plays the part of H (trace review 7 S2)
        G, H, rAGB = C, Ee, t.g("h4")
        u1 = t.step("I.13", [D, Ee, A, C], "DE stands on the straight line AC: the angles DEA and DEC together equal two right angles")
        u2 = t.step("ax.subst", [u1, t.g("h2")], "the angle DEA is a right angle", out=ang("A", "E", "D"))
        rDEC = t.step("ax.cancel", [u2], "take one right angle from both: the angle DEC is a right angle")
        u4 = t.step("fig.same_angle", [A, C, B, Ee], "E is on CA, so the angle ECB is the angle ACB")
        rECB = t.step("ax.trans", [u4, t.g("h4")], "so the angle ECB is a right angle")
        u6 = t.step("ax.add", [rDEC, rECB], "the interior angles DEC and ECB together make two right angles", side=["R", "R"])
        pDH = t.step("I.28", [u6, Ee, D, C, B, Ee, C], "so DE is parallel to BC")
    Hn = H.value["pt"]
    # DE equals AH (I.26)
    if Hn == "H":
        x1 = t.step("I.29.ext", [pDH, H, D, C, B, H, G, A], f"A{Gn} falls on the parallels DH and BC: the exterior angle AHD equals the interior opposite angle H{Gn}B")
        x2 = t.step("fig.same_angle", [A, G, B, H], f"H is on {Gn}A, so the angle H{Gn}B is the angle A{Gn}B")
        x3 = t.step("ax.trans", [x1, x2], f"so the angle AHD equals the angle A{Gn}B")
        rAHD = t.step("ax.trans", [x3, rAGB], f"the angle A{Gn}B is right, so the angle AHD is right")
        e1 = t.step("ax.trans", [t.g("h2"), rAHD], f"both are right angles, so the angles D{En}A and AHD are equal")
    y1 = t.step("I.29.ext", [pDH, D, H, B, C, D, B, A], f"AB falls on the parallels D{Hn} and BC: the exterior angle AD{Hn} equals the interior opposite angle DBC")
    y2 = t.step("fig.same_angle", [A, B, C, D], "D is on BA, so the angle DBC is the angle ABC")
    y3 = t.step("I.5", [t.g("h1")], "CA equals CB, so the angles CAB and CBA at the base are equal")
    y4 = t.step("fig.same_angle", [B, A, C, D], "D is on AB, so the angle DAC is the angle BAC")
    y6 = t.step("ax.trans", [y1, y2], f"so the angle AD{Hn} equals the angle ABC")
    y7 = t.step("ax.trans", [y6, y3], "and so equals the angle CAB")
    e2 = y8 = t.step("ax.trans", [y7, y4], "and so equals the angle DAC")
    if En == "E":
        y5 = t.step("fig.same_angle", [C, A, D, Ee], "E is on AC, so the angle DAE is the angle DAC")
        e2 = t.step("ax.trans", [y8, y5], "and so equals the angle DAE")
    if Hn == "H":
        k1 = t.step("I.26", [e1, e2, t.step("ax.common", [A, D], f"AD is common to the triangles D{En}A and A{Hn}D"), D, Ee, A, A, H, D],
                    f"the triangles D{En}A and A{Hn}D have two angles equal and the side AD, opposite equal angles, common: D{En} equals A{Hn}")
        eDE_AH = pick(k1, eq([seg("D", En)], [seg("A", Hn)]))
    else:
        eDE_AH = t.step("I.6", [e2], "the angles ADE and DAE of the triangle ADE are equal, so the sides opposite them, AE and DE, are equal")
    # HG equals DF (I.34)
    z2 = t.step("fig.same_angle", [B, G, A, F], f"{Fn} is on {Gn}B, so the angle A{Gn}{Fn} is the angle A{Gn}B")
    rAGF = t.step("ax.trans", [z2, rAGB], f"so the angle A{Gn}{Fn} is a right angle")
    z5 = t.step("I.13", [D, F, G, B], f"D{Fn} stands on the straight line {Gn}B: the angles D{Fn}{Gn} and D{Fn}B together equal two right angles")
    z6 = t.step("ax.subst", [z5, t.g("h3")], f"the angle D{Fn}B is a right angle", out=ang("D", Fn, "B"))
    rDFG = t.step("ax.cancel", [z6], f"take one right angle from both: the angle D{Fn}{Gn} is a right angle")
    z8 = t.step("ax.add", [rAGF, rDFG], f"the interior angles A{Gn}{Fn} and {Gn}{Fn}D together make two right angles", side=["R", "R"])
    pAH_FD = t.step("I.28", [z8, H, A, F, D, G, F], f"so A{Gn} is parallel to {Fn}D")
    pg = t.step("def.parallelogram_from", [D, H, G, F, pDH, pAH_FD, B, C, A], f"D{Hn}{Gn}{Fn} has its opposite sides parallel, so it is a parallelogram")
    k2 = t.step("I.34", [pg], f"the opposite sides of the parallelogram D{Hn}{Gn}{Fn} are equal")
    eHG_DF = pick(k2, eq([seg(Gn, Hn)], [seg("D", Fn)]))
    w1 = t.step("fig.seg_sum", [A, H, G], f"{Hn} is on A{Gn}, so A{Gn} is made up of A{Hn} and {Hn}{Gn}")
    w2 = t.step("ax.subst", [w1, eDE_AH], f"put D{En} for its equal A{Hn}", out=seg("A", Hn))
    t.step("ax.subst", [w2, eHG_DF], f"put D{Fn} for its equal {Hn}{Gn}: A{Gn} equals D{En} and D{Fn} together", out=seg(Gn, Hn))
    return g, [("parallel_through_foot", t)]


# ---------------------------------------------------------------- trapezium_midline_halves

@solver("trapezium_midline_halves")
def trapezium_midline(params):
    ab, cd, h, sh, turn = params["AB"], params["CD"], params["height"], params["shift"], params["turn_deg"]
    g = place([("A", (0, 0)), ("B", (ab, 0)), ("C", (sh + cd, h)), ("D", (sh, h))], turn)
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=P.par("AB", "CD"), goal=eq([P.quad("A", "M", "N", "D")], [P.quad("M", "B", "C", "N")]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    M = t.tool("c.I10", [A, B], "M", "bisect AB at M")
    N = t.tool("c.I10", [D, C], "N", "bisect DC at N")
    t.step("g.join", [M, N], "join MN")
    t.step("g.join", [M, D], "join MD, a diagonal of AMND")
    t.step("g.join", [M, C], "join MC, a diagonal of MBCN")
    s1 = t.step("I.38", [pick(M, eq([seg("A", "M")], [seg("B", "M")])), t.g("h1"), A, M, M, B, D, C],
                "AM equals MB on the straight line AB, and D, C are on its parallel: the triangles AMD and MBC are equal")
    s2 = t.step("I.38", [pick(N, eq([seg("D", "N")], [seg("C", "N")])), t.g("h1"), D, N, N, C, M, M, A, B],
                "DN equals NC on the straight line DC, and M is on its parallel: the triangles DNM and NCM are equal")
    s3 = t.step("ax.add", [s1, s2], "add the equals: AMD and DNM together equal MBC and NCM together",
                side=[tri("A", "M", "D"), tri("D", "N", "M")])
    s4 = t.step("fig.area_split", [A, M, N, D, M, D], "MD divides AMND into the triangles AMD and MND")
    s5 = t.step("fig.area_split", [M, B, C, N, M, C], "MC divides MBCN into the triangles MBC and MCN")
    s6 = t.step("ax.subst", [s3, s4], "AMD and MND together make AMND")
    t.step("ax.subst", [s6, s5], "MBC and MCN together make MBCN: AMND equals MBCN")
    return g, [("equal_triangles", t)]


# ---------------------------------------------------------------- rectangle_point_squares

def _right_transfer(t, R, F, Y0, Z0, Y, Z, fact):
    """From the right angle Y0 F Z0 (fact), the right angle Y F Z, with Y on the
    straight line F Y0 and Z on the straight line F Z0: the same angle when the
    point is on the same ray (fig.same_angle), its adjacent angle otherwise (I.13)."""
    m = t.coords
    cy, cz = Y0, Z0
    for which in ("Y", "Z"):
        new, old, other = (Y, cy, cz) if which == "Y" else (Z, cz, cy)
        if new == old:
            continue
        if ray_side(t, R, F, old, new) == "same":
            x = t.step("fig.same_angle", [R[old], R[F], R[other], R[new]], f"{new} is on {F}{old}, so the angle {new}{F}{other} is the angle {old}{F}{other}")
            fact = t.step("ax.trans", [fact, x], f"so the angle {new}{F}{other} is a right angle")
        else:
            x = t.step("I.13", [R[other], R[F], R[old], R[new]], f"{other}{F} stands on the straight line {old}{new}: the angles {other}{F}{old} and {other}{F}{new} together equal two right angles")
            x = t.step("ax.subst", [x, fact], f"the angle {old}{F}{other} is a right angle", out=ang(old, F, other))
            fact = t.step("ax.cancel", [x], f"take one right angle from both: the angle {new}{F}{other} is a right angle")
        if which == "Y":
            cy = new
        else:
            cz = new
    return fact


class RectParts:
    """What the hypothesis of a rectangle gives, put on the trace when first needed.
    Two readings (DOMAIN.md, Readings): "right-angled parallelogram" (Book II
    Def. 1: a parallelogram with the angle DAB right; the other right angles by
    I.29) and the oblong (Book I Def.: all four angles right; the parallels by
    I.28)."""
    corners = {"A": ("D", "B"), "B": ("A", "C"), "C": ("B", "D"), "D": ("C", "A")}

    def __init__(self, t, R, reading):
        self.t, self.R, self.reading = t, R, reading
        self.right, self.pars, self.pg_ = {}, {}, None

    def right_at(self, X):
        t, R = self.t, self.R
        if X in self.right:
            return self.right[X]
        u, w = self.corners[X]
        if self.reading == "oblong" or X == "A":
            self.right[X] = t.g(f"h_{X}")
            return self.right[X]
        # a right-angled parallelogram: from the right angle at the neighbour, by I.29
        prev = {"B": "A", "D": "A", "C": "B"}[X]
        rp = self.right_at(prev)
        # the side prev-X falls on the two parallels through prev and X
        o_prev = [c for c in self.corners[prev] if c != X][0]
        o_X = [c for c in self.corners[X] if c != prev][0]
        par_ = self.par(prev + o_prev, X + o_X)
        y = t.step("I.29.int", [par_, R[prev], R[o_prev], R[X], R[o_X], R[prev], R[X]],
                   f"{prev}{X} falls on the parallels {prev}{o_prev} and {X}{o_X}: the interior angles {o_prev}{prev}{X} and {prev}{X}{o_X} together equal two right angles")
        y = t.step("ax.subst", [y, rp], f"the angle {o_prev}{prev}{X} is a right angle", out=ang(o_prev, prev, X))
        self.right[X] = t.step("ax.cancel", [y], f"take one right angle from both: the angle {prev}{X}{o_X} is a right angle")
        return self.right[X]

    def par(self, l1, l2):
        """AB parallel to DC, or AD parallel to BC (given as two sides through corners)."""
        t, R = self.t, self.R
        key = frozenset((frozenset(l1), frozenset(l2)))
        if key in self.pars:
            return self.pars[key]
        if self.reading == "parallelogram":
            f = P.par(l1, l2)
            self.pars[key] = t.step("def.parallelogram", [t.g("h1")], f"ABCD is a parallelogram: {l1} is parallel to {l2}", result=f)
            return self.pars[key]
        # the oblong: the interior angles at the ends of the side between them make two right angles
        a, b = l1[0], l2[0]               # the corners joined by a side, e.g. A and D for AB, DC
        x = t.step("ax.add", [self.right_at(a), self.right_at(b)], f"the angles at {a} and {b} together make two right angles",
                   side=["R", "R"])
        oa, ob = l1[1], l2[1]
        self.pars[key] = t.step("I.28", [x, R[a], R[oa], R[b], R[ob], R[a], R[b]],
                                f"the interior angles {oa}{a}{b} and {a}{b}{ob} together equal two right angles: {a}{oa} is parallel to {b}{ob}")
        return self.pars[key]

    def pg(self):
        t, R = self.t, self.R
        if self.reading == "parallelogram":
            return t.g("h1")
        if self.pg_ is None:
            self.pg_ = t.step("def.parallelogram_from", [R["A"], R["B"], R["C"], R["D"], self.par("AB", "DC"), self.par("AD", "BC")],
                              "ABCD has its opposite sides parallel, so it is a parallelogram")
        return self.pg_


@solver("rectangle_point_squares")
def rectangle_point(params):
    return _rectangle_point(params, "parallelogram")


@solver("rectangle_point_squares_oblong")
def rectangle_point_oblong(params):
    return _rectangle_point(params, "oblong")


def _rectangle_point(params, reading):
    w, h, turn, u, v = params["width"], params["height"], params["turn_deg"], params["u"], params["v"]
    g = place([("A", (0, 0)), ("B", (w, 0)), ("C", (w, h)), ("D", (0, h)), ("P", (u * w, v * h))], turn)
    g.update(segs("AB", "BC", "CD", "DA", "PA", "PB", "PC", "PD"))
    data = stated(g, params)
    if reading == "parallelogram":
        g.update(h1=["pg", P.fig_name("pg", "ABCD")], h_A=eq([ang("D", "A", "B")], ["R"]))
    else:
        g.update({f"h_{X}": eq([ang(u, X, w)], ["R"]) for X, (u, w) in RectParts.corners.items()})
    t, (A, B, C, D, Pp) = setup(g, "A", "B", "C", "D", "P")
    R = {"A": A, "B": B, "C": C, "D": D, "P": Pp}
    m = t.coords
    rp = RectParts(t, R, reading)
    lines = ["AB", "BC", "CD", "DA"]
    where = t.step("rec.on_line", [Pp] + [R[k] for l in lines for k in l] + [t.g(k) for k in data],
                   "see whether P lies on the straight line of a side",
                   decision=(lines + ["none"], "whether P lies on the straight line of a side, and which")).value
    on = lambda X, Y: where == X + Y
    # P on the straight line of a side XY (W, Z the other corners, XYZW in order)
    for X, Y, Z, W in (("A", "B", "C", "D"), ("B", "C", "D", "A"), ("C", "D", "A", "B"), ("D", "A", "B", "C")):
        if on(X, Y):
            rX = rp.right_at(X)
            rY = rp.right_at(Y)
            rX = _right_transfer(t, R, X, Y, W, "P", W, rX)
            rY = _right_transfer(t, R, Y, X, Z, "P", Z, rY)
            qW = t.step("I.47", [rX], f"PX{W} is right-angled at {X}: the square on P{W} equals the squares on {X}{W} and {X}P".replace("PX", "P" + X))
            qZ = t.step("I.47", [rY], f"the triangle P{Y}{Z} is right-angled at {Y}: the square on P{Z} equals the squares on {Y}{Z} and {Y}P")
            e = pick(t.step("I.34", [rp.pg()], "the opposite sides of the parallelogram ABCD are equal"), eq([seg(X, W)], [seg(Y, Z)]))
            sq_ = t.step("lem.sq_of_equal", [e], f"{X}{W} equals {Y}{Z}, so the squares on them are equal")
            qW = t.step("ax.subst", [qW, sq_], f"put the square on {Y}{Z} for its equal", out=P.sq(X, W))
            x = t.step("ax.add", [qZ, qW], f"add the square on P{X} and the square on {Y}{Z} to both",
                       side=[P.sq("P", X), P.sq(Y, Z), P.sq("P", Z)])
            t.step("ax.cancel", [x], f"take the square on {Y}{Z} from both: the squares on P{X} and P{Z} together equal the squares on P{Y} and P{W}")
            t.case = "P on the straight line of a side"
            return g, [("right_angled_triangles", t)]
    # P off every side: the parallel to AD through P meets AB at E and DC at G
    Ee, pPE, line = parallel_meet(t, Pp, A, D, A, B, "E", "sAB", then=[(D, C)],
                                  free="the parallel to either pair of sides: to AD (meeting AB and DC) or to AB (meeting AD and BC)")
    G, pPG, _ = parallel_meet(t, Pp, A, D, D, C, "G", "sCD", line=line)
    R.update(E=Ee, G=G)
    pAB_DC = rp.par("AB", "DC")
    pAD_BC = rp.par("AD", "BC")
    rA = rp.right_at("A")
    rD = rp.right_at("D")
    # the right angles at E
    x = _right_transfer(t, R, "A", "D", "B", "D", "E", rA)
    y = t.step("I.29.int", [pPE, A, D, Ee, G, A, Ee, Pp], "AE falls on the parallels AD and EG: the interior angles DAE and AEG together equal two right angles")
    y = t.step("ax.subst", [y, x], "the angle DAE is a right angle", out=ang("D", "A", "E"))
    rE = t.step("ax.cancel", [y], "take one right angle from both: the angle AEG is a right angle")
    rAEP = _right_transfer(t, R, "E", "A", "G", "A", "P", rE)
    rBEP = _right_transfer(t, R, "E", "A", "P", "B", "P", rAEP)
    # the right angles at G
    x = _right_transfer(t, R, "D", "C", "A", "G", "A", rD)
    y = t.step("I.29.int", [pPG, D, A, G, Ee, D, G, Pp], "DG falls on the parallels DA and GE: the interior angles ADG and DGE together equal two right angles")
    y = t.step("ax.subst", [y, x], "the angle ADG is a right angle", out=ang("A", "D", "G"))
    rG = t.step("ax.cancel", [y], "take one right angle from both: the angle DGE is a right angle")
    rDGP = _right_transfer(t, R, "G", "D", "E", "D", "P", rG)
    rCGP = _right_transfer(t, R, "G", "D", "P", "C", "P", rDGP)
    # AE equals DG and EB equals GC (I.34)
    pg1 = t.step("def.parallelogram_from", [A, Ee, G, D, pAB_DC, pPE, B, C, Pp], "AEGD has its opposite sides parallel, so it is a parallelogram")
    eA = pick(t.step("I.34", [pg1], "its opposite sides are equal"), eq([seg("A", "E")], [seg("D", "G")]))
    pEBC = t.step("I.30", i30(t, pPE, pAD_BC), "EG and BC are both parallel to AD, so EG is parallel to BC")
    pg2 = t.step("def.parallelogram_from", [Ee, B, C, G, pAB_DC, pEBC, A, D, Pp], "EBCG has its opposite sides parallel, so it is a parallelogram")
    eB = pick(t.step("I.34", [pg2], "its opposite sides are equal"), eq([seg("B", "E")], [seg("C", "G")]))
    # the four squares
    qA = t.step("I.47", [rAEP], "AEP is right-angled at E: the square on PA equals the squares on PE and EA")
    qB = t.step("I.47", [rBEP], "BEP is right-angled at E: the square on PB equals the squares on PE and EB")
    qC = t.step("I.47", [rCGP], "CGP is right-angled at G: the square on PC equals the squares on PG and GC")
    qD = t.step("I.47", [rDGP], "DGP is right-angled at G: the square on PD equals the squares on PG and GD")
    sA = t.step("lem.sq_of_equal", [eA], "AE equals DG, so the squares on them are equal")
    sB = t.step("lem.sq_of_equal", [eB], "EB equals GC, so the squares on them are equal")
    s1 = t.step("ax.add", [qA, qC], "add: the squares on PA and PC equal the squares on PE, EA, PG and GC", side=[P.sq("A", "P"), P.sq("C", "P")])
    s1 = t.step("ax.subst", [s1, sB], "put the square on EB for its equal, the square on GC", out=P.sq("C", "G"))
    s2 = t.step("ax.add", [qB, qD], "add: the squares on PB and PD equal the squares on PE, EB, PG and GD", side=[P.sq("B", "P"), P.sq("D", "P")])
    s2 = t.step("ax.subst", [s2, sA], "put the square on AE for its equal, the square on DG", out=P.sq("D", "G"))
    t.step("ax.trans", [s1, s2], "both equal the squares on PE, PG, AE and EB: the squares on PA and PC together equal the squares on PB and PD")
    t.case = "P off the straight lines of the sides"
    return g, [("right_angled_triangles", t)]


# ---------------------------------------------------------------- bisect_parallelogram_from_point

def _line_meet(p, q, a, b):
    """Where the straight line pq meets the straight line ab: (point, parameter along ab)."""
    u, w = (q[0] - p[0], q[1] - p[1]), (b[0] - a[0], b[1] - a[1])
    den = u[0] * w[1] - u[1] * w[0]
    if abs(den) < 1e-12:
        return None, None
    k = ((a[0] - p[0]) * w[1] - (a[1] - p[1]) * w[0]) / den
    pt_ = (p[0] + k * u[0], p[1] + k * u[1])
    s_ = ((pt_[0] - a[0]) * w[0] + (pt_[1] - a[1]) * w[1]) / (w[0] ** 2 + w[1] ** 2)
    return pt_, s_


@solver("bisect_parallelogram_from_point")
def bisect_parallelogram(params):
    ab, ad, th, turn, u, v = (params[k] for k in ("AB", "AD", "angle_A_deg", "turn_deg", "u", "v"))
    th = math.radians(th)
    B0, D0 = (ab, 0), (ad * math.cos(th), ad * math.sin(th))
    C0 = (B0[0] + D0[0], B0[1] + D0[1])
    E0 = (u * B0[0] + v * D0[0], u * B0[1] + v * D0[1])
    corners = [(0, 0), B0, C0, D0]
    vx = next((i for i, c in enumerate(corners) if (u, v) == _CORNERS["ABCD"[i]]), None)
    if vx is not None:
        # E is a vertex: that place has one name, E (families.json one_name;
        # note 60 E2), and the diagonal through it is the line (I.34)
        vn = ["E" if i == vx else x for i, x in enumerate("ABCD")]
        g = place(list(zip(vn, corners)), turn)
        g.update(segs(*(vn[i] + vn[(i + 1) % 4] for i in range(4))))
        g.update(h1=["pg", P.fig_name("pg", "".join(vn))])
        t = Trace(g)
        Z = vn[(vx + 2) % 4]
        # E is a vertex by the problem's letters (a stated datum, note 61 F2),
        # so the diagonal through it is the line: nothing is read off the
        # figure (trace review 8 M4)
        t.step("g.join", [t.g("E"), t.g(Z)], f"join the diagonal E{Z}, the straight line through E")
        k = t.step("I.34", [t.g("h1")], "the opposite sides and angles of the parallelogram are equal, and each diagonal bisects it")
        half = next(f for f in P.facts_of(k.value) if f[0] == "=" and all(x.startswith("t:") for sd in f[1:] for x in sd)
                    and all("E" in x and Z in x for sd in f[1:] for x in sd))
        t.step("g.state", [pick(k, half)], f"the diagonal E{Z}, the straight line through E, bisects the parallelogram")
        t.case = "E on a diagonal (a vertex)"
        return g, [("through_the_centre", t)]
    def build(first):
        g = place([("A", (0, 0)), ("B", B0), ("C", C0), ("D", D0), ("E", E0)], turn)
        g.update(segs("AB", "BC", "CD", "DA"))
        data = stated(g, params)
        m = {k: tuple(g[k]["at"]) for k in "ABCDE"}
        O0 = ((m["A"][0] + m["C"][0]) / 2, (m["A"][1] + m["C"][1]) / 2)
        _, s_ab = _line_meet(m["E"], O0, m["A"], m["B"])
        # the side through A that the line EO cuts, and its opposite through C
        P2, P4 = ("B", "D") if s_ab is not None and -1e-9 <= s_ab <= 1 + 1e-9 else ("D", "B")
        g.update(h1=["pg", P.fig_name("pg", "ABCD")])
        t, (A, B, C, D, Ee) = setup(g, "A", "B", "C", "D", "E")
        pts = {"A": A, "B": B, "C": C, "D": D}
        # E on a diagonal (the centre included): that diagonal is the line (I.34)
        dref = [t.g(k) for k in data]
        where = t.step("rec.on_line", [Ee, A, C, B, D] + [d for d in dref if "E" in d.value[1] and ({"A", "C"} <= set(d.value[1]) or {"B", "D"} <= set(d.value[1]))],
                       "see whether E lies on a diagonal",
                       decision=(["AC", "BD", "AC+BD", "none"], "whether E lies on a diagonal, and which")).value
        for X, Z in (("A", "C"), ("B", "D")):
            if X + Z in where.split("+"):
                t.step("g.join", [pts[X], pts[Z]], f"join the diagonal {X}{Z}, the straight line through E")
                k = t.step("I.34", [t.g("h1")], f"the opposite sides and angles of the parallelogram are equal, and each diagonal bisects it")
                half = next(f for f in P.facts_of(k.value) if f[0] == "=" and all(x.startswith("t:") for sd in f[1:] for x in sd)
                            and all(X in x and Z in x for sd in f[1:] for x in sd))
                t.step("g.state", [pick(k, half)], f"the diagonal {X}{Z}, the straight line through E, bisects the parallelogram")
                t.case = "E on a diagonal"
                return g, [("through_the_centre", t)]
        a_, b_, c_, d_ = first
        A, B, C, D = (pts[k] for k in (a_, b_, c_, d_))
        t.step("g.join", [A, C], f"join a diagonal, {a_}{c_}", free="either diagonal: AC or BD, the same argument with B, D for A, C")
        O = t.tool("c.I10", [A, C], "O", f"bisect the diagonal {a_}{c_} at O")
        eAO = pick(O, eq([seg(a_, "O")], [seg(c_, "O")]))
        secs = [a_ + "O" + b_, b_ + "O" + c_, c_ + "O" + d_, d_ + "O" + a_]
        sec = t.step("rec.sector", [O, Ee, A, B, C, D], "",
                     decision=(secs, f"which of the angles {', '.join(secs[:3])}, {secs[3]} the straight line OE falls in")).value
        # the side through the diagonal's first end that the line EO cuts, and
        # its opposite through the other end
        P2, P4 = (b_, d_) if sec in (secs[0], secs[2]) else (d_, b_)
        t.steps[-1]["reason"] = f"OE falls in the angle {sec}"
        # where the line EO meets each side, recognized before it is drawn (trace
        # review 6 S2): at E itself when E is on that side (note 60)
        X = line_meet(t, Ee, O, A, pts[P2], "X", data=dref)
        wX = next(st for st in reversed(t.steps) if st["rule"] == "rec.meets")["result"]
        Y = line_meet(t, Ee, O, C, pts[P4], "Y", data=dref)
        wY = next(st for st in reversed(t.steps) if st["rule"] == "rec.meets")["result"]
        x_, y_ = X.value["pt"], Y.value["pt"]
        pg = t.g("h1")
        pr = t.step("def.parallelogram", [pg], f"{a_}{P2} is parallel to {P4}{c_}, the opposite side", result=P.par(a_ + P2, c_ + P4))
        a1 = t.step("I.29.alt", [pr, X, pts[P2], pts[P4], Y, A, C], f"{a_}{c_} falls on the parallels {a_}{P2} and {c_}{P4}: the alternate angles {x_}{a_}{c_} and {a_}{c_}{y_} are equal")
        a2 = t.step("fig.same_angle", [C, A, X, O], f"O is on {a_}{c_}, so the angle {x_}{a_}O is the angle {x_}{a_}{c_}")
        a3 = t.step("fig.same_angle", [A, C, Y, O], f"O is on {c_}{a_}, so the angle {y_}{c_}O is the angle {y_}{c_}{a_}")
        a4 = t.step("ax.trans", [a2, a1], f"so the angle {x_}{a_}O equals the angle {a_}{c_}{y_}")
        eXAO = t.step("ax.trans", [a4, a3], f"and so equals the angle {y_}{c_}O")
        eAOX = t.step("I.15", [X, Y, A, C, O], f"{x_}{y_} and {a_}{c_} cut at O: the vertical angles {x_}O{a_} and {y_}O{c_} are equal")
        k1 = t.step("I.26", [eXAO, eAOX, eAO, A, O, X, C, O, Y], f"the triangles {a_}O{x_} and {c_}O{y_} have two angles equal and the side {a_}O, between them, equal to {c_}O: O{x_} equals O{y_}")
        k2 = t.step("I.4", [eAO, pick(k1, eq([seg("O", x_)], [seg("O", y_)])), eAOX], f"{a_}O, O{x_} equal {c_}O, O{y_} and contain equal angles: the triangles {a_}O{x_} and {c_}O{y_} are equal")
        tAOX = pick(k2, eq([tri(a_, "O", x_)], [tri(c_, "O", y_)]))
        halves = t.step("I.34", [pg], f"the diagonal {a_}{c_} bisects the parallelogram")
        d1 = pick(halves, eq([tri(a_, b_, c_)], [tri(a_, c_, d_)]))
        b1 = t.step("fig.area_split", [A, pts[P2], C, X, O], f"{x_}O cuts the triangle {a_}{P2}{c_} into {a_}{x_}O and {x_}{P2}{c_}O")
        b2 = t.step("fig.area_split", [X, pts[P2], C, Y, O, C], f"O{c_} cuts {x_}{P2}{c_}{y_} into {x_}{P2}{c_}O and O{c_}{y_}")
        b3 = t.step("ax.subst", [b2, tAOX], f"put {a_}O{x_} for its equal {c_}O{y_}", out=tri(c_, "O", y_))
        b4 = t.step("ax.subst", [b3, b1], f"{x_}{P2}{c_}O and {a_}O{x_} together make the triangle {a_}{P2}{c_}")
        c1 = t.step("fig.area_split", [C, pts[P4], A, Y, O], f"{y_}O cuts the triangle {c_}{P4}{a_} into {c_}{y_}O and {y_}{P4}{a_}O")
        c2 = t.step("fig.area_split", [Y, pts[P4], A, X, O, A], f"O{a_} cuts {y_}{P4}{a_}{x_} into {y_}{P4}{a_}O and O{a_}{x_}")
        c3 = t.step("ax.subst", [c2, tAOX], f"put {c_}O{y_} for its equal {a_}O{x_}", out=tri(a_, "O", x_))
        c4 = t.step("ax.subst", [c3, c1], f"{y_}{P4}{a_}O and {c_}O{y_} together make the triangle {c_}{P4}{a_}")
        e1 = t.step("ax.trans", [b4, d1], f"{x_}{P2}{c_}{y_} equals the triangle {a_}{P2}{c_}, which is half the parallelogram")
        t.step("ax.trans", [e1, c4], f"and {y_}{P4}{a_}{x_} equals the other half: the line {x_}{y_} divides the parallelogram into equal parts")
        t.case = f"E off the diagonals; EO meets {a_}{P2} {wX.split(', ')[0]}, {c_}{P4} {wY.split(', ')[0]}"
        return g, [("through_the_centre", t)]

    # either diagonal serves (a free choice, note 61 F3): the method takes AC,
    # or BD where a reading it makes with AC is within the margin, so that its
    # free choice removes its own failure (note 64 J6, note 65 K1)
    try:
        return build(("A", "B", "C", "D"))
    except ValueError:
        return build(("B", "C", "D", "A"))


# ---------------------------------------------------------------- parallels_equal_inclinations

@solver("parallels_equal_inclinations")
def parallels_inclinations(params):
    d, th = math.radians(params["dir_deg"]), math.radians(params["incline_deg"])
    A0 = (0.5, 0.5)
    C0 = (params["Cx"], params["Cy"])
    L = 0.25
    u = (math.cos(d), math.sin(d))
    w = (math.cos(d + th), math.sin(d + th))
    g = {"A": pt("A", *A0), "C": pt("C", *C0),
         "B": pt("B", A0[0] + L * u[0], A0[1] + L * u[1]), "D": pt("D", C0[0] + L * u[0], C0[1] + L * u[1]),
         "P": pt("P", A0[0] + L * w[0], A0[1] + L * w[1]), "Q": pt("Q", C0[0] + L * w[0], C0[1] + L * w[1])}
    g.update(segs("AB", "CD", "AP", "CQ"))
    g.update(h1=P.par("AB", "CD"), h2=eq([ang("B", "A", "P")], [ang("D", "C", "Q")]), goal=P.par("AP", "CQ"))
    # The argument is read from A's lines, unless C lies in the angle vertically
    # opposite BAP: then AC falls outside A's lines on both sides, and it is
    # read from C's lines, among which CA falls inside DCQ.
    t = Trace(g)
    where = t.step("rec.inside", [t.g("A"), t.g("B"), t.g("P"), t.g("C")], "",
                   decision=(["inside", "opposite", "outside"],
                             "whether C lies inside the angle BAP, inside the angle vertically opposite it, or neither"))
    first = ("A", "B", "P", "C", "D", "Q") if where.value != "opposite" else ("C", "D", "Q", "A", "B", "P")
    t.steps[-1]["reason"] = {"inside": "C lies inside the angle BAP",
                             "outside": "C lies outside the angle BAP and the angle opposite it",
                             "opposite": "C lies in the angle opposite BAP: read the figure from C's lines"}[where.value]
    a_, b_, p_, c_, d_, q_ = first
    A, B, Pp, C, D, Q = (t.g(x) for x in first)
    t.step("g.join", [A, C], f"join {a_}{c_}, which falls on both pairs of lines")
    s1 = t.step("I.29.int", [t.g("h1"), A, B, C, D, A, C],
                f"{a_}{c_} falls on the parallels {a_}{b_} and {c_}{d_}: the interior angles {b_}{a_}{c_} and {a_}{c_}{d_} together equal two right angles")
    hh = t.g("h2")
    mm = {k: tuple(g[k]["at"]) for k in "ABCDPQ"}
    mid = t.step("rec.between", [A, B, Pp, C], f"see which of {a_}{b_}, {a_}{p_} and {a_}{c_} lies between the other two",
                 decision=([a_ + b_, a_ + p_, a_ + c_], f"which of the three straight lines from {a_} lies inside the angle of the other two")).value
    if mid == a_ + p_:
        s2 = t.step("fig.ang_sum", [B, A, C, Pp], f"{a_}{p_} lies inside the angle {b_}{a_}{c_}, so that angle is made up of {b_}{a_}{p_} and {p_}{a_}{c_}")
        s3 = t.step("fig.ang_sum", [A, C, Q, D], f"{c_}{d_} lies inside the angle {a_}{c_}{q_}, so that angle is made up of {a_}{c_}{d_} and {d_}{c_}{q_}")
        s4 = t.step("ax.subst", [s1, s2], f"write the angle {b_}{a_}{c_} as its two parts", out=ang(b_, a_, c_))
        s5 = t.step("ax.subst", [s4, hh], f"put the angle {d_}{c_}{q_} for its equal {b_}{a_}{p_}", out=ang(b_, a_, p_))
        s6 = t.step("ax.subst", [s5, s3], f"{a_}{c_}{d_} and {d_}{c_}{q_} together make the angle {a_}{c_}{q_}", out=ang(a_, c_, d_))
        how = "joining_line_outside"
    elif mid == a_ + b_:
        s2 = t.step("fig.ang_sum", [Pp, A, C, B], f"{a_}{b_} lies inside the angle {p_}{a_}{c_}, so that angle is made up of {p_}{a_}{b_} and {b_}{a_}{c_}")
        s3 = t.step("fig.ang_sum", [A, C, D, Q], f"{c_}{q_} lies inside the angle {a_}{c_}{d_}, so that angle is made up of {a_}{c_}{q_} and {q_}{c_}{d_}")
        s4 = t.step("ax.subst", [s1, s3], f"write the angle {a_}{c_}{d_} as its two parts", out=ang(a_, c_, d_))
        s5 = t.step("ax.subst", [s4, hh], f"put the angle {b_}{a_}{p_} for its equal {d_}{c_}{q_}", out=ang(d_, c_, q_))
        s6 = t.step("ax.subst", [s5, s2], f"{p_}{a_}{b_} and {b_}{a_}{c_} together make the angle {p_}{a_}{c_}", out=ang(b_, a_, c_))
        how = "joining_line_beyond"
    else:
        # the joining line lies inside the angle BAP: produce it beyond C to E
        r = t.produce(A, C, f"produce {a_}{c_} beyond {c_}")
        k = max(0.15, t.scale) / math.dist(mm[a_], mm[c_])   # note 63 H4
        Ee = t.step("g.point", [r, A, C], f"take a point E on {a_}{c_} produced",
                    result=pt("E", mm[c_][0] + k * (mm[c_][0] - mm[a_][0]), mm[c_][1] + k * (mm[c_][1] - mm[a_][1])))
        s2 = t.step("fig.ang_sum", [B, A, Pp, C], f"{a_}{c_} lies inside the angle {b_}{a_}{p_}, so that angle is made up of {b_}{a_}{c_} and {c_}{a_}{p_}")
        s3 = t.step("I.13", [D, C, A, Ee], f"{c_}{d_} stands on the straight line {a_}E: the angles {d_}{c_}{a_} and {d_}{c_}E together equal two right angles")
        s4 = t.step("ax.trans", [s1, s3], f"both equal two right angles")
        s5 = t.step("ax.cancel", [s4], f"take the angle {a_}{c_}{d_} from both: the angle {b_}{a_}{c_} equals the angle {d_}{c_}E")
        s6 = t.step("fig.ang_sum", [D, C, Q, Ee], f"{c_}E lies inside the angle {d_}{c_}{q_}, so that angle is made up of {d_}{c_}E and E{c_}{q_}")
        s7 = t.step("ax.subst", [hh, s2], f"write the angle {b_}{a_}{p_} as its two parts", out=ang(b_, a_, p_))
        s8 = t.step("ax.subst", [s7, s6], f"write the angle {d_}{c_}{q_} as its two parts", out=ang(d_, c_, q_))
        s9 = t.step("ax.subst", [s8, s5], f"put the angle {b_}{a_}{c_} for its equal {d_}{c_}E", out=ang(d_, c_, "E"))
        s10 = t.step("ax.cancel", [s9], f"take the angle {b_}{a_}{c_} from both: the angle {c_}{a_}{p_} equals the angle E{c_}{q_}")
        s11 = t.step("I.13", [Q, C, A, Ee], f"{c_}{q_} stands on the straight line {a_}E: the angles {q_}{c_}{a_} and {q_}{c_}E together equal two right angles")
        s6 = t.step("ax.subst", [s11, s10], f"put the angle {c_}{a_}{p_} for its equal E{c_}{q_}", out=ang("E", c_, q_))
        how = "joining_line_inside"
    t.step("I.28", [s6, A, Pp, C, Q, A, C],
           f"the interior angles {p_}{a_}{c_} and {a_}{c_}{q_} on the same side of {a_}{c_} together equal two right angles: {a_}{p_} is parallel to {c_}{q_}")
    t.case = f"C {where.value}; {how}"
    return g, [("joining_line", t)]

# ---------------------------------------------------------------- isosceles_equal_to_triangle

@solver("isosceles_equal_to_triangle")
def isosceles_equal(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABC"}
    g.update(segs("AB", "BC", "CA"))
    m = {k: tuple(v["at"]) for k, v in g.items() if P.is_point(v)}
    scale = P.figure_scale(g)
    # the base is the method's free choice, and the apex E is not the item's
    # (every isosceles triangle of that area answers, note 65 K1): take the
    # first side whose apex falls apart from the opposite corner (note 64 J6)
    for b_, c_, a_ in (("B", "C", "A"), ("C", "A", "B"), ("A", "B", "C")):
        mid = tuple((m[b_][j] + m[c_][j]) / 2 for j in (0, 1))
        u = (m[c_][0] - m[b_][0], m[c_][1] - m[b_][1])
        f0 = (m[a_][0] + u[0], m[a_][1] + u[1])
        k0 = (mid[0] - u[1], mid[1] + u[0])
        hit = _line_meet(mid, k0, m[a_], f0)[0]
        if not P.within_margin(_gap_deg(math.dist(hit, m[a_]), scale)):
            break
    g.update(goal=[eq([seg(b_, "E")], [seg(c_, "E")]), eq([tri("A", "B", "C")], [tri(b_, c_, "E")])])
    t, (A, B, C) = setup(g, a_, b_, c_)
    m = t.coords
    D = t.tool("c.I10", [B, C], "D", f"bisect {b_}{c_} at D", free="any side as the base: BC, CA or AB, the same argument with the letters exchanged")
    # the points naming the two lines are taken away from where the lines will
    # meet (note 61 F3)
    f0 = P.WANT["c.I31.line"]([A.value, B.value, C.value], "F")[0]
    k0 = P.WANT["c.I11"]([D.value, B.value, C.value], "K")[0]
    F = free_point(t, "c.I31.line", [A, B, C], "F", f"through {a_} draw the straight line {a_}F parallel to {b_}{c_}", avoid=[hit], avoid_lines=[(m["D"], k0)])
    K = free_point(t, "c.I11", [D, B, C], "K", f"at D draw DK at right angles to {b_}{c_}", avoid=[hit], avoid_lines=[(m[a_], f0)])
    Ee = line_meet(t, D, K, A, F, "E", None)
    R_ = {b_: B, c_: C, "D": D, "K": K, "E": Ee}
    rBDE = _right_transfer(t, R_, "D", b_, "K", b_, "E", pick(K, eq([ang(b_, "D", "K")], ["R"])))
    t.step("g.join", [B, Ee], f"join E{b_}")
    t.step("g.join", [C, Ee], f"join E{c_}")
    rB = rBDE
    s1 = t.step("I.13", [Ee, D, B, C], f"ED stands on {b_}{c_}: the angles ED{b_} and ED{c_} together equal two right angles")
    s2 = t.step("ax.subst", [s1, rB], f"the angle ED{b_} is a right angle", out=ang(b_, "D", "E"))
    rC = t.step("ax.cancel", [s2], f"take one right angle from both: the angle ED{c_} is a right angle")
    s4 = t.step("ax.trans", [rB, rC], f"both are right angles, so the angles ED{b_} and ED{c_} are equal")
    s5 = t.step("ax.common", [Ee, D], f"ED is common to the triangles ED{b_} and ED{c_}")
    k1 = t.step("I.4", [pick(D, eq([seg(b_, "D")], [seg(c_, "D")])), s5, s4], f"{b_}D, DE equal {c_}D, DE and contain equal angles: E{b_} equals E{c_}")
    k2 = t.step("I.37", [pick(F, P.par(a_ + "F", b_ + c_)), B, C, A, Ee, F],
                f"the triangles {a_}{b_}{c_} and E{b_}{c_} are on the same base {b_}{c_} and between the same parallels {b_}{c_} and {a_}F: they are equal")
    t.step("g.state", [pick(k1, eq([seg(b_, "E")], [seg(c_, "E")])), k2],
           f"so E{b_}{c_} is an isosceles triangle, E{b_} equal to E{c_}, and it is equal to the given triangle ABC")
    if b_ != "B":
        t.case = f"on the base {b_}{c_}"
    return g, [("same_base_same_parallels", t)]


# ---------------------------------------------------------------- equiangular_is_equilateral

def _after_I6(t, hyp, V, W, U, reason_pair):
    """The angles at W and U of the triangle VWU are equal (hyp: WVU... given as
    the angle VWU equal to the angle VUW). After the manner of I.6: suppose VW
    greater than VU, and then VU greater than VW; each leads to the less equal to
    the greater. Returns the step stating VW equals VU."""
    out = []
    for big, small in ((W, U), (U, W)):
        # the supposed figure: the same lettering, the side V-big drawn longer
        fig = {V: pt(V, 0.5, 0.85), big: pt(big, 0.1, 0.15), small: pt(small, 0.75, 0.3)}
        sup = gt([seg(V, big)], [seg(V, small)])

        def argue(sub, s_, args, big=big, small=small):
            Vp, Bp, Sp = sub.g(V), sub.g(big), sub.g(small)
            D = sub.tool("c.I3.on", [Vp, Bp, Sp, Vp, s_], "D", f"from {big}{V}, the greater, cut off {big}D equal to {small}{V}, the less")
            sub.step("g.join", [D, Sp], f"join D{small}")
            a1 = sub.step("fig.same_angle", [Vp, Bp, Sp, D], f"D is on {big}{V}, so the angle D{big}{small} is the angle {V}{big}{small}")
            a2 = sub.step("ax.trans", [a1, args[0]], f"and so equals the angle {V}{small}{big}")
            c1 = sub.step("ax.common", [Bp, Sp], f"{big}{small} is common to the triangles D{big}{small} and {V}{small}{big}")
            k = sub.step("I.4", [pick(D, eq([seg(big, "D")], [seg(small, V)])), c1, a2],
                         f"D{big}, {big}{small} equal {V}{small}, {small}{big} and contain equal angles: the triangle D{big}{small} equals the triangle {V}{small}{big}")
            w = sub.step("fig.area_split_tri", [Sp, Vp, Bp, D], f"D is on {V}{big}: the triangle {V}{big}{small} is made up of {small}{V}D and {small}D{big}")
            w2 = sub.step("ax.whole_part_sum", [w], f"the whole triangle {V}{big}{small} is greater than its part D{big}{small}")
            sub.step("ax.absurd", [pick(k, eq([tri("D", big, small)], [tri(V, small, big)])), pick(w2, gt([tri(V, big, small)], [tri(small, "D", big)]))],
                     "the less equal to the greater, which is impossible")
        out.append(t.suppose(sup, fig, [hyp], f"suppose {V}{big} greater than {V}{small}", argue))
    return t.step("ax.trichotomy", out, f"{V}{W} is neither greater nor less than {V}{U}: they are equal ({reason_pair})")


@solver("equiangular_is_equilateral")
def equiangular(params):
    sd, turn = params["side"], params["turn_deg"]
    g = place([("A", (0, sd * math.sqrt(3) / 2)), ("B", (-sd / 2, 0)), ("C", (sd / 2, 0))], turn)
    g.update(segs("AB", "BC", "CA"))
    g.update(h1=eq([ang("A", "B", "C")], [ang("A", "C", "B")]), h2=eq([ang("B", "A", "C")], [ang("A", "C", "B")]),
             goal=[eq([seg("A", "B")], [seg("A", "C")]), eq([seg("A", "B")], [seg("B", "C")])])
    t = Trace(g)
    e1 = _after_I6(t, t.g("h1"), "A", "B", "C", "the angles at B and C are equal")
    e2 = _after_I6(t, t.g("h2"), "B", "A", "C", "the angles at A and C are equal")
    t.step("g.state", [e1, e2], "AB equals AC and BA equals BC: the triangle is equilateral")
    return g, [("after_I6", t)]


# ---------------------------------------------------------------- square_midpoint_squares

@solver("square_midpoint_squares")
def square_midpoints(params):
    s = params["side"]
    A0, B0, C0, D0 = (0, 0), (s, 0), (s, s), (0, s)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    g = place([("A", A0), ("B", B0), ("C", C0), ("D", D0), ("E", mid(A0, B0)), ("F", mid(B0, C0)),
               ("G", mid(C0, D0)), ("H", mid(D0, A0))], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE"))
    g.update(h1=["sq", P.fig_name("sq", "ABCD")],
             h2=eq([seg("A", "E")], [seg("E", "B")]), h3=eq([seg("B", "F")], [seg("F", "C")]),
             h4=eq([seg("C", "G")], [seg("G", "D")]), h5=eq([seg("D", "H")], [seg("H", "A")]),
             goal=eq([P.sq("E", "F"), P.sq("F", "G"), P.sq("G", "H"), P.sq("H", "E")],
                     [P.quad("A", "B", "C", "D"), P.quad("A", "B", "C", "D")]))
    return g, [(m, _square_midpoints(g, m)) for m in SMS_METHODS]


SMS_METHODS = ["four_squares", "inner_square"]


def _square_midpoints(g, method):
    t, (A, B, C, D, Ee, F, G, H) = setup(g, *"ABCDEFGH")
    sqr = t.g("h1")
    sAE = [seg("A", "E")]
    # the halves of the sides are all equal
    def halves(X, M, Y, h, out, reason):
        w = t.step("fig.seg_sum", [X, M, Y], f"{reason} lies on the side, so the side is made up of its two parts")
        return t.step("ax.subst", [w, h], "the two parts are equal", out=out)
    hAB = halves(A, Ee, B, t.g("h2"), seg("B", "E"), "E")
    hBC = halves(B, F, C, t.g("h3"), seg("C", "F"), "F")
    hDC = halves(D, G, C, t.g("h4"), seg("C", "G"), "G")
    hAD = halves(A, H, D, t.g("h5"), seg("D", "H"), "H")
    sAB_CD = t.step("def.square", [sqr], "the sides of a square are equal: AB equals CD", result=eq([seg("A", "B")], [seg("C", "D")]))
    sAB_AD = t.step("def.square", [sqr], "AB equals AD", result=eq([seg("A", "B")], [seg("A", "D")]))
    sAD_BC = t.step("def.square", [sqr], "AD equals BC", result=eq([seg("A", "D")], [seg("B", "C")]))
    def equal_halves(h1, sides, h2, reason):
        x = t.step("ax.trans", [h1, sides], "equal sides")
        x = t.step("ax.trans", [x, h2], "so twice the one half equals twice the other")
        return t.step("ax.halves", [x], reason)
    eAE_DG = equal_halves(hAB, sAB_CD, hDC, "halves of equals are equal: AE equals DG")
    eAE_AH = equal_halves(hAB, sAB_AD, hAD, "halves of equals are equal: AE equals AH")
    eAH_BF = equal_halves(hAD, sAD_BC, hBC, "halves of equals are equal: AH equals BF")
    # the lines through the midpoints
    # the opposite sides of the square are parallel (I.28 twice)
    rA = t.step("def.square", [sqr], "a square has all its angles right angles: DAB is right", result=eq([ang("D", "A", "B")], ["R"]))
    rB = t.step("def.square", [sqr], "ABC is right", result=eq([ang("A", "B", "C")], ["R"]))
    rC = t.step("def.square", [sqr], "BCD is right", result=eq([ang("B", "C", "D")], ["R"]))
    x = t.step("ax.add", [rA, rB], "so the angles DAB and ABC together make two right angles",
               result=eq(["R", "R"], [ang("A", "B", "C"), ang("B", "A", "D")]))
    pAD_BC = t.step("I.28", [x, A, D, B, C, A, B], "AB falls on AD and BC making the interior angles on one side equal to two right angles, so AD is parallel to BC")
    x = t.step("ax.add", [rB, rC], "the angles ABC and BCD together make two right angles", side=["R", "R"])
    pAB_CD = t.step("I.28", [x, B, A, C, D, B, C], "BC falls on BA and CD making the interior angles on one side equal to two right angles, so AB is parallel to DC")
    jEG = t.step("g.join", [Ee, G], "join EG")
    jHF = t.step("g.join", [H, F], "join HF")
    k1 = t.step("I.33", [eAE_DG, pAB_CD, A, Ee, D, G, B, C], "AE and DG are equal and parallel, so AD and EG, which join their ends, are equal and parallel")
    pAD_EG = pick(k1, P.par("AD", "EG"))
    k2 = t.step("I.33", [eAH_BF, pAD_BC, A, H, B, F, D, C], "AH and BF are equal and parallel, so AB and HF, which join their ends, are equal and parallel")
    pAB_HF = pick(k2, P.par("AB", "HF"))
    pEG_BC = t.step("I.30", i30(t, pAD_EG, pAD_BC), "EG and BC are both parallel to AD, so EG is parallel to BC")
    pHF_DC = t.step("I.30", i30(t, pAB_HF, pAB_CD), "HF and DC are both parallel to AB, so HF is parallel to DC")
    O = t.step("g.mark", [jEG, jHF, Ee, G, H, F], "mark O where EG and HF cross", result=pt("O", *_meet(t, "E", "G", "H", "F")))
    # the four parallelograms
    pg1 = t.step("def.parallelogram_from", [A, Ee, O, H, pAB_HF, pAD_EG, B, F, D, G], "AEOH has its opposite sides parallel, so it is a parallelogram")
    pg2 = t.step("def.parallelogram_from", [Ee, B, F, O, pAB_HF, pEG_BC, A, H, G, C], "EBFO has its opposite sides parallel, so it is a parallelogram")
    pg3 = t.step("def.parallelogram_from", [O, F, C, G, pHF_DC, pEG_BC, H, D, Ee, B], "OFCG has its opposite sides parallel, so it is a parallelogram")
    pg4 = t.step("def.parallelogram_from", [H, O, G, D, pHF_DC, pAD_EG, F, C, Ee, A], "HOGD has its opposite sides parallel, so it is a parallelogram")
    # the methods part here (note 54 C4; trace review 5 M1)
    t.plan(SMS_METHODS, method,
           "four_squares: each square on a side of EFGH is, by I.47 at a corner of ABCD, twice the square on half a side, and ABCD is four such squares; "
           "inner_square: EFGH is itself a square, so the four squares on its sides are four times EFGH, and EFGH is half of ABCD",
           {"four_squares": "find each square by I.47 at a corner of the square ABCD",
            "inner_square": "show that EFGH is a square and compare it with ABCD"}[method])
    if method == "inner_square":
        return _inner_square(t, locals())
    # AEOH is the square on AE
    o34 = t.step("I.34", [pg1], "the opposite sides and angles of the parallelogram AEOH are equal")
    x = t.step("fig.same_angle", [B, A, D, Ee], "E is on AB, so the angle DAE is the angle DAB")
    x = t.step("ax.trans", [rA, x], "so the angle DAE is a right angle")
    y = t.step("fig.same_angle", [D, A, Ee, H], "H is on AD, so the angle HAE is the angle DAE")
    rHAE = t.step("ax.trans", [x, y], "so the angle HAE is a right angle")
    x = t.step("I.29.int", [pAD_EG, D, H, G, O, A, Ee], "AE falls on the parallels AD and EG: the interior angles HAE and AEO together equal two right angles")
    x = t.step("ax.subst", [x, rHAE], "the angle HAE is a right angle", out=ang("H", "A", "E"))
    rAEO = t.step("ax.cancel", [x], "take one right angle from both: the angle AEO is a right angle")
    rOHA = t.step("ax.trans", [rAEO, pick(o34, eq([ang("A", "E", "O")], [ang("O", "H", "A")]))], "the opposite angle OHA equals it, so it is a right angle")
    rEOH = t.step("ax.trans", [rHAE, pick(o34, eq([ang("H", "A", "E")], [ang("E", "O", "H")]))], "the opposite angle EOH equals HAE, so it is a right angle")
    sq1 = t.step("def.square_from", [A, Ee, O, H, pick(o34, eq([seg("A", "E")], [seg("O", "H")])),
                                     pick(o34, eq([seg("A", "H")], [seg("E", "O")])), eAE_AH, rHAE, rAEO, rEOH, rOHA],
                 "AEOH has its four sides equal and its four angles right angles: it is a square")
    fAE = t.step("lem.square_figure", [sq1, A, Ee], "so the figure AEOH is the square on AE")
    # the four parallelograms are equal
    q12 = t.step("I.36", i36(t, [t.g("h2"), pAB_HF, pg1, pg2, A, Ee, O, H, Ee, B, F, O]), "AEOH and EBFO stand on the equal bases AE, EB between the parallels AB, HF: they are equal")
    q23 = t.step("I.36", i36(t, [t.g("h3"), pEG_BC, pg2, pg3, B, F, O, Ee, F, C, G, O]), "EBFO and OFCG stand on the equal bases BF, FC between the parallels BC, EG: they are equal")
    q14 = t.step("I.36", i36(t, [t.g("h5"), pAD_EG, pg1, pg4, H, A, Ee, O, D, H, O, G]), "AEOH and HOGD stand on the equal bases HA, DH between the parallels AD, EG: they are equal")
    q13 = t.step("ax.trans", [q12, q23], "both equal EBFO, so OFCG equals AEOH")
    # the square ABCD is the four parallelograms
    a1 = t.step("fig.area_split", [A, B, C, D, Ee, G], "EG divides ABCD into EBCG and GDAE")
    a2 = t.step("fig.area_split", [Ee, B, C, G, F, O], "OF divides EBCG into EBFO and OFCG")
    a3 = t.step("fig.area_split", [G, D, A, Ee, H, O], "OH divides GDAE into HOGD and AEOH")
    x = t.step("ax.subst", [a1, a2], "put EBFO and OFCG for EBCG", out=P.quad("E", "B", "C", "G"))
    x = t.step("ax.subst", [x, a3], "put HOGD and AEOH for GDAE", out=P.quad("G", "D", "A", "E"))
    x = t.step("ax.subst", [x, q12], "put AEOH for its equal EBFO", out=P.quad("E", "B", "F", "O"))
    x = t.step("ax.subst", [x, q13], "put AEOH for its equal OFCG", out=P.quad("O", "F", "C", "G"))
    x = t.step("ax.subst", [x, q14], "put AEOH for its equal HOGD", out=P.quad("H", "O", "G", "D"))
    for _ in range(4):
        x = t.step("ax.subst", [x, fAE], "put the square on AE for its equal AEOH", out=P.quad("A", "E", "O", "H"))
    whole = t.step("ax.doubles", [x], "twice the square ABCD is eight times the square on AE")
    # each square on a side of EFGH is twice the square on AE
    eq_AE = {}
    eq_AE["AH"] = eAE_AH
    eq_AE["BE"] = t.g("h2")
    eq_AE["BF"] = t.step("ax.trans", [eAE_AH, eAH_BF], "BF equals AH, which equals AE")
    eq_AE["CF"] = t.step("ax.trans", [eq_AE["BF"], t.g("h3")], "FC equals BF, which equals AE")
    eq_AE["DG"] = eAE_DG
    eq_AE["CG"] = t.step("ax.trans", [eAE_DG, t.g("h4")], "CG equals GD, which equals AE")
    eq_AE["DH"] = t.step("ax.trans", [eAE_AH, t.g("h5")], "DH equals HA, which equals AE")
    sqs = {k: t.step("lem.sq_of_equal", [v], f"{k[0]}{k[1]} equals AE, so the squares on them are equal") for k, v in eq_AE.items()}
    def corner(V, X, Y, right, a, b):
        """At the corner V, with X on one side and Y on the other, the angle XVY being right."""
        q = t.step("I.47", [right], f"{X}{V}{Y} is right-angled at {V}: the square on {X}{Y} equals the squares on {V}{X} and {V}{Y}")
        for k in (a, b):
            if k is None:
                continue
            q = t.step("ax.subst", [q, sqs[k]], "put the square on AE for its equal", out=P.sq(*k))
        return q
    def right_at(X0, V, Y0, X, Y, r):
        x = t.step("fig.same_angle", [t.g(X0), t.g(V), t.g(Y0), t.g(X)], f"{X} is on {V}{X0}, so the angle {X}{V}{Y0} is the angle {X0}{V}{Y0}")
        r = t.step("ax.trans", [r, x], f"so the angle {X}{V}{Y0} is a right angle")
        x = t.step("fig.same_angle", [t.g(Y0), t.g(V), t.g(X), t.g(Y)], f"{Y} is on {V}{Y0}, so the angle {X}{V}{Y} is the angle {X}{V}{Y0}")
        return t.step("ax.trans", [r, x], f"so the angle {X}{V}{Y} is a right angle")
    cB = corner("B", "E", "F", right_at("A", "B", "C", "E", "F", rB), "BE", "BF")
    cC = corner("C", "F", "G", right_at("B", "C", "D", "F", "G", rC), "CF", "CG")
    cD = corner("D", "G", "H", right_at("C", "D", "A", "G", "H", t.step("def.square", [sqr], "the angle CDA of the square is right", result=eq([ang("C", "D", "A")], ["R"]))), "DG", "DH")
    cA = corner("A", "H", "E", rHAE, "AH", None)
    x = t.step("ax.add", [cB, cC], "add: the squares on EF and FG", side=[P.sq("E", "F"), P.sq("F", "G")])
    x = t.step("ax.add", [x, cD], "add the square on GH", side=[P.sq("E", "F"), P.sq("F", "G"), P.sq("G", "H")])
    x = t.step("ax.add", [x, cA], "add the square on HE: the four squares are eight times the square on AE",
               side=[P.sq("E", "F"), P.sq("F", "G"), P.sq("G", "H"), P.sq("H", "E")])
    t.step("ax.trans", [x, whole], "both are eight times the square on AE: the squares on EF, FG, GH, HE together are twice the square ABCD")
    return t




def _inner_square(t, v):
    """square_midpoint_squares by EFGH as a square (trace review 4 S5)."""
    A, B, C, D, Ee, F, G, H = (v[k] for k in ("A", "B", "C", "D", "Ee", "F", "G", "H"))
    sqr, rA, rB, rC = v["sqr"], v["rA"], v["rB"], v["rC"]
    eAE_AH, eAE_DG, eAH_BF = v["eAE_AH"], v["eAE_DG"], v["eAH_BF"]
    pg = [v["pg1"], v["pg2"], v["pg3"], v["pg4"]]
    R = {k: t.g(k) for k in "ABCDEFGH"}
    R["O"] = v["O"]
    # every half side equals AE
    eq_AE = {"AH": eAE_AH, "BE": t.g("h2"), "DG": eAE_DG}
    eq_AE["BF"] = t.step("ax.trans", [eAE_AH, eAH_BF], "BF equals AH, which equals AE")
    eq_AE["CF"] = t.step("ax.trans", [eq_AE["BF"], t.g("h3")], "FC equals BF, which equals AE")
    eq_AE["CG"] = t.step("ax.trans", [eAE_DG, t.g("h4")], "CG equals GD, which equals AE")
    eq_AE["DH"] = t.step("ax.trans", [eAE_AH, t.g("h5")], "DH equals HA, which equals AE")

    def both(x, y):
        """The two half sides x, y are equal: both equal AE."""
        x, y = "".join(sorted(x)), "".join(sorted(y))
        if x == "AE":
            return eq_AE[y]
        if y == "AE":
            return eq_AE[x]
        return t.step("ax.trans", [eq_AE[x], eq_AE[y]], f"{x} and {y} both equal AE, so they are equal")

    def right_at(X0, V, Y0, X, Y, r):
        x = t.step("fig.same_angle", [R[X0], R[V], R[Y0], R[X]], f"{X} is on {V}{X0}, so the angle {X}{V}{Y0} is the angle {X0}{V}{Y0}")
        r = t.step("ax.trans", [r, x], f"so the angle {X}{V}{Y0} is a right angle")
        x = t.step("fig.same_angle", [R[Y0], R[V], R[X], R[Y]], f"{Y} is on {V}{Y0}, so the angle {X}{V}{Y} is the angle {X}{V}{Y0}")
        return t.step("ax.trans", [r, x], f"so the angle {X}{V}{Y} is a right angle")
    rD = t.step("def.square", [sqr], "the angle CDA of the square is right", result=eq([ang("C", "D", "A")], ["R"]))
    # the right angles at the corners, each between two half sides
    corner = {"A": (right_at("D", "A", "B", "H", "E", rA), "H", "E"),
              "B": (right_at("A", "B", "C", "E", "F", rB), "E", "F"),
              "C": (right_at("B", "C", "D", "F", "G", rC), "F", "G"),
              "D": (right_at("C", "D", "A", "G", "H", rD), "G", "H")}
    # the sides of EFGH are equal (I.4 on the corner triangles)
    def side_eq(V, W):
        (rv, x1, y1), (rw, x2, y2) = corner[V], corner[W]
        e1 = both(V + x1, W + x2)
        e2 = both(V + y1, W + y2)
        ea = t.step("ax.trans", [rv, rw], f"the angles at {V} and {W} are both right, so they are equal")
        k = t.step("I.4", [e1, e2, ea], f"the triangles {x1}{V}{y1} and {x2}{W}{y2} have two sides equal to two sides and the right angles between them equal: so {x1}{y1} equals {x2}{y2}")
        return pick(k, eq([seg(x1, y1)], [seg(x2, y2)]))
    eEF_FG = side_eq("B", "C")
    eFG_GH = side_eq("C", "D")
    eGH_HE = side_eq("D", "A")
    # each angle at the foot of a corner triangle is half a right angle
    def half_right(V, X, Y):
        """In the corner triangle XVY (right at V, VX = VY): the angles VXY and VYX
        are each half a right angle. Returns the two facts 'twice the angle is right'."""
        r = corner[V][0]
        e = both(V + X, V + Y)
        b = t.step("I.5", [e], f"{V}{X} equals {V}{Y}, so the angles {V}{X}{Y} and {V}{Y}{X} at the base are equal")
        s = t.step("I.32.sum", [R[V], R[X], R[Y]], f"the three angles of the triangle {V}{X}{Y} together equal two right angles")
        s = t.step("ax.subst", [s, r], f"the angle at {V} is a right angle", out=ang(X, V, Y))
        s = t.step("ax.cancel", [s], "take one right angle from both: the angles at the base together equal one right angle")
        hx = t.step("ax.subst", [s, b], f"put the angle {V}{X}{Y} for its equal {V}{Y}{X}", out=ang(V, Y, X))
        hy = t.step("ax.subst", [s, b], f"put the angle {V}{Y}{X} for its equal {V}{X}{Y}", out=ang(V, X, Y))
        return {X: hx, Y: hy}
    halves_ = {V: half_right(V, *corner[V][1:]) for V in "ABCD"}
    # the angles of EFGH are right: at each, the two half right angles beside it
    # make one right angle, and the three angles on the side make two
    def inner_right(M, V1, P1, V2, P2, X, Y):
        """At M on the side X..Y of ABCD (V1 the corner on X's side, V2 on Y's):
        the angle P1 M P2 of EFGH is right."""
        a = t.step("ax.add", [halves_[V1][M], halves_[V2][M]], f"add: the angles {V1}{M}{P1} and {V2}{M}{P2}, each taken twice, make two right angles",
                   side=sorted([ang(V1, M, P1)] * 2 + [ang(V2, M, P2)] * 2))
        a = t.step("ax.halves", [a], f"so the angles {V1}{M}{P1} and {V2}{M}{P2} together make one right angle")
        s = t.step("I.13", [R[P1], R[M], R[V1], R[V2]], f"{P1}{M} stands on the straight line {V1}{V2}: the angles {P1}{M}{V1} and {P1}{M}{V2} together equal two right angles")
        w = t.step("fig.ang_sum", [R[P1], R[M], R[V2], R[P2]], f"{P2} lies inside the angle {P1}{M}{V2}, so that angle is made up of {P1}{M}{P2} and {P2}{M}{V2}")
        s = t.step("ax.subst", [s, w], f"put the angles {P1}{M}{P2} and {P2}{M}{V2} for {P1}{M}{V2}", out=ang(P1, M, V2))
        s = t.step("ax.subst", [s, a], f"put one right angle for the angles {V1}{M}{P1} and {V2}{M}{P2}", side=["R", ang(P1, M, P2)])
        return t.step("ax.cancel", [s], f"take one right angle from both: the angle {P1}{M}{P2} is a right angle")
    rE = inner_right("E", "A", "H", "B", "F", "A", "B")
    rF = inner_right("F", "B", "E", "C", "G", "B", "C")
    rG = inner_right("G", "C", "F", "D", "H", "C", "D")
    rH = inner_right("H", "D", "G", "A", "E", "D", "A")
    sqE = t.step("def.square_from", [Ee, F, G, H, eEF_FG, eFG_GH, eGH_HE, rE, rF, rG, rH],
                 "EFGH has its four sides equal and its four angles right angles: it is a square")
    # the four squares on its sides are four times EFGH
    figs = [t.step("lem.square_figure", [sqE, R[x], R[y]], f"the figure EFGH is the square on {x}{y}")
            for x, y in ("EF", "FG", "GH", "HE")]
    four = figs[0]
    terms = [P.quad("E", "F", "G", "H")]
    for k, (x, y) in zip(range(1, 4), ("FG", "GH", "HE")):
        terms = terms + [P.quad("E", "F", "G", "H")]
        four = t.step("ax.add", [four, figs[k]], f"add the square on {x}{y}", side=sorted(terms))
    # EFGH is half of ABCD
    o = [t.step("I.34", [x], f"the diameter of the parallelogram {n} bisects it") for x, n in zip(pg, ("AEOH", "EBFO", "OFCG", "HOGD"))]
    a1 = t.step("fig.area_split", [Ee, F, G, H, Ee, G], "EG divides EFGH into the triangles EFG and EGH")
    a2 = t.step("fig.area_split_tri", [F, Ee, G, R["O"]], "O is on EG, so the triangle FEG is the triangles FEO and FOG")
    a3 = t.step("fig.area_split_tri", [H, Ee, G, R["O"]], "O is on EG, so the triangle HEG is the triangles HEO and HOG")
    x = t.step("ax.subst", [a1, a2], "put FEO and FOG for EFG", out=P.tri("E", "F", "G"))
    inner = t.step("ax.subst", [x, a3], "put HEO and HOG for EGH", out=P.tri("E", "G", "H"))
    # ABCD is EFGH and the four corner triangles
    b1 = t.step("fig.area_split", [A, B, C, D, Ee, G], "EG divides ABCD into EBCG and GDAE")
    b2 = t.step("fig.area_split", [Ee, B, C, G, Ee, F], "EF cuts off the triangle EBF from EBCG, leaving EFCG")
    b3 = t.step("fig.area_split", [Ee, F, C, G, F, G], "FG divides EFCG into the triangles FCG and EFG")
    b4 = t.step("fig.area_split", [G, D, A, Ee, G, H], "GH cuts off the triangle GDH from GDAE, leaving GHAE")
    b5 = t.step("fig.area_split", [G, H, A, Ee, H, Ee], "HE divides GHAE into the triangles HAE and EGH")
    whole = b1
    for b, out in ((b2, P.quad("E", "B", "C", "G")), (b3, P.quad("E", "F", "C", "G")),
                   (b4, P.quad("G", "D", "A", "E")), (b5, P.quad("G", "H", "A", "E"))):
        whole = t.step("ax.subst", [whole, b], "put its parts for it", out=out)
    whole = t.step("ax.subst", [whole, a1], "put EFGH for the triangles EFG and EGH, which make it up",
                   side=sorted([P.quad("E", "F", "G", "H")] + [P.tri(*x) for x in ("EBF", "FCG", "GDH", "AEH")]))
    # each corner triangle equals the triangle of EFGH beside it (I.34)
    def tri_eq(ref, x, y):
        f = next(f for f in P.facts_of(ref.value) if sorted(f[1:]) == sorted([[P.tri(*x)], [P.tri(*y)]]))
        return pick(ref, f)
    for ref, inner_t, outer_t, n in ((o[1], "EFO", "EBF", "EBFO"), (o[2], "FGO", "FCG", "OFCG"),
                                     (o[3], "GHO", "GDH", "HOGD"), (o[0], "EHO", "AEH", "AEOH")):
        inner = t.step("ax.subst", [inner, tri_eq(ref, inner_t, outer_t)],
                       f"the diameter bisects {n}: put {outer_t} for its equal {inner_t}", out=P.tri(*inner_t))
    # so ABCD is EFGH twice
    corners = [P.tri(*x) for x in ("EBF", "FCG", "GDH", "AEH")]
    whole = t.step("ax.subst", [whole, inner], "put EFGH for the four corner triangles, which together equal it",
                   side=[P.quad("E", "F", "G", "H")] * 2)
    whole = t.step("ax.doubles", [whole], "twice the square ABCD is four times EFGH")
    t.step("ax.trans", [four, whole], "both are four times EFGH: the squares on EF, FG, GH, HE together are twice the square ABCD")
    return t


# ---------------------------------------------------------------- corollaries read in editions that print them without proof

def produced_point(t, A, B, name, k=0.12, free=None):
    """Produce AB beyond B and take a point `name` on the part produced, at
    least the figure's scale beyond B, so that a reading of the point against
    a line through B is measured as the angle there (note 63 H4)."""
    a, b = t.coords[A.value["pt"]], t.coords[B.value["pt"]]
    d = math.dist(a, b)
    k = max(k, t.scale)
    r = t.produce(A, B, f"produce {A.value['pt']}{B.value['pt']} beyond {B.value['pt']}", free=free)
    return t.step("g.point", [r, A, B], f"take a point {name} on {A.value['pt']}{B.value['pt']} produced",
                  result=pt(name, b[0] + k * (b[0] - a[0]) / d, b[1] + k * (b[1] - a[1]) / d))


def chain_one_side(t, first, B, C, D, Xs, X_names, c_, d_, datum=None):
    """I.13 on the first line, then each later line splits the angle beyond it:
    the angles C B X1, X1 B X2, ..., Xk B D together equal two right angles.
    `datum`: the stated fact that C, B, D are one straight line (note 61 F2)."""
    s = t.step("I.13", [first, B, C, D] + ([datum] if datum is not None else []), f"B{X_names[0]} stands on the straight line {c_}{d_}: the angles {c_}B{X_names[0]} and {X_names[0]}B{d_} together equal two right angles")
    for j in range(len(Xs) - 1):
        a, b = X_names[j], X_names[j + 1]
        sp = t.step("fig.ang_sum", [Xs[j], B, D, Xs[j + 1]], f"B{b} lies inside the angle {a}B{d_}, so that angle is made up of {a}B{b} and {b}B{d_}")
        s = t.step("ax.subst", [s, sp], f"write the angle {a}B{d_} as its two parts", out=ang(a, "B", d_))
    return s


POOL = "AEFGHIJKLMNOPQSTUVWXYZ"   # letters for the lines from B (C, B, D and R are taken)


@solver("angles_on_one_side_two_right")
def one_side(params):
    k = params["k"]
    th = [params[f"th{i + 1}"] for i in range(k)]
    names_ = list(POOL[:k])
    L = 0.3
    pts = [("C", (-L, 0)), ("B", (0, 0)), ("D", (L, 0))]
    pts += [(n, (L * math.cos(math.radians(a)), L * math.sin(math.radians(a)))) for n, a in zip(names_, sorted(th, reverse=True))]
    g = place(pts, params["turn_deg"])
    g.update(segs("CD", *("B" + n for n in names_)))
    t = Trace(g)
    B, C, D = t.g("B"), t.g("C"), t.g("D")
    Xs = [t.g(n) for n in names_]
    chain_one_side(t, Xs[0], B, C, D, Xs, names_, "C", "D")
    return g, [("adjacent_angles", t)]


@solver("intersecting_lines_four_right")
def intersecting(params):
    a = math.radians(params["angle_deg"])
    g = place([("E", (0, 0)), ("A", (-params["EA"], 0)), ("B", (params["EB"], 0)),
               ("C", (params["EC"] * math.cos(a), params["EC"] * math.sin(a))),
               ("D", (-params["ED"] * math.cos(a), -params["ED"] * math.sin(a)))], params["turn_deg"])
    g.update(segs("AB", "CD"))
    t = Trace(g)
    A, B, C, D, E = (t.g(x) for x in "ABCDE")
    s1 = t.step("I.13", [C, E, A, B], "CE stands on the straight line AB: the angles CEA and CEB together equal two right angles")
    s2 = t.step("I.13", [D, E, A, B], "DE stands on the straight line AB: the angles DEA and DEB together equal two right angles")
    t.step("ax.add", [s1, s2], "add: the four angles about E together equal four right angles",
           side=[ang("A", "E", "C"), ang("C", "E", "B"), ang("B", "E", "D"), ang("D", "E", "A")])
    return g, [("adjacent_angles", t)]


def _about_names(params):
    """The lines' letters in order round B (POOL), and their directions."""
    k = params["k"]
    th = sorted(params[f"th{i + 1}"] % 360 for i in range(k))
    return list(POOL[:k]), th


def _opposite_gap(th, i, j):
    """How far, in degrees, the line j is from the line i produced through B:
    with every line as long as the figure's scale, note 61 F4's measure is
    this angle (note 63 H3)."""
    d = (th[j] - th[i] - 180) % 360
    return min(d, 360 - d)


def _about_produced(th):
    """The line the method produces (a free choice, note 63 H4): the first
    whose part produced falls at least the margin from every other line. The
    snap has put every line within the margin of another's part produced on
    it, so one always does where no line is stated."""
    n = len(th)
    return next((i for i in range(n) if all(not P.within_margin(_opposite_gap(th, i, j)) for j in range(n) if j != i)), None)


def _snap_about(p):
    """Two of the lines within the margin of one straight line through B are
    one (note 61 F4; note 65 K1: the item's reading of the three points,
    whatever the method): the later line moves onto the earlier one
    produced, and the problem states it (note 61 F2). Two such pairs snap
    together; a line within the margin of two others' parts produced cannot
    be shown (note 62 G4)."""
    on = []
    for _ in range(p["k"]):
        # closed (note 70 L2): measured again after each snap
        names_, th = _about_names(p)
        n = len(th)
        pairs = [(i, j) for j in range(n) for i in range(j) if P.within_margin(_opposite_gap(th, i, j))]
        used = [x for pr in pairs for x in pr]
        if len(used) != len(set(used)):
            raise OutsideBox("a line is within the margin of the parts produced of two others: their joint relation is degenerate (note 62 G4)")
        todo = [(i, j) for i, j in pairs if _opposite_gap(th, i, j) > 1e-9]
        on = [names_[i] + "B" + names_[j] for i, j in pairs]
        if not todo:
            break
        for i, j in todo:
            key = next(f"th{q + 1}" for q in range(p["k"]) if p[f"th{q + 1}"] % 360 == th[j])
            p[key] = (th[i] + 180) % 360
    if on:
        p["on"] = on
    else:
        p.pop("on", None)
    return p


def _about_figure(p):
    g = {"B": {"pt": "B", "at": [0.0, 0.0]}}
    for q in range(p["k"]):
        a = math.radians(p[f"th{q + 1}"])
        g[f"X{q + 1}"] = {"pt": f"X{q + 1}", "at": [0.3 * math.cos(a), 0.3 * math.sin(a)]}
        g[f"sX{q + 1}"] = {"seg": ("B", f"X{q + 1}")}
    return g


SNAP["angles_about_point_four_right"] = _snap_about
FIGURE["angles_about_point_four_right"] = _about_figure


@solver("angles_about_point_four_right")
def about_point(params):
    names_, th = _about_names(params)
    k = len(names_)
    L = 0.3
    g = place([("B", (0, 0))] + [(n, (L * math.cos(math.radians(a)), L * math.sin(math.radians(a)))) for n, a in zip(names_, th)],
              params["turn_deg"])
    g.update(segs(*("B" + n for n in names_)))
    for i, x in enumerate(params.get("on", [])):
        g[f"h{i + 1}"] = P.norm(["line", x])
    t = Trace(g)
    B = t.g("B")
    X = {n: t.g(n) for n in names_}
    if params.get("on"):
        # two of the lines are stated to be one straight line (note 61 F2):
        # it is the straight line the angles stand on
        x1, _, far = params["on"][0]
        i, j = names_.index(x1), names_.index(far)
        left, right = names_[i + 1:j], names_[j + 1:] + names_[:i]
        s1 = chain_one_side(t, X[left[0]], B, X[x1], X[far], [X[n] for n in left], left, x1, far, datum=t.g("h1"))
        s2 = chain_one_side(t, X[right[0]], B, X[far], X[x1], [X[n] for n in right], right, far, x1, datum=t.g("h1"))
        t.step("ax.add", [s1, s2], "add: the angles on both sides of the straight line together equal four right angles",
               side=sorted([ang(p, "B", q) for p, q in zip(names_, names_[1:] + names_[:1])]))
        t.case = "two lines in one straight line (stated)"
        return g, [("produce_one_line", t)]
    c = _about_produced(th)
    order = names_[c:] + names_[:c]          # round B from the line produced
    x1 = order[0]
    Y = produced_point(t, X[x1], B, "D", free="any one of the straight lines from B: the same argument with the letters moved round")
    if k == 3:
        # each angle in turn is less than two right angles, so the line
        # produced falls between the other two: nothing to decide
        where = order[1] + "B" + order[2]
    else:
        where = t.step("rec.sector", [B, Y] + [X[n] for n in order], f"see where {x1}B produced falls among the other lines",
                       decision=([order[j] + "B" + order[j + 1] for j in range(1, k - 1)],
                                 f"where {x1}B produced falls: between which two of the other lines")).value
    j = order.index(where[0])
    left = order[1:j + 1]           # the lines on one side of X1 D, in order from X1
    right = order[j + 1:]            # the lines on the other side, in order from D
    s1 = chain_one_side(t, X[left[0]], B, X[x1], Y, [X[n] for n in left], left, x1, "D")
    s2 = chain_one_side(t, X[right[0]], B, Y, X[x1], [X[n] for n in right], right, "D", x1)
    a, b = left[-1], right[0]
    sp = t.step("fig.ang_sum", [X[a], B, X[b], Y], f"BD lies inside the angle {a}B{b}, so that angle is made up of {a}BD and DB{b}")
    x = t.step("ax.add", [s1, s2], "add: the angles on both sides of the straight line together equal four right angles",
               side=sorted([ang(p, "B", q) for p, q in zip([x1] + left[:-1], left)] + [ang(a, "B", "D"), ang("D", "B", b)]
                           + [ang(p, "B", q) for p, q in zip(right, right[1:] + [x1])]))
    t.step("ax.subst", [x, sp], f"the angles {a}BD and DB{b} together make the angle {a}B{b}", out=ang(a, "B", "D"))
    t.case = "between two lines"
    return g, [("produce_one_line", t)]


def fan_interior_angles(t, v, V):
    """The interior angles of the convex figure V0 V1 ... V(n-1) together equal
    2(n-2) right angles, by I.32 in the triangles V0 Vj Vj+1 on the diagonals
    from V0. Returns the step stating it."""
    n = len(V)
    A = V[0]
    for j in range(2, n - 1):
        t.step("g.join", [v[0], v[j]], f"join the diagonal {A}{V[j]}",
               free="the diagonals from any one corner: the same argument with the letters moved round" if j == 2 else None)
    tri_sums = [t.step("I.32.sum", [v[0], v[j], v[j + 1]], f"the three angles of the triangle {A}{V[j]}{V[j + 1]} together equal two right angles")
                for j in range(1, n - 1)]
    total, side = tri_sums[0], [q for q in tri_sums[0].value[1] if q != "R"] or tri_sums[0].value[2]
    side = [q for q in (tri_sums[0].value[1] + tri_sums[0].value[2]) if q != "R"]
    for k, f in enumerate(tri_sums[1:], start=2):
        side = side + [q for q in (f.value[1] + f.value[2]) if q != "R"]
        total = t.step("ax.add", [total, f], f"add the angles of the triangle {A}{V[k]}{V[k + 1]}", side=side)
    # the angle at V0 is made up of the angles of the triangles there
    for j in range(2, n - 1):
        comp = t.step("fig.ang_sum", [v[1], v[0], v[j + 1], v[j]],
                      f"{A}{V[j]} lies inside the angle {V[1]}{A}{V[j + 1]}, so that angle is made up of {V[1]}{A}{V[j]} and {V[j]}{A}{V[j + 1]}")
        total = t.step("ax.subst", [total, comp], f"the angles {V[1]}{A}{V[j]} and {V[j]}{A}{V[j + 1]} together make the angle {V[1]}{A}{V[j + 1]}",
                       out=ang(V[1], A, V[j]))
    # the angle at each other corner touched by a diagonal is made up of two
    for j in range(2, n - 1):
        comp = t.step("fig.ang_sum", [v[j - 1], v[j], v[j + 1], v[0]],
                      f"{V[j]}{A} lies inside the angle {V[j - 1]}{V[j]}{V[j + 1]}, so that angle is made up of {V[j - 1]}{V[j]}{A} and {A}{V[j]}{V[j + 1]}")
        total = t.step("ax.subst", [total, comp], f"the angles {V[j - 1]}{V[j]}{A} and {A}{V[j]}{V[j + 1]} together make the angle {V[j - 1]}{V[j]}{V[j + 1]}",
                       out=ang(V[j - 1], V[j], A))
    return total


@solver("exterior_angles_four_right")
def exterior_angles(params):
    n = params["n"]
    V = "ABCDEFGHIJKLM"[:n]
    Pn = "NOPQSTUVWXYZ"[:n]
    g = place([(V[i], (params[f"x{i + 1}"], params[f"y{i + 1}"])) for i in range(n)], params["turn_deg"])
    g.update(segs(*(V[i] + V[(i + 1) % n] for i in range(n))))
    t = Trace(g)
    v = [t.g(x) for x in V]
    facts = []
    for i in range(n):
        a, b, c = V[i], V[(i + 1) % n], V[(i + 2) % n]
        p = produced_point(t, v[i], v[(i + 1) % n], Pn[i])
        facts.append(t.step("I.13", [v[(i + 2) % n], v[(i + 1) % n], v[i], p],
                            f"{c}{b} stands on the straight line {a}{Pn[i]}: the interior angle {a}{b}{c} and the exterior angle {c}{b}{Pn[i]} together equal two right angles"))
    x = facts[0]
    side = list(facts[0].value[1] if facts[0].value[1] != ["R", "R"] else facts[0].value[2])
    for f in facts[1:]:
        side = side + [q for q in (f.value[1] if f.value[1] != ["R", "R"] else f.value[2])]
        x = t.step("ax.add", [x, f], "add the angles at the next corner", side=side)
    # Only Proposition XXXII is assumed (note 55 G2): the interior angles are
    # found from it by the triangles on the diagonals from the first corner.
    interior = fan_interior_angles(t, v, V)
    y = t.step("ax.subst", [x, interior], f"put {2 * n - 4} right angles for the interior angles", out=ang(V[-1], V[0], V[1]))
    t.step("ax.cancel", [y], f"take {2 * n - 4} right angles from both: the exterior angles together equal four right angles")
    return g, [("interior_and_exterior", t)]


@solver("supplemental_angles_two_right")
def supplemental(params):
    a = math.radians(params["angle_deg"])
    g = place([("B", (0, 0)), ("C", (params["BC"], 0)), ("D", (-params["BD"], 0)),
               ("A", (params["BA"] * math.cos(a), params["BA"] * math.sin(a)))], params["turn_deg"])
    g.update(segs("CD", "AB"))
    t = Trace(g)
    A, B, C, D = (t.g(x) for x in "ABCD")
    t.step("I.13", [A, B, C, D], "AB stands on the straight line CD: the angles ABC and ABD together equal two right angles")
    return g, [("one_proposition", t)]


@solver("bisector_bisects_reentrant")
def bisector_reentrant(params):
    a = math.radians(params["angle_deg"])
    L = 0.3
    g = place([("A", (0, 0)), ("B", (L, 0)), ("C", (L * math.cos(a), L * math.sin(a))),
               ("D", (L * math.cos(a / 2), L * math.sin(a / 2)))], params["turn_deg"])
    g.update(segs("AB", "AC", "AD"))
    g.update(h1=eq([ang("B", "A", "D")], [ang("D", "A", "C")]))
    t = Trace(g)
    A, B, C, D = (t.g(x) for x in "ABCD")
    E = produced_point(t, D, A, "E")
    s1 = t.step("I.13", [B, A, D, E], "AB stands on the straight line DE: the angles BAD and BAE together equal two right angles")
    s2 = t.step("I.13", [C, A, D, E], "AC stands on the straight line DE: the angles CAD and CAE together equal two right angles")
    s3 = t.step("ax.trans", [s1, s2], "both equal two right angles")
    s4 = t.step("ax.subst", [s3, t.g("h1")], "put the angle DAC for its equal BAD", out=ang("B", "A", "D"))
    t.step("ax.cancel", [s4], "take the angle DAC from both: the angle BAE equals the angle CAE, the two parts into which AE divides the re-entrant angle at A")
    return g, [("produce_the_bisector", t)]


@solver("bisectors_of_supplements_right")
def bisectors_supplements(params):
    a = math.radians(params["angle_deg"])
    L = 0.3
    g = place([("B", (0, 0)), ("C", (L, 0)), ("D", (-L, 0)), ("A", (L * math.cos(a), L * math.sin(a))),
               ("E", (L * math.cos(a / 2), L * math.sin(a / 2))),
               ("F", (L * math.cos((a + math.pi) / 2), L * math.sin((a + math.pi) / 2)))], params["turn_deg"])
    g.update(segs("CD", "AB", "BE", "BF"))
    g.update(h1=eq([ang("A", "B", "E")], [ang("E", "B", "C")]), h2=eq([ang("A", "B", "F")], [ang("F", "B", "D")]))
    t = Trace(g)
    A, B, C, D, E, F = (t.g(x) for x in "ABCDEF")
    s1 = t.step("I.13", [A, B, C, D], "AB stands on the straight line CD: the angles ABC and ABD together equal two right angles")
    s2 = t.step("fig.ang_sum", [A, B, C, E], "BE lies inside the angle ABC, so that angle is made up of ABE and EBC")
    s3 = t.step("fig.ang_sum", [A, B, D, F], "BF lies inside the angle ABD, so that angle is made up of ABF and FBD")
    x = t.step("ax.subst", [s1, s2], "write the angle ABC as its two parts", out=ang("A", "B", "C"))
    x = t.step("ax.subst", [x, s3], "write the angle ABD as its two parts", out=ang("A", "B", "D"))
    x = t.step("ax.subst", [x, t.g("h1")], "put the angle ABE for its equal EBC", out=ang("E", "B", "C"))
    x = t.step("ax.subst", [x, t.g("h2")], "put the angle ABF for its equal FBD", out=ang("F", "B", "D"))
    h = t.step("ax.halves", [x], "halves of equals: ABE and ABF together equal one right angle")
    s4 = t.step("fig.ang_sum", [E, B, F, A], "BA lies inside the angle EBF, so that angle is made up of EBA and ABF")
    t.step("ax.trans", [s4, h], "so the angle EBF is a right angle")
    return g, [("halves_of_two_right", t)]


@solver("half_difference_of_supplements")
def half_difference(params):
    a = math.radians(90 - params["angle_deg"])     # the line BA, angle_deg from BE towards BD
    L = 0.3
    g = place([("B", (0, 0)), ("C", (-L, 0)), ("D", (L, 0)), ("E", (0, L)),
               ("A", (L * math.cos(a), L * math.sin(a)))], params["turn_deg"])
    g.update(segs("CD", "BE", "BA"))
    g.update(h1=eq([ang("C", "B", "E")], ["R"]), h2=eq([ang("E", "B", "D")], ["R"]))
    t = Trace(g)
    A, B, C, D, E = (t.g(x) for x in "ABCDE")
    s1 = t.step("fig.ang_sum", [C, B, A, E], "BE lies inside the angle CBA, so that angle is made up of CBE and EBA")
    s2 = t.step("ax.subst", [s1, t.g("h1")], "the angle CBE is a right angle", out=ang("C", "B", "E"))
    s3 = t.step("fig.ang_sum", [E, B, D, A], "BA lies inside the angle EBD, so that angle is made up of EBA and ABD")
    s4 = t.step("ax.subst", [s3, t.g("h2")], "the angle EBD is a right angle", out=ang("E", "B", "D"))
    t.step("ax.subst", [s2, s4], "put the angles EBA and ABD for the right angle: CBA equals ABD and twice EBA",
           out="R")
    return g, [("perpendicular_splits", t)]


@solver("no_common_segment")
def no_common_segment(params):
    a = math.radians(params["angle_deg"])
    L = 0.3
    g = place([("A", (-L, 0)), ("B", (0, 0)), ("C", (L, 0)),
               ("D", (params["BD"] * math.cos(a), params["BD"] * math.sin(a)))], params["turn_deg"])
    g.update(segs("AC", "BD"))
    t = Trace(g)
    A, B, C, D = (t.g(x) for x in "ABCD")
    # E is any point off the straight line AC; it is taken at right angles to
    # AC at B (Heath's note on I.11 proves "no common segment" so), which
    # makes it a construction, not a point taken anywhere. The argument reads
    # "BD inside the angle EBC" only in the supposition's figure, where ABD is
    # one straight line; in the problem's figure E keeps off the line BD
    # (note 61 F3), on either side of AC
    E = free_point(t, "c.I11", [B, A, C], "E", "at B draw BE at right angles to AC",
                   avoid_lines=[(t.coords["B"], t.coords["D"])], free="either side of AC: the same argument")
    t.step("g.join", [B, E], "join BE")
    s0 = t.step("I.13", [E, B, A, C], "EB stands on the straight line AC: the angles EBA and EBC together equal two right angles")
    sup = P.line_fact("A", "B", "D")
    fig = {"A": pt("A", -0.4, 0), "B": pt("B", 0, 0), "C": pt("C", 0.4, 0), "D": pt("D", 0.4, 0.15), "E": pt("E", -0.1, 0.4)}

    def argue(sub, s_, args):
        A_, B_, C_, D_, E_ = (sub.g(x) for x in "ABCDE")
        s1 = sub.step("I.13", [E_, B_, A_, D_, s_], "if ABD were a straight line, EB standing on it would make the angles EBA and EBD together equal two right angles")
        s2 = sub.step("ax.trans", [args[0], s1], "both equal two right angles")
        s3 = sub.step("ax.cancel", [s2], "take the angle EBA from both: the angle EBC equals the angle EBD")
        s4 = sub.step("fig.ang_sum", [E_, B_, C_, D_], "BD lies inside the angle EBC, so that angle is made up of EBD and DBC")
        s5 = sub.step("ax.whole_part_sum", [s4], "the whole angle EBC is greater than its part EBD")
        sub.step("ax.absurd", [s3, pick(s5, gt([ang("E", "B", "C")], [ang("E", "B", "D")]))], "the less equal to the greater, which is impossible")
    t.suppose(sup, fig, [s0], "suppose ABD were also a straight line, so that the straight lines ABC and ABD had the common segment AB", argue)
    return g, [("whole_and_part", t)]


# Families' solvers may also live in tools/solve_<group>.py: each runs in this
# module's namespace (solver, P, Trace, the helpers above), so a group of
# families can be written apart from this file.
for _mod in sorted(HERE.glob("solve_*.py")):
    exec(compile(_mod.read_text(), str(_mod), "exec"), globals())


def main(ids=None):
    """Write every bank problem, or with ids (bank problem ids) only those,
    then compute their menus."""
    fams = {f["id"]: f for f in json.loads((HERE.parent / "families.json").read_text())}
    # the sample stage's statements (domain/statements.json, procedure/tasks.md row 1): the traced ones
    bank_params = {x["id"]: x for x in json.loads((HERE.parent / "domain" / "statements.json").read_text()) if x["family"]}
    outdir = HERE.parent / "bank"
    outdir.mkdir(exist_ok=True)
    missing = sorted({spec["family"] for spec in bank_params.values()} - set(SOLVERS))
    if missing:   # a bank problem with no solver is refused, never skipped (book1-tools review 1, B2)
        raise SystemExit("solve: no solver for " + ", ".join(missing))
    n = 0
    for qid, spec in bank_params.items():
        if ids and qid not in ids:
            continue
        fid = spec["family"]
        givens, traces = SOLVERS[fid](spec["params"])
        givens.pop("goal", None)   # the goal is the family's declaration (trace review 1, B4)
        for m, t in traces:
            last = t.steps[-1]["result"]
            assert P.CHECKERS[fams[fid]["checker"]](givens, spec["params"], last, family=fams[fid], steps=t.steps), \
                f"{qid} {m}: the givens are not the family's hypotheses, or the last step does not state its goal"
        q = {"id": qid, "family": fid, "params": spec["params"], "givens": givens,
             "traces": [{"method": m, **({"case": t.case} if getattr(t, "case", None) else {}), "steps": t.steps}
                        for m, t in traces]}
        # what each auxiliary construction is for: a step of its own (P §7.15 item 6; note 147 §4)
        purposes.annotate(q)
        (outdir / f"{qid}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        n += 1
    print(f"wrote {n} bank problems; computing the menus at inference sites")
    import menus
    menus.main(ids)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
