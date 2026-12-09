"""Book I: the registered productions (the published signature, note 15 §7.10 item 3).

Every step of a stored worked solution applies exactly one of these
(§7.16 rule 12). The domain's target is using Book I's results and proving
new riders (DOMAIN.md), so a proposition of Book I is used here as one
rule: its hypotheses are the step's inputs and its conclusion the result.

Values.
- A point is {"pt": "A", "at": [x, y]}. Points of the figure are givens;
  points made by a construction are results of the step that made them.
- A term names a magnitude: "s:AB" a segment, "a:ABC" the angle at B,
  "t:ABC" a triangle's area, "q:ABCD" a rectilineal figure's area,
  "S:AB" the square on AB, "R" a right angle. Terms are canonical: the
  letters of a segment, triangle or square sorted, an angle's arms in
  order, a figure's vertices from the least rotation or reflection.
- A sum of magnitudes is a sorted list of terms.
- A fact is ["=", X, Y] or [">", X, Y] (X, Y sums), ["par", "AB", "CD"]
  (the straight lines through AB and CD are parallel), or a figure kind:
  ["sq", "ABCD"] square, ["pg", "ABCD"] parallelogram, ["rh", "ABCD"]
  rhombus. (A rectangle is given by its definition's parts in each
  reading: families.json `reading`.) A list of facts (several conclusions
  of one proposition) is a conjunction; "#k" reads its k-th fact.
- A drawn object is {"seg": "AB"}, {"circle": ["C", "P"]} (centre C,
  through P), {"ray": ["A", "B"]} (AB produced beyond B).
- A construction's result is its new point with the facts it guarantees
  ({"pt", "at", "facts"}); one that makes a figure of several new points
  (MAKES: I.42, I.44, I.45, I.46) gives {"points": {name: [x, y], ...},
  "facts": [...]}, and a later step takes its point X as the component
  "#X" of that step (`component`), as "#k" takes its k-th fact.

Base (P "Where the graph starts"; each carries `base`, its reason): the gestures of the drag interface, Euclid's
postulates and the marking of points: join two points, draw a circle,
produce a straight line, mark where two drawn objects meet, take a point,
and state (write down a conclusion already reached).
Every other production is taught.

Figure checks. A rule whose hypotheses include where points lie (a point
between two others, inside an angle, on one side of a line) receives those
points as inputs and checks the configuration on their coordinates. A rule
whose hypotheses are facts checks their form. Facts are never assumed true
because the drawing makes them look true: equalities come only from
givens, constructions, definitions and propositions.

One name, one place (trace review 4 O2). No two names stand for one
place, and one test says what "one place" is (`same_place`), for the
productions, the step builder, the search and the replay alike. A mark or
a point taken never makes a point where a point already is. A production
whose hypothesis names different points refuses the same point given
twice (`distinct`). Exact relations (two points at one place, a point on a
line not drawn through it) are never read off the figure: they come from
the data or a proof, and a recognition reads only co-exact features or
stated data (note 61 F1-F2). A construction whose point only names its
line takes that point where the method chooses, away from the figure
(`FREE_ON`, note 61 F3). No step puts a point at a drawn place
(`new_place`): no method names a point once, and a fixed point's
coincidence would need a stated datum (note 61 F3; trace review 8 M3). A family's box leaves out only configurations where the item's
statement no longer describes a figure, with the angle margin, and snaps
to every other exact relation it comes within the margin of (notes 60 E1,
61 F4).
"""
import math
import itertools
from itertools import permutations

EPS = 1e-7


def same_place(p, q):
    """Two places are one place (one name, one place; trace review 6 M1)."""
    return dist(p, q) < EPS


def place_of(at, m):
    """The name of the point of m at the place `at`, or None."""
    return next((k for k, c in m.items() if same_place(c, at)), None)


def new_place(name, at, m):
    """A point a step makes is a new name at a new place among the points m
    (one name, one place; note 61 F3, trace review 8 M3)."""
    return name not in m and place_of(at, m) is None

# ---------------------------------------------------------------- terms

def seg(a, b):
    assert a != b
    return "s:" + "".join(sorted(a + b))


def sq(a, b):
    return "S:" + "".join(sorted(a + b))


def ang(a, v, b):
    assert len({a, v, b}) == 3
    x, y = sorted([a, b])
    return f"a:{x}{v}{y}"


def tri(a, b, c):
    return "t:" + "".join(sorted(a + b + c))


def quad(*vs):
    s = "".join(vs)
    n = len(s)
    cands = []
    for i in range(n):
        r = s[i:] + s[:i]
        cands += [r, r[0] + r[1:][::-1]]
    return "q:" + min(cands)


def fig_name(kind, vs):
    """Figure kinds are named like their area: the least rotation or reflection."""
    return quad(*vs)[2:]


def E(*terms):
    return sorted(terms)


def eq(x, y):
    x, y = sorted(x), sorted(y)
    return ["=", *sorted([x, y])]


def gt(x, y):
    return [">", sorted(x), sorted(y)]


def par(ab, cd):
    a, b = "".join(sorted(ab)), "".join(sorted(cd))
    return ["par", *sorted([a, b])]


def is_fact(v):
    return isinstance(v, list) and v and isinstance(v[0], str)


def facts_of(v):
    """A fact, a conjunction, or a construction result carrying its facts."""
    if isinstance(v, dict) and "facts" in v:
        return list(v["facts"])
    if is_fact(v):
        return [v]
    if isinstance(v, list) and v and all(is_fact(x) for x in v):
        return list(v)
    return []


def one_fact(v):
    fs = facts_of(v)
    return fs[0] if len(fs) == 1 else None


def eq_sides(f):
    if not (is_fact(f) and f[0] == "=" and len(f) == 3):
        return None
    return f[1], f[2]


def eq_sides_of(f):
    """The two sides of f, which must be an equality (a refusal otherwise)."""
    e = eq_sides(f)
    assert e is not None, "not an equality"
    return e


def single(x):
    return x[0] if isinstance(x, list) and len(x) == 1 else None


def letters(term):
    assert isinstance(term, str), "not a term"     # a refusal (trace review 4 M2)
    return term.split(":", 1)[1] if ":" in term else ""


def fact_letters(*fs):
    """Every point name written in the facts."""
    out = set()
    for f in fs:
        for side in f[1:]:
            for t in (side if isinstance(side, list) else [side]):
                if isinstance(t, str):
                    out |= set(letters(t) if ":" in t else t)
    return out


def _name_of(p, allowed):
    """p's name, read for a check that accepts only the names in `allowed`.
    Where p is not yet bound (the menu search's hole, which raises on any
    read), the exception carries `allowed`: the search then binds only
    those names, which is exact, since any other name fails this check at
    once on the same earlier inputs."""
    try:
        return p["pt"]
    except BaseException as e:
        if not isinstance(e, (AssertionError, KeyError, TypeError)):
            e.allowed = set(allowed)
        raise


def named_in(ps, names_):
    """Each point is one the facts are written with. A production whose result is
    checked against its facts asserts this first, point by point, so that a
    point it cannot use fails before any other point is read."""
    for p in ps:
        assert _name_of(p, names_) in names_


def named_seq(ps, names_):
    """As named_in, and no point repeats an earlier one of ps (the vertices of
    one figure), checked point by point."""
    seen = set()
    for p in ps:
        n = _name_of(p, set(names_) - seen)
        assert n in names_ and n not in seen
        seen.add(n)


def two_sides(f1, f2):
    """The equalities f1, f2 can be two sides of one triangle equal to two
    sides of another: one side of each shares a point with one side of the
    other, on both sides of the equalities."""
    (p1, q1), (p2, q2) = _match_sides(f1), _match_sides(f2)
    return any(set(letters(a)) & set(letters(b)) and set(letters(c)) & set(letters(d))
               for a, c in ((p1, q1), (q1, p1)) for b, d in ((p2, q2), (q2, p2)))


def is_point(v):
    return isinstance(v, dict) and "pt" in v and "at" in v


# ---------------------------------------------------------------- coordinates

def coords(vals):
    m = {}
    for v in vals:
        if is_point(v):
            m[v["pt"]] = tuple(v["at"])
        elif isinstance(v, dict) and "points" in v:
            for k, xy in v["points"].items():
                m[k] = tuple(xy)
    return m


def add_at(p, d, k):
    """The point at distance k from p in the direction d."""
    n = (d[0] ** 2 + d[1] ** 2) ** 0.5
    return (p[0] + k * d[0] / n, p[1] + k * d[1] / n)


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def dist(p, q):
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5


# Readings (note 62 G1-G2). While a step's production runs, each co-exact
# feature it reads off the figure is logged with its distance from the
# boundary where the reading would change, as an angle by note 61 F4's
# measure: a gap against the figure's shortest given length, or an angle
# itself. The step builder and the replay refuse a reading within the margin.
MARGIN_DEG = 1.0                       # DOMAIN.md's angle margin
READING = {"scale": None, "log": None, "known": None,
           # the declared relations, as (the points read as one, its measure
           # at the given figure), and the parallels the trace holds, as
           # pairs of two-letter lines (note 83 R2)
           "relations": None, "pars": None}


def figure_scale(givens):
    """The figure's scale (note 64 J5): the shortest given segment, but never
    less than a fifth of the longest, the domain's bound on ratios of given
    lengths; with no given segment, the same over the distances between
    given points."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    segs_ = [dist(m[v["seg"][0]], m[v["seg"][1]]) for v in givens.values()
             if isinstance(v, dict) and "seg" in v and all(c in m for c in v["seg"])]
    if not segs_:
        ks = list(m)
        segs_ = [dist(m[a], m[b]) for i, a in enumerate(ks) for b in ks[:i]]
    return scale_of(segs_)


def scale_of(lengths):
    """Note 64 J5 over the given lengths `lengths`."""
    lengths = [x for x in lengths if x > 0]
    return max(min(lengths), max(lengths) / 5) if lengths else 1.0


def gap_deg(gap, scale):
    """A gap as the angle it subtends seen from as far from it as the figure's
    shortest given length (note 61 F4): asin(gap / scale), so that a point
    that far along one arm of an angle is measured as the angle (note 63 H3)."""
    return math.degrees(math.asin(min(1.0, gap / scale)))


def within_margin(deg):
    """A reading or a relation less than the margin from its boundary. The box
    keeps the margin's own edge ("at least 1°", DOMAIN.md)."""
    return deg < MARGIN_DEG - 1e-6


class OutsideBox(ValueError):
    """A configuration the family's box leaves out (note 61 F4, note 62 G4):
    the sampler draws again."""


BOX = {"collapse": None, "lines": None, "answer": None}


def collapse_gap(givens, points):
    """How far the given figure is from a collapse of the points `points` onto
    one straight line (note 60 E1), by note 64 J1: the least bend over the
    triples of them not stated on one line. Returns degrees."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v) and (k in points or "*" in points)}
    s_ = figure_scale(givens)
    ks = sorted(m)
    out = 180.0
    for i, a in enumerate(ks):
        for j, b in enumerate(ks[:i]):
            for c in ks[:j]:
                p, q, r = m[a], m[b], m[c]
                if abs(cross(sub(q, p), sub(r, p))) < EPS * max(1.0, dist(p, q) * dist(p, r)):
                    continue                    # on one line by the statement
                out = min(out, bend_deg(p, q, r, s_))
    return out


def box_check(givens):
    """Leave out a configuration within the margin of a collapse the family
    declares (families.json "collapse"; note 60 E1, note 61 F4), outside the
    domain's ratio stop on the figure the item names (note 65 K4), or with
    one of the item's readings within the margin (note 65 K1, note 70 L1): a
    relation the family declares has been snapped to and stated before this
    runs (note 70 L2)."""
    fam = BOX.get("family") or {}
    ren = _given_names(fam, {k for k, v in givens.items() if is_point(v)})
    for pts_ in BOX.get("collapse") or []:
        # after the one name a place takes (note 60 E2; trace review 12 M1)
        pts_ = [ren.get(c, c) for c in pts_]
        assert "*" in pts_ or all(is_point(givens.get(c)) for c in pts_), f"the collapse {''.join(pts_)} names a point the figure lacks"
        d = collapse_gap(givens, pts_)
        if within_margin(d):
            raise OutsideBox(f"{''.join(pts_)} {d:.3f}° from one straight line, within the margin (note 61 F4)")
    for poly in named_figures(givens, fam):
        r, err = side_ratio(givens, poly, with_error=True)
        if r < 0.2 - FLOAT - err:
            raise OutsideBox(f"the sides of {poly} have a ratio of {r:.3f}, under the domain's 1/5 (note 65 K4)")
    for ok, what, _ in stated_bounds(givens, fam):
        if not ok:
            raise OutsideBox(f"{what} (the family's stated bounds; note 70 L5)")
    for d, what in box_readings(givens):
        if within_margin(d):
            raise OutsideBox(f"the item's reading {what} is {d:.3f}° from its boundary, within the margin, and no declared relation holds it (note 65 K1; note 64 J3-J4)")


def box_readings(givens):
    """The item's readings the box reads (note 65 K1, note 70 L1): over the
    given figure with the construction the statement fixes and its unique
    answer, each declared relation read as itself (note 74 Q1, note 83
    R1-R2), and no reading between figures the statement does not relate
    (note 83 R4)."""
    fam = BOX.get("family") or {}
    extra = statement_figure(givens, fam)
    answer = BOX.get("answer")
    a = answer(givens) if answer else None
    if a:
        extra["pts"].update(a.get("pts", {}))
        extra["segs"] += a.get("segs", [])
        extra["lines"] += a.get("lines", [])
    return item_readings(givens, extra, figures=declared_relations(givens, fam), apart=apart_figures(givens, fam))


# readings taken as a declared relation through the points the statement
# constructs on its lines: (the reading's own measure, the least of the
# relation's measure and its points' distances, what), for the grid's oracle
# (note 83 R2): where the declaration holds, the three are on one line only
# at the relation or where two of them are one place
RELATION_LOG = []


def relation_measure(rel, givens):
    """A declared relation the family snaps (families.json "relations"), by the
    snap's own measure, as the least over its instances, in degrees (note 83
    R6): "on", a point's gap from each listed line; "right", an angle's
    distance from a right angle; "at", two points' distance; "straight",
    every two lines through a point that lie on either side of it, by the
    bend there."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    s_ = figure_scale(givens)
    if "on" in rel:
        X = rel["on"]
        return min(off_line_deg(m[X], m[ab[0]], m[ab[1]], s_) for ab in rel["lines"])
    if "right" in rel:
        a, c, b = rel["right"]
        u, w = sub(m[a], m[c]), sub(m[b], m[c])
        return abs(math.degrees(math.atan2(abs(cross(u, w)), dot(u, w))) - 90)
    if "at" in rel:
        x, y = rel["at"]
        return apart_deg(m[x], m[y], s_)
    if "straight" in rel:
        B = rel["straight"]
        ends = sorted(k for k in m if k != B)
        # two lines through B one straight line: B between their ends
        return min((bend_deg(m[x], m[B], m[y], s_) for i, x in enumerate(ends) for y in ends[:i]
                    if dot(sub(m[x], m[B]), sub(m[y], m[B])) < 0), default=180.0)
    raise ValueError(f"an undeclared kind of relation: {rel}")


def declared_relations(givens, fam):
    """The family's declared relations of three points (note 83 R1), each as
    (its points, the points read as it, its J1 measure, what it is), read
    per relation: first each declared incidence (families.json "relations"
    "on": a point and the two named points of a line it is put on), by the
    point's gap; then each corner of the named figure with its neighbours
    and each declared collapse, by the bend, read with the points the
    statement constructs on their lines ("figure" "on_lines", note 83 R2).
    Where the family declares that its methods construct the named figure's
    centre ("figure" "centre"), the named figure's corners are read at half
    the bend (TRANSLATE.md §4)."""
    given = {k for k, v in givens.items() if is_point(v)}
    ren = _given_names(fam, given)
    nm = lambda c: ren.get(c, c)
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    s_ = figure_scale(givens)
    out = []
    for r in fam.get("relations") or []:
        if "on" in r:
            X = nm(r["on"])
            for ab in r["lines"]:
                a, b = nm(ab[0]), nm(ab[1])
                if len({X, a, b}) == 3 and {X, a, b} <= given:
                    out.append(({X, a, b}, {X, a, b},
                                lambda m_, X=X, a=a, b=b: off_line_deg(m_[X], m_[a], m_[b], s_), f"{X} on {a}{b}"))
    lines = given_lines(givens)
    on_lines = [nm(c) for c in (fam.get("figure") or {}).get("on_lines", []) if nm(c) in given]
    centre = bool((fam.get("figure") or {}).get("centre"))
    trip = [{poly[i - 1], poly[i], poly[(i + 1) % len(poly)]} for poly in named_figures(givens, fam) for i in range(len(poly))]
    for pts_ in fam.get("collapse") or []:
        pts_ = given if "*" in pts_ else {nm(c) for c in pts_}
        assert pts_ <= given, f"the declared collapse {sorted(pts_)} has a point the figure lacks"
        trip += [set(t) for t in itertools.combinations(sorted(pts_), 3)]
    for R in trip:
        if any(R == x[0] for x in out):
            continue
        # the points the statement constructs on R's own lines, held there
        # by the figure (note 83 R2)
        rl = [L for L in lines if len(L & R) >= 2]
        with_ = {c for c in on_lines if any(c in L for L in rl)}
        a, b, c = sorted(R)
        if centre and any(R <= set(poly) for poly in named_figures(givens, fam)):
            # the family's methods construct the named figure's centre, the
            # midpoint of each diagonal: a reading of the centre with a
            # corner is the diagonal's coincidence at half its measure, so
            # the figure's stop is read there (TRANSLATE.md §4, settling
            # note 83's question left to the translate stage)
            out.append((R, R | with_, lambda m_, a=a, b=b, c=c: bend_deg(m_[a], m_[b], m_[c], s_) / 2,
                        f"the collapse of {a}{b}{c}, read at the centre"))
            continue
        out.append((R, R | with_, lambda m_, a=a, b=b, c=c: bend_deg(m_[a], m_[b], m_[c], s_),
                    f"the collapse of {a}{b}{c}"))
    return out


def apart_figures(givens, fam):
    """The given figures the statement does not relate (families.json
    "figure" "apart", note 83 R4), as the group of each point."""
    given = {k for k, v in givens.items() if is_point(v)}
    ren = _given_names(fam, given)
    return {ren.get(c, c): i for i, grp in enumerate((fam.get("figure") or {}).get("apart", [])) for c in grp}


def named_figures(givens, family):
    """The figures the item names (families.json "figure" "named"), as
    strings of corners in order; "corners" is every given point, in the
    order of its letters (note 65 K4)."""
    m = {k for k, v in givens.items() if is_point(v)}
    ren = _given_names(family, m)
    out = []
    for poly in (family.get("figure") or {}).get("named", []):
        if poly == "corners":
            poly = "".join(sorted(m))
        # after the one name a place takes (note 60 E2; trace review 12 M1)
        poly = "".join(ren.get(c, c) for c in poly)
        assert all(c in m for c in poly), f"the named figure {poly} has a corner the figure lacks"
        out.append(poly)
    return out


# A stated bound is read on the stored figure, whose given points are rounded
# to 9 places (tools/trace.py `pt`), so each lies within STORED of its exact
# place. A bound the exact figure meets must not fail on the stored one: each
# bound read on the figure allows the error that rounding puts into its
# measure, and FLOAT for the arithmetic (decision 2026-11-30 "Book I: the box
# reads a stated bound with the stored figure's rounding error").
STORED = 2 ** 0.5 * 5e-10
FLOAT = 1e-9


def ratio_error(a, b, ea, eb):
    """A bound on the change in a/b when a moves by ea and b by eb."""
    return (ea + (a / b) * eb) / (b - eb) if b > eb else math.inf


def side_ratio(givens, poly, with_error=False):
    """The shortest side of the closed figure `poly` over its longest, and,
    with with_error, a bound on the error rounding puts into it."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    L = [dist(m[poly[i]], m[poly[(i + 1) % len(poly)]]) for i in range(len(poly))]
    r = min(L) / max(L) if max(L) > 0 else 1.0
    if not with_error:
        return r
    return r, (ratio_error(min(L), max(L), 2 * STORED, 2 * STORED) if max(L) > 0 else 0.0)


def construct_point(kind, args, m):
    """The place of a point the statement fixes, from its declared
    construction (families.json "construct"; note 70 L1), or None where the
    declaration does not fix it from the given figure ("made")."""
    a = [m.get(k) for k in args]
    if kind == "made" or any(x is None for x in a):
        return None
    if kind == "mid":
        return ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2)
    if kind == "foot":
        return _foot(a[0], a[1], a[2])
    if kind == "meet":
        u, w = sub(a[1], a[0]), sub(a[3], a[2])
        den = cross(u, w)
        if abs(den) < 1e-15:
            return None
        k = cross(sub(a[2], a[0]), w) / den
        return (a[0][0] + k * u[0], a[0][1] + k * u[1])
    if kind == "bisectors_meet":
        def bis(x, v, z):
            u1, u2 = sub(x, v), sub(z, v)
            u1 = (u1[0] / math.hypot(*u1), u1[1] / math.hypot(*u1))
            u2 = (u2[0] / math.hypot(*u2), u2[1] / math.hypot(*u2))
            return v, (v[0] + u1[0] + u2[0], v[1] + u1[1] + u2[1])
        p, q = bis(a[0], a[1], a[2])
        r, t_ = bis(a[3], a[4], a[5])
        return construct_point("meet", ["p", "q", "r", "t"], {"p": p, "q": q, "r": r, "t": t_})
    raise ValueError(kind)


def stated_bounds(givens, family):
    """Each bound the family states on its given figure (families.json
    "bounds"; trace review 12 S3), as (holds, what it reads):
    - {"length": L, "range": [lo, hi]}: a length;
    - {"ratio": [L1, L2], "range": [lo, hi]}: the ratio L1/L2;
    - {"angles": poly, "range": [lo, hi]}: every angle of the figure;
    - {"within": [P, poly]}: a point within a convex figure;
    - {"convex": poly}, {"simple": poly}, {"round": V, "range": [lo, hi]}:
      a figure with no re-entrant angle, one whose sides do not cross, the
      angles between the lines from V taken in turn;
    - {"differ": [X, Y]}: two angles, or two lengths, the statement makes unequal, by
      note 61 F4: their difference within the margin is the excluded
      relation, and the box leaves it out.
    A length is two point names ("AB", their distance) or a point and a
    line ("D|AB", the point's gap from it); an angle is "a:XYZ" or "R". A
    bound naming a point the figure lacks is an error, never a skip. Each
    entry is (holds, what it reads, its measure: the length, ratio, least
    angle between lines in turn, or difference of angles; None for a
    convex or simple figure, whose boundary is a collapse)."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    # after the one name a place takes (note 60 E2; trace review 12 M1)
    for gone, keep in _given_names(family, m).items():
        m[gone] = m[keep]

    def length(x):
        if "|" in x:
            p_, l_ = x.split("|")
            return _off_line(m[l_[0]], m[l_[1]], m[p_])
        return dist(m[x[0]], m[x[1]])

    def length_error(x):
        """A bound on the error rounding puts into length(x): two points
        each within STORED; for a point's gap from a line, the point's own
        move, the line's move at the foot and its turn over the gap."""
        if "|" in x:
            p_, l_ = x.split("|")
            a_, b_, d_ = m[l_[0]], m[l_[1]], m[p_]
            ab = dist(a_, b_)
            if ab <= 2 * STORED:
                return math.inf
            shift = STORED * (dist(d_, a_) + dist(d_, b_)) / ab
            return 2 * (STORED + shift + length(x) * 2 * STORED / ab)
        return 2 * STORED

    def angle_error(x):
        """A bound in degrees on the error rounding puts into angle(x)."""
        if x == "R":
            return 0.0
        a, v, b = x[2:]
        return math.degrees(2 * STORED / max(dist(m[a], m[v]), 1e-12) + 2 * STORED / max(dist(m[b], m[v]), 1e-12))

    def angle(x):
        if x == "R":
            return 90.0
        a, v, b = x[2:]
        u, w = sub(m[a], m[v]), sub(m[b], m[v])
        return math.degrees(math.acos(max(-1.0, min(1.0, dot(u, w) / (math.hypot(*u) * math.hypot(*w))))))
    def corners(x):
        return "".join(sorted(m)) if x == "corners" else x

    def turns(poly):
        n = len(poly)
        return [cross(sub(m[poly[(i + 1) % n]], m[poly[i]]), sub(m[poly[(i + 2) % n]], m[poly[(i + 1) % n]])) for i in range(n)]
    out = []
    for b in family.get("bounds") or []:
        if "param_ratio" in b:
            continue                    # read on the parameters (param_bounds)
        if "convex" in b:
            poly = corners(b["convex"])
            n = len(poly)
            t_ = turns(poly)
            # turning one way at every corner, and once round in all (a star
            # turns the same way at every corner, but more than once round)
            whole = sum(math.degrees(math.atan2(cross(u, w), dot(u, w))) for u, w in
                        ((sub(m[poly[(i + 1) % n]], m[poly[i]]), sub(m[poly[(i + 2) % n]], m[poly[(i + 1) % n]])) for i in range(n)))
            ok = (all(x > 0 for x in t_) or all(x < 0 for x in t_)) and abs(abs(whole) - 360) < 1e-6
            out.append((ok, f"{poly} is not a figure without re-entrant angles", None))
            continue
        if "within" in b:
            q_, poly = b["within"]
            n = len(poly)
            # on the same side of each side as the rest of the convex figure; on a side is a collapse
            inside = all(cross(sub(m[poly[(i + 1) % n]], m[poly[i]]), sub(m[q_], m[poly[i]])) *
                         cross(sub(m[poly[(i + 1) % n]], m[poly[i]]), sub(m[poly[(i + 2) % n]], m[poly[i]])) > 0 for i in range(n))
            out.append((inside, f"{q_} is not within {poly}", None))
            continue
        if "simple" in b:
            poly = corners(b["simple"])
            n = len(poly)
            sides = [(m[poly[i]], m[poly[(i + 1) % n]]) for i in range(n)]
            cut = any(opposite_sides(sides[i][0], sides[i][1], *sides[j]) and opposite_sides(sides[j][0], sides[j][1], *sides[i])
                      for i in range(n) for j in range(i + 2, n) if not (i == 0 and j == n - 1))
            out.append((not cut, f"two sides of {poly} cross", None))
            continue
        if "angles" in b:
            poly = corners(b["angles"])
            lo, hi = b["range"]
            n = len(poly)
            names = ["a:" + poly[i - 1] + poly[i] + poly[(i + 1) % n] for i in range(n)]
            angs = [angle(x) for x in names]
            errs = [FLOAT + angle_error(x) for x in names]
            out.append((all(lo - e <= x <= hi + e for x, e in zip(angs, errs)), f"an angle of {poly} outside [{lo}, {hi}]", (min(angs), max(angs))))
            continue
        if "round" in b:
            v = b["round"]
            arms = sorted((math.degrees(math.atan2(*reversed(sub(m[k], m[v])))) % 360, k) for k in m if k != v)
            lo, hi = b["range"]
            gaps = [((arms[(i + 1) % len(arms)][0] - arms[i][0]) % 360) for i in range(len(arms))]
            turn = [math.degrees(2 * STORED / max(dist(m[k], m[v]), 1e-12)) for _, k in arms]
            errs = [FLOAT + turn[i] + turn[(i + 1) % len(arms)] for i in range(len(arms))]
            out.append((all(lo - e <= g_ <= hi + e for g_, e in zip(gaps, errs)), f"an angle between lines in turn round {v} outside [{lo}, {hi}]",
                        (min(gaps), max(gaps))))
            continue
        if "differ" in b and not any(x == "R" or x.startswith("a:") for x in b["differ"]):
            # two lengths the statement makes unequal: the excluded relation is their equality, and its measure
            # is the move that makes it, read at the figure's scale as a bend is (note 64 J1; note 65 K2)
            gap = abs(length(b["differ"][0]) - length(b["differ"][1]))
            d = math.degrees(math.asin(min(1.0, gap / figure_scale(givens))))
            out.append((not within_margin(d), f"{b['differ'][0]} and {b['differ'][1]} {d:.3f}° apart, within the margin of equal", d))
            continue
        if "differ" in b:
            d = abs(angle(b["differ"][0]) - angle(b["differ"][1]))
            out.append((not within_margin(d), f"{b['differ'][0]} and {b['differ'][1]} {d:.3f}° apart, within the margin of equal", d))
            continue
        lo, hi = b["range"]
        if "ratio" in b:
            x_, y_ = b["ratio"]
            v_, name = length(x_) / length(y_), f"{x_}/{y_}"
            e_ = FLOAT + ratio_error(length(x_), length(y_), length_error(x_), length_error(y_))
        else:
            v_, name = length(b["length"]), b["length"]
            e_ = FLOAT + length_error(b["length"])
        ok = (lo is None or v_ >= lo - e_) and (hi is None or v_ <= hi + e_)
        out.append((ok, f"{name} is {v_:.4f}, outside [{lo}, {hi}]", v_))
    return out


def param_bounds(params, family):
    """The bounds the family states on its parameters, read before the figure
    is made (a figure that cannot be made from them is no figure of the
    family): each parameter within its declared range, and each
    {"param_ratio": [p, q], "range": [lo, hi]} of families.json "bounds".
    Read again after a snap, so that a snap is closed under them (note 70
    L2; trace review 12 M2). Returns [(holds, what, value)]."""
    out = []
    for k, spec in (family.get("params") or {}).items():
        if "range" in spec and k in params and isinstance(params[k], (int, float)):
            lo, hi = spec["range"]
            out.append((lo - 1e-9 <= params[k] <= hi + 1e-9, f"{k} is {params[k]:.5f}, outside its range [{lo}, {hi}]", params[k]))
    for b in family.get("bounds") or []:
        if "param_ratio" in b:
            a, c = b["param_ratio"]
            lo, hi = b["range"]
            v_ = abs(params[a] / params[c])
            out.append(((lo is None or v_ >= lo - 1e-9) and (hi is None or v_ <= hi + 1e-9), f"{a}/{c} is {v_:.4f}, outside [{lo}, {hi}]", v_))
    return out


def goal_lines(goal):
    """The straight lines the conclusion names (note 70 L1; trace review 12
    S2), as pairs of point names: the segment of each "s:"/"S:" term, the
    arms of each "a:" term, the sides of each "t:"/"q:" term and of a "pg"
    or "sq" figure, each line of a "par" fact. Where the goal is one of
    several statements ("any"), the lines every one of them names; a goal
    stated by a predicate names none. The box draws those whose points are
    in the item's figure (`statement_figure`)."""
    out = []

    def add(a, b):
        if a != b and (a, b) not in out and (b, a) not in out:
            out.append((a, b))

    def go(x):
        if isinstance(x, str):
            k, _, v = x.partition(":")
            if k in ("s", "S") and len(v) == 2:
                add(v[0], v[1])
            elif k == "a" and len(v) == 3:
                add(v[1], v[0]); add(v[1], v[2])
            elif k == "r" and len(v) == 4:
                add(v[0], v[1]); add(v[2], v[3])
            elif k in ("t", "q", "n") and len(v) >= 3:
                for i in range(len(v)):
                    add(v[i], v[(i + 1) % len(v)])
        elif isinstance(x, list):
            if len(x) == 3 and x[0] == "par" and all(isinstance(y, str) for y in x[1:]):
                add(*x[1]); add(*x[2])
            elif len(x) == 2 and x[0] in ("pg", "sq") and isinstance(x[1], str):
                v = x[1]
                for i in range(len(v)):
                    add(v[i], v[(i + 1) % len(v)])
            else:
                for y in x:
                    go(y)
    if isinstance(goal, dict):
        if "any" in goal:
            alts = []
            for g in goal["any"]:
                out.clear(); go(g); alts.append({frozenset(p) for p in out})
            out.clear()
            common = set.intersection(*alts) if alts else set()
            return [tuple(sorted(p)) for p in sorted(common, key=sorted)]
        return []
    go(goal)
    return out


def statement_figure(givens, family):
    """The points and lines the statement fixes beyond the givens (note 70
    L1): each declared construction (families.json "construct"), the lines
    the statement names through them ("figure" "draws"), and each free
    extent on a fixed line, drawn from its fixed point as far as the figure's
    scale ("figure" "extents": [from, through], the line from-through
    produced beyond through). A point at the place of one already in the
    figure takes that point's name (note 60 E2). Returns {"pts", "segs",
    "lines"}; an extent's far end is named by a Greek letter and is no
    point."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    pts, ren, lines = {}, {}, []
    for name, (kind, *args) in (family.get("construct") or {}).items():
        if name in m:
            continue
        q = construct_point(kind, args, {**m, **pts})
        if q is None:
            continue
        # (the givens are placed to 1e-9, so a point at one is found to within
        # that rounding)
        same = next((k for k, x in {**m, **pts}.items() if dist(x, q) < 1e-7), None)
        if same is not None:
            ren[name] = same
            continue
        pts[name] = q
    r = lambda n: ren.get(n, n)
    for name, (kind, *args) in (family.get("construct") or {}).items():
        if r(name) not in pts and r(name) not in m:
            continue
        if kind == "mid":
            lines.append(r(args[0]) + r(name) + r(args[1]))
        elif kind == "meet":
            lines += [r(args[0]) + r(args[1]) + r(name), r(args[2]) + r(args[3]) + r(name)]
        elif kind == "foot":
            lines.append(r(args[1]) + r(args[2]) + r(name))
    fig = family.get("figure") or {}
    allp = {**m, **pts}
    segs_ = []
    given = {frozenset(v["seg"]) for v in givens.values() if isinstance(v, dict) and "seg" in v}
    for x in list(fig.get("draws", [])) + goal_lines(family.get("goal")):
        a, b = r(x[0]), r(x[1])
        if a in allp and b in allp and a != b and {a, b} not in given and (a, b) not in segs_ and (b, a) not in segs_:
            segs_.append((a, b))
    s_ = figure_scale(givens)
    ext = fig.get("extents", [])
    if ext == "corners":
        cs = sorted(m)
        ext = [[cs[i], cs[(i + 1) % len(cs)]] for i in range(len(cs))]
    for k, (f, t_) in enumerate(ext):
        if f in m and t_ in m:
            u = sub(m[t_], m[f])
            d = math.hypot(*u)
            end = chr(0x3B1 + k)       # no point: the extent's far end
            pts[end] = (m[t_][0] + u[0] / d * s_, m[t_][1] + u[1] / d * s_)
            segs_.append((t_, end))
            lines.append(f + t_ + end)
    return {"pts": pts, "segs": segs_, "lines": [L for L in lines if len(set(L)) == len(L)]}


def item_figure(givens, answer=None):
    """The item's figure (note 65 K1): the given points, the given segments
    and the straight lines the statement puts points on, with the
    construction the statement fixes (`answer`: {"pts": {name: (x, y)},
    "segs": [(a, b)], "lines": [names]}). Returns (places, segments, lines)."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    segs_ = [tuple(v["seg"]) for v in givens.values() if isinstance(v, dict) and "seg" in v and all(c in m for c in v["seg"])]
    lines = given_lines(givens)
    if answer:
        m.update({k: tuple(x) for k, x in answer.get("pts", {}).items()})
        segs_ += [tuple(x) for x in answer.get("segs", [])]
        for L in answer.get("lines", []):
            add_line(lines, L)
    return m, segs_, lines


def item_readings(givens, answer=None, figures=(), apart=None):
    """Every reading of the item's figure, by note 64 J2's forms, as
    (degrees from its boundary, what it reads) (note 65 K1):
    (a) every two points, by their distance;
    (b) every point against every drawn segment the figure does not put it
        on, where its foot falls within the segment, by its gap;
    (c) every point where two drawn segments on different straight lines
        meet, with their far ends, unless the figure puts the three on one
        line, by the bend.
    No other form is read: a figure's inside is read only through its
    points (note 73 P1, withdrawing note 71's reading (d)). Where a reading's
    three points are read as a declared relation in `figures` (from
    `declared_relations`), it is that relation and takes its one measure
    (note 74 Q1, note 83 R1-R2). No reading joins points of two figures in
    `apart` (note 83 R4). Fixed by the item alone: nothing a method draws
    enters it."""
    m, segs_, lines = item_figure(givens, answer)
    s_ = figure_scale(givens)
    on_one = lambda *xs: any(set(xs) <= L for L in lines)
    out = []
    ks = sorted(m)
    named = [k for k in ks if k.isascii()]     # an extent's far end is no point
    apart = apart or {}
    split = lambda *xs: len({apart[x] for x in xs if x in apart}) > 1

    # the reading's other boundary: two of its points at one place (note 65 K3)
    near = lambda *xs: min(apart_deg(m[u], m[v], s_) for u, v in itertools.combinations(xs, 2))

    held_rel = [(pts_, meas(m)) for R, pts_, meas, what in figures]
    held_pars = [x for v in givens.values() for x in pars_of(v)]

    def relation(xs):
        """The declared relation the three points are read as: an exact
        relation first, then one read through the points the statement
        constructs on its lines and what the figure holds (note 83 R2)."""
        xs = set(xs)
        for R, pts_, meas, what in figures:
            if xs == R:
                return meas(m), what
        old_ = {k: READING.get(k) for k in ("relations", "pars")}
        READING.update(relations=held_rel, pars=held_pars)
        try:
            r, gate = _relation_through(sorted(xs), m, lines, s_)
        finally:
            READING.update(old_)
        return (r, "a declared relation, through what the figure holds", gate) if r is not None else None
    for i, a in enumerate(named):
        for b in named[:i]:
            if not split(a, b):
                out.append((apart_deg(m[a], m[b], s_), f"{b} and {a} at one place"))
    for X in named:
        for a, b in segs_:
            if X in (a, b) or on_one(X, a, b) or split(X, a, b):
                continue
            u = sub(m[b], m[a])
            t_ = dot(sub(m[X], m[a]), u) / dot(u, u)
            if 0 < t_ < 1:
                r = relation((X, a, b))
                if r:
                    out.append((r[0], f"{X} on {a}{b} ({r[1]})"))
                    if len(r) > 2:
                        RELATION_LOG.append((off_line_deg(m[X], m[a], m[b], s_), min(r[0], r[2], near(X, a, b)), f"{X} on {a}{b}"))
                else:
                    out.append((off_line_deg(m[X], m[a], m[b], s_), f"{X} on {a}{b}"))
    # the arms from each point along the drawn segments through it, to every
    # other point the figure puts on that segment (note 65 K3: a bend beside
    # a short arm is read on that arm)
    arms = {}
    for a, b in segs_:
        on_seg = [K for K in ks if K in (a, b) or (on_one(K, a, b) and dot(sub(m[a], m[K]), sub(m[b], m[K])) < 0)]
        for K in on_seg:
            for e in on_seg:
                if e != K:
                    arms.setdefault(K, set()).add((e, a + b))
    for K, A_ in arms.items():
        A_ = sorted(A_)
        for i, (x, sx) in enumerate(A_):
            for y, sy in A_[:i]:
                if x == y or on_one(*sx, *sy) or on_one(x, K, y) or split(x, K, y):
                    continue
                r = relation((x, K, y))
                if r:
                    out.append((r[0], f"{x}{K}{y} a triangle ({r[1]})"))
                    if len(r) > 2:
                        RELATION_LOG.append((bend_deg(m[x], m[K], m[y], s_), min(r[0], r[2], near(x, K, y)), f"{x}{K}{y} a triangle"))
                else:
                    out.append((bend_deg(m[x], m[K], m[y], s_), f"{x}{K}{y} a triangle"))
    return out


def snap_move(before, after, s):
    """The move of a snap (note 65 K2): the points of the item's figure
    before and after, matched by the similarity that minimises the sum of
    the squared distances (position, turn and scale are free), and each
    point's remaining displacement measured by note 61 F4 at the figure's
    scale `s`. Returns (degrees, the point that moves most)."""
    ks = [k for k in before if k in after]
    if not ks:
        return 0.0, None
    z = [complex(*before[k]) for k in ks]
    w = [complex(*after[k]) for k in ks]
    zc, wc = sum(z) / len(z), sum(w) / len(w)
    den = sum(abs(x - zc) ** 2 for x in z)
    a = sum((x - zc).conjugate() * (y - wc) for x, y in zip(z, w)) / den if den > 0 else 1
    best = (0.0, None)
    for k, x, y in zip(ks, z, w):
        d = gap_deg(abs(a * (x - zc) + wc - y), s * abs(a) if a else s)
        if d > best[0]:
            best = (d, k)
    return best


def _gap_deg(gap):
    return gap_deg(gap, READING["scale"] or 1.0)


def _read(kind, deg, at=()):
    """Log a co-exact reading, its distance from its boundary in degrees, and
    the places of the points it reads."""
    if READING["log"] is not None:
        READING["log"].append((kind, deg, tuple(at)))


def relation_held(names_):
    """The measure of the declared relation the named points are read as, at
    the given figure, where they are among its points (note 83 R2: a reading
    of a relation's points and the points the statement constructs on its
    lines is that relation); None where none applies."""
    rs = READING.get("relations") or []
    hit = [v for pts_, v in rs if set(names_) <= pts_]
    return max(hit) if hit else None


def relations_at(givens, family):
    """READING's "relations" for a given figure: each declared relation's
    points read as one, and its measure there (note 83 R1-R2)."""
    if not family:
        return []
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    return [(pts_, meas(m)) for R, pts_, meas, what in declared_relations(givens, family)]


def _alike(L):
    """A held line (a set of names), and each line the trace holds parallel
    to it."""
    out = [set(L)]
    for x, y in READING.get("pars") or []:
        if set(x) <= set(L):
            out.append(set(y))
        elif set(y) <= set(L):
            out.append(set(x))
    return out


def pars_of(v):
    """The parallels a value states, as pairs of two-letter lines."""
    return [(f[1], f[2]) for f in facts_of(v) if f[0] == "par"]


def result_points(r):
    """The points a step's result makes, as point values: a point, or each
    point of a construction that makes several (MAKES)."""
    if is_point(r):
        return [r]
    if isinstance(r, dict) and isinstance(r.get("points"), dict):
        return [{"pt": k, "at": list(x)} for k, x in r["points"].items()]
    return []


def component(v, comp):
    """A step input's component: "#k" the k-th fact of the value, "#X" the
    point X of a construction that makes several points."""
    if comp.isdigit():
        return facts_of(v)[int(comp)]
    pts = {p["pt"]: p for p in result_points(v)}
    assert comp in pts, f"no point {comp} in {v}"
    return pts[comp]


def _off_line(p, q, r):
    """The distance of r from the straight line pq."""
    d = dist(p, q)
    return abs(cross(sub(q, p), sub(r, p))) / d if d > 0 else dist(p, r)


# The measures of note 64 J1-J2, one function for each form of relation or
# reading, in degrees at the scale s. Nothing drawn enters them.

def apart_deg(p, q, s):
    """A point at a point: F4 on their distance."""
    return gap_deg(dist(p, q), s)


def off_line_deg(p, a, b, s):
    """A point on a line: F4 on the point p's gap from the straight line ab."""
    return gap_deg(_off_line(a, b, p), s)


def bend_deg(p, q, r, s):
    """Three points on one line, none of them named as on the line of the
    other two: the bend θ at the middle point (the vertex of the largest
    angle), read on the shorter arm a: asin(a·sin θ / s)."""
    pts = (p, q, r)
    best = None
    for i in range(3):
        v, u, w = pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3]
        a, b = dist(v, u), dist(v, w)
        if a == 0 or b == 0:
            return 0.0
        c = max(-1.0, min(1.0, dot(sub(u, v), sub(w, v)) / (a * b)))
        ang = math.degrees(math.acos(c))
        if best is None or ang > best[0]:
            best = (ang, min(a, b))
    theta = 180.0 - best[0]
    return gap_deg(best[1] * math.sin(math.radians(theta)), s)


def relation_through(ns, m, lines, s_):
    """As `_relation_through`, its measure alone."""
    return _relation_through(ns, m, lines, s_)[0]


def _relation_through(ns, m, lines, s_):
    """The declared relation three named points are read as, through what the
    figure holds (note 83 R2): the relation of exactly those points, or of
    points they are on one line with exactly when it holds, by the held
    lines and the parallels in READING["pars"]; its measure, the largest
    where several apply, or None; and the least distance between two points
    whose being apart the equivalences used rely on (note 65 K3), for the
    grid's oracle."""
    if not READING.get("relations"):
        return None, 180.0
    rel = relation_held(ns)
    gate = 180.0
    for i in range(3):
        z, a, b = ns[i], ns[(i + 1) % 3], ns[(i + 2) % 3]
        # the third on a held line through the other two is the third with any
        # two points of that line apart (two points fix a line, R5)
        for L in lines:
            if a in L and b in L and z not in L:
                on = sorted(c for c in L if c in m)
                for u, v in itertools.combinations(on, 2):
                    if not within_margin(apart_deg(m[u], m[v], s_)):
                        r_ = relation_held({z, u, v})
                        if r_ is not None:
                            rel = r_ if rel is None else max(rel, r_)
            # z on a held line N that meets L at a point e apart from z: z is on
            # L exactly when N and L are one line, that is, when the two, or
            # lines the trace holds parallel to them, meeting, are one
                for N in lines:
                    if z not in N or N == L:
                        continue
                    for e in N & L:
                        if e == z or e not in m or within_margin(apart_deg(m[e], m[z], s_)):
                            continue
                        for N2 in _alike(N):
                            for L2 in _alike(L):
                                if not N2 & L2:
                                    continue
                                for w in N2 - L2:
                                    for u, v in itertools.combinations(sorted(L2), 2):
                                        r_ = relation_held({w, u, v})
                                        if r_ is not None:
                                            rel = r_ if rel is None else max(rel, r_)
                                            gate = min(gate, apart_deg(m[e], m[z], s_))
        for x, y in READING.get("pars") or []:
            for L, M in ((x, y), (y, x)):
                if set(L) == {a, b} and (z in M or any(set(M) <= L2 and z in L2 for L2 in lines)):
                    for e in (a, b):
                        if len(set(M) | {e}) == 3:
                            r_ = relation_held(set(M) | {e})
                            if r_ is not None:
                                rel = r_ if rel is None else max(rel, r_)
    return rel, gate


def _through_known_line(trip, ask, s_):
    """A reading of whether three points lie on one straight line, where two
    of them lie on a straight line the trace holds that does not hold the
    third, is the reading of whether the third lies on that line (two points
    fix a line). The trace's incidence names the pair on that line, so the
    relation is a point on a line, measured by the third point's gap from it
    (note 74 Q2, amending note 73 P2). Where the two points are within the
    margin of one place they do not fix a line to the reader: the reading is
    charged to their coincidence and measured by their distance (note 65
    K3). Every such line, and the reading in its own form, are one relation,
    read where it shows most: the largest of them. None where no line the
    trace holds applies."""
    k = READING.get("known")
    if k is None:
        return None
    m, lines = k
    ns = [place_of(x, m) for x in trip]
    if None in ns or len(set(ns)) < 3:
        return None
    best = None
    for i in range(3):
        z, a, b = ns[i], ns[(i + 1) % 3], ns[(i + 2) % 3]
        for L in lines:
            if a in L and b in L and z not in L:
                # the line is fixed to the reader by its two farthest-apart
                # points, where they are apart (note 83 R5)
                on = [c for c in L if c in m]
                far = max(((u, v) for u in on for v in on if u < v), key=lambda uv: dist(m[uv[0]], m[uv[1]]))
                if within_margin(apart_deg(m[far[0]], m[far[1]], s_)):
                    d = apart_deg(m[a], m[b], s_)
                else:
                    d = off_line_deg(m[z], m[far[0]], m[far[1]], s_)
                best = d if best is None else max(best, d)
                break
    # a declared relation the three are read as (note 83 R2)
    rel = relation_through(ns, m, lines, s_)
    if rel is not None:
        best = rel if best is None else max(best, rel)
    if best is None:
        return None
    x, a, b = trip if ask is None else [trip[i] for i in (ask, (ask + 1) % 3, (ask + 2) % 3)]
    if ask is not None and within_margin(apart_deg(a, b, s_)):
        # no gap from a line through a pair within the margin (note 83 R5)
        return max(best, apart_deg(a, b, s_))
    return max(best, bend_deg(x, a, b, s_) if ask is None else off_line_deg(x, a, b, s_))


def collinear(p, q, r, ask=None):
    """p, q, r on one straight line. Where the reading asks whether one of
    them (`ask`, its index 0-2) lies on the line of the other two, it is
    measured by that point's gap; where it asks whether the three make a
    triangle, by the bend (note 64 J2; trace review 10 M1)."""
    on = abs(cross(sub(q, p), sub(r, p))) < EPS * max(1.0, dist(p, q) * dist(p, r))
    if not on and READING["log"] is not None:
        s_ = READING["scale"] or 1.0
        held = _through_known_line((p, q, r), ask, s_)
        if held is not None:
            _read("off a line", held, (p, q, r))
        elif ask is None:
            _read("off a line", bend_deg(p, q, r, s_), (p, q, r))
        else:
            x, a, b = [(p, q, r)[i] for i in (ask, (ask + 1) % 3, (ask + 2) % 3)]
            _read("off a line", off_line_deg(x, a, b, s_), (p, q, r))
    if on and READING["log"] is not None and READING.get("known") is not None:
        # three named points on one line: an exact relation, so it must be a
        # datum, a construction's or a proved fact (note 61 F1-F2; trace
        # review 9 S6); one read off the figure is refused
        m, lines = READING["known"]
        ns = {place_of(x, m) for x in (p, q, r)}
        if None not in ns and len(ns) == 3 and not any(ns <= L for L in lines):
            _read("an exact incidence with no datum", 0.0, (p, q, r))
    return on


# The straight lines the trace knows its points to lie on (note 61 F2): the
# given segments and stated lines, and the lines each construction puts its
# point on. A set of point names on one straight line; two sets that share two
# points are one line.

def add_line(lines, names):
    s_ = set(names)
    if len(s_) < 2:
        return
    lines.append(s_)
    merged = True
    while merged:
        merged = False
        for i in range(len(lines)):
            for j in range(i):
                if len(lines[i] & lines[j]) >= 2:
                    lines[j] |= lines.pop(i)
                    merged = True
                    break
            if merged:
                break


def given_lines(givens):
    lines = []
    for v in givens.values():
        if isinstance(v, dict) and "seg" in v:
            add_line(lines, v["seg"])
        elif is_fact(v) and v[0] == "line":
            add_line(lines, v[1])
    return lines


def step_lines(rule, vals, result):
    """The straight lines a step puts points on: a line it draws, and the
    lines its new point lies on by construction."""
    out = []
    if isinstance(result, dict) and ("seg" in result or "ray" in result):
        out.append(set(result.get("seg") or result.get("ray")))
    # a straight line a proposition proves (I.14)
    out += [set(f[1]) for f in facts_of(result) if f[0] == "line"]
    if rule == "c.I42" and isinstance(result, dict) and isinstance(result.get("points"), dict):
        # E on BC, and F, G on the straight line through A parallel to BC
        E, F, G = result["points"]
        A, B, C = (v["pt"] for v in vals[:3])
        out += [{B, E, C}, {A, F, G}]
    if not is_point(result):
        return out
    n = result["pt"]
    for o in result.get("on") or []:
        if isinstance(o, dict) and ("seg" in o or "ray" in o):
            out.append(set(o.get("seg") or o.get("ray")) | {n})
    names_ = [v["pt"] for v in vals if is_point(v)]
    if rule == "c.I10":
        out.append({names_[0], names_[1], n})
    elif rule == "c.I12":
        out.append({names_[1], names_[2], n})
    elif rule in ("c.I3", "c.I3.on"):
        out.append({names_[0], names_[1], n})
    elif rule in FREE_ON:
        out.append({vals[FREE_ON[rule][0]]["pt"], n})
    return out


def order_on_line(names_, m):
    """Points on one straight line, in the order they lie along it."""
    a = m[names_[0]]
    far = max(names_, key=lambda n: dist(m[n], a))
    u = sub(m[far], a)
    ordered = sorted(names_, key=lambda n: dot(sub(m[n], a), u))
    return "".join(ordered)


def known_on(X, A, B):
    """Whether the trace knows X, A and B to lie on one straight line."""
    k = READING.get("known")
    return k is not None and any({X, A, B} <= L for L in k[1])


def between(p, b, q):
    """b strictly between p and q on one straight line."""
    on = collinear(p, b, q, ask=1)
    if on:
        _read("order on a line", _gap_deg(min(dist(p, b), dist(q, b))), (p, b, q))
    return on and dot(sub(p, b), sub(q, b)) < -EPS


def side(p, a, b):
    c = cross(sub(b, a), sub(p, a))
    if abs(c) >= EPS and READING["log"] is not None:
        # its boundary is p on the line ab, measured as that reading is
        # (note 64 J2; note 74 Q2)
        held = _through_known_line((a, b, p), 2, READING["scale"] or 1.0)
        _read("side of a line", _gap_deg(_off_line(a, b, p)) if held is None else held, (a, b, p))
    return 0 if abs(c) < EPS else (1 if c > 0 else -1)


def same_side(p, q, a, b):
    s1, s2 = side(p, a, b), side(q, a, b)
    return s1 != 0 and s1 == s2


def opposite_sides(p, q, a, b):
    s1, s2 = side(p, a, b), side(q, a, b)
    return s1 != 0 and s2 != 0 and s1 != s2


def triangle(p, q, r):
    # its boundary is the three points on one line, measured by the bend
    # (note 64 J2)
    return not collinear(p, q, r)


def inside_angle(y, x, v, z):
    """Ray VY strictly inside the angle XVZ (less than two right angles)."""
    return triangle(x, v, z) and same_side(y, z, v, x) and same_side(y, x, v, z)


def on_ray(e, v, a):
    """E on the ray from V through A (E != V)."""
    on = collinear(v, a, e, ask=2)
    if on:
        _read("side of a point", _gap_deg(dist(e, v)), (e, v, a))
    return on and dot(sub(a, v), sub(e, v)) > EPS


def reading_findings(givens, steps, family=None):
    """Run each step's production again and report every co-exact reading it
    makes within the margin of its boundary (note 62 G2). A supposition's
    figure cannot be drawn to scale (note 51), so its argument is not read."""
    import copy
    vals_of = {f"given:{k}": v for k, v in givens.items()}
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    lines = given_lines(givens)
    out = []
    old = dict(READING)
    READING["scale"] = figure_scale(givens)
    # the declared relations, where the family is known (note 83 R2); without
    # it the replay reads each relation by its own form, never more leniently
    READING["relations"] = relations_at(givens, family)
    pars = [x for v in givens.values() for x in pars_of(v)]
    try:
        for st in steps:
            vals = None
            READING["known"] = (dict(m), lines)
            READING["pars"] = list(pars)
            if st.get("kind") != "suppose" and st["rule"] in PRODUCTIONS:
                vals = []
                for ref in st["inputs"]:
                    ref, _, comp = str(ref).partition("#")
                    v = vals_of.get(ref)
                    vals.append(component(v, comp) if comp and v is not None else v)
                if all(v is not None for v in vals):
                    prod = PRODUCTIONS[st["rule"]]
                    READING["log"] = []
                    try:
                        if "run" in prod:
                            prod["run"](copy.deepcopy(vals))
                        elif "check" in prod:
                            prod["check"](copy.deepcopy(vals), st["result"])
                        elif "options" in prod:
                            prod["options"](copy.deepcopy(vals))
                    except Exception:
                        pass                           # the replay's other checks report it
                    for kind, deg, _ in READING["log"]:
                        if within_margin(deg):
                            out.append(f"step {st['id']} ({st['rule']}) reads {kind} {deg:.3f}° from its boundary")
                    READING["log"] = None
            vals_of[f"step:{st['id']}"] = r = st["result"]
            if st.get("kind") != "suppose":
                for p in result_points(r):
                    m[p["pt"]] = tuple(p["at"])
                pars += pars_of(r)
                for L in step_lines(st["rule"], [v for v in (vals or []) if v is not None], r):
                    add_line(lines, L)
    finally:
        READING.update(old)
    return out


def pts(vals, k):
    return [v for v in vals[:k] if is_point(v)]


def names(ps):
    return [p["pt"] for p in ps]


def xy(p):
    return tuple(p["at"])


def lines_match(f, m, l1, l2):
    """The parallel fact f is about the straight lines l1 and l2 (each a pair of
    point names), whatever points of those lines it is written with. Every
    point named must have its coordinates among the step's inputs."""
    if not (is_fact(f) and f[0] == "par"):
        return False
    L1, L2 = f[1], f[2]
    if not all(k in m for k in L1 + L2 + "".join(l1) + "".join(l2)):
        return False

    def on(L, pair):
        return all(collinear(m[L[0]], m[L[1]], m[k], ask=2) for k in pair)
    return (on(L1, l1) and on(L2, l2)) or (on(L1, l2) and on(L2, l1))


def extra_names(vals, k):
    """The points the parallels among the first k inputs are written with that
    are not among those inputs' points, in the order written, each once. A
    production registered with `extras=k` takes them after its k inputs; the
    step builder supplies them (they give those points' places and nothing
    else), as it supplies a triangle's vertices."""
    named = [x["pt"] for x in vals[:k] if is_point(x)]
    order = ""
    for x in vals[:k]:
        f = None if is_point(x) else one_fact(x)
        if f and f[0] == "par":
            order += f[1] + f[2]
    return [n for n in dict.fromkeys(order) if n not in named]


def extras(v, k):
    """The inputs from position k on are exactly extra_names(v, k)."""
    want = extra_names(v, k)
    assert len(v) == k + len(want)
    for x, p in zip(want, v[k:]):
        assert p["pt"] == x


# ---------------------------------------------------------------- productions

PRODUCTIONS = {}


def reg(pid, role, **kw):
    PRODUCTIONS[pid] = dict(role=role, **kw)


# ---- base: the drag interface's gestures (Postulates 1-3, marking points)

def _join(v):
    a, b = v
    assert is_point(a) and is_point(b) and a["pt"] != b["pt"]
    return {"seg": "".join(sorted(a["pt"] + b["pt"]))}


def _circle(v):
    c, p = v
    assert is_point(c) and is_point(p) and c["pt"] != p["pt"]
    return {"circle": [c["pt"], p["pt"]]}


def _produce(v):
    """Post. 2: produce a finite straight line AB, drawn already, beyond B.
    Inputs: the straight line AB, then A, B."""
    o, a, b = v
    assert is_point(a) and is_point(b) and a["pt"] != b["pt"]
    assert isinstance(o, dict) and o.get("seg") == "".join(sorted(a["pt"] + b["pt"])), "produce a drawn straight line"
    return {"ray": [a["pt"], b["pt"]]}


def _obj_pts(o, m):
    """The geometric object of a drawn thing: ('line', p, q, kind) or ('circle', c, r)."""
    if "seg" in o:
        a, b = o["seg"]
        return ("seg", m[a], m[b])
    if "ray" in o:
        a, b = o["ray"]
        return ("ray", m[a], m[b])
    if "circle" in o:
        c, p = o["circle"]
        return ("circle", m[c], dist(m[c], m[p]))
    raise ValueError(o)


def _on(obj, p):
    if obj[0] == "circle":
        return abs(dist(obj[1], p) - obj[2]) < 1e-6
    a, b = obj[1], obj[2]
    if not collinear(a, b, p, ask=2):
        return False
    t = dot(sub(p, a), sub(b, a)) / dot(sub(b, a), sub(b, a))
    return t > -1e-9 and (obj[0] == "ray" or t < 1 + 1e-9)


def _mark_check(v, r):
    """Mark a point where two drawn objects meet (the player taps it). The
    point records the two objects it was marked on ("on")."""
    if not (is_point(r) and len(v) >= 2):
        return False
    m = coords(v[2:])
    o1, o2 = v[0], v[1]
    for o in (o1, o2):
        for k in (o.get("seg") or o.get("ray") or o.get("circle") or []):
            if k not in m:
                return False
    p = xy(r)
    if place_of(p, m) is not None:
        return False                         # one name, one place
    return (_on(_obj_pts(o1, m), p) and _on(_obj_pts(o2, m), p) and r["pt"] not in m
            and r.get("on") == [o1, o2])


def _point_on_check(v, r):
    """Take any point on a drawn object (or anywhere, with no object). A point
    taken on an object records it ("on")."""
    if not is_point(r):
        return False
    if not v:
        return True
    m = coords(v[1:])
    if place_of(xy(r), m) is not None:
        return False                         # one name, one place
    return r["pt"] not in m and _on(_obj_pts(v[0], m), xy(r)) and r.get("on") == [v[0]]


# Postulates 1-3 are taught by every Book I source, and the collected base list is empty
# (domain/collect/base.json), so drawing is a skill like any other (P "Where the graph starts")
reg("g.join", "execute", arity=2, run=_join, gesture="join")
reg("g.circle", "execute", arity=2, run=_circle, gesture="circle")
reg("g.produce", "execute", arity=3, run=_produce, gesture="produce")
reg("g.mark", "execute", arity=None, check=_mark_check, gesture="mark",
    base="marking where two drawn objects meet; which meeting point is needed is a separate step")
reg("g.point", "execute", arity=None, check=_point_on_check, gesture="point",
    base="taking a point on a drawn object; where it is needed is a separate step")


# ---- reading the figure: where points lie (recognitions)

def _seg_sum(v):
    """B between A and C: AC is AB, BC together. Where the straight line through A, B and C is one a proposition
    proved, that fact is cited last."""
    a, b, c = v[:3]
    A, B, C = names(v[:3])
    _on_proved_line(v, 3, A + B + C)
    assert between(xy(a), xy(b), xy(c))
    return eq([seg(A, C)], [seg(A, B), seg(B, C)])


def _ang_sum(v):
    """Y inside the angle XVZ: the angle XVZ is the angles XVY, YVZ together."""
    x, vv, z, y = v
    assert inside_angle(xy(y), xy(x), xy(vv), xy(z))
    X, V, Z, Y = names(v)
    return eq([ang(X, V, Z)], [ang(X, V, Y), ang(Y, V, Z)])


def _on_proved_line(v, k, want):
    """The inputs after the first k: none, or the fact that the points `want` lie on one straight line a
    proposition proved (I.14, or a supposition denied), which a reading along that line cites (a step reads a
    proved line only by citing it, note 61 F2), as fig.par_on_line and I.13 do."""
    assert len(v) in (k, k + 1), f"{k} points, then at most the straight line they lie on"
    if len(v) == k + 1:
        f = one_fact(v[k])
        assert f is not None and f[0] == "line" and set(want) <= set(f[1]), "not the straight line the reading is along"


def _same_angle(v):
    """E on the ray BA: the angle EBC is the angle ABC. Where the straight line through B, A and E is one a
    proposition proved, that fact is cited last."""
    a, b, c, e = v[:4]
    A, B, C, Ee = names(v[:4])
    _on_proved_line(v, 4, A + B + Ee)
    assert on_ray(xy(e), xy(b), xy(a)) and triangle(xy(a), xy(b), xy(c))
    return eq([ang(A, B, C)], [ang(Ee, B, C)])


def _whole_part_seg(v):
    a, b, c = v
    assert between(xy(a), xy(b), xy(c))
    A, B, C = names(v)
    return gt([seg(A, C)], [seg(A, B)])


def _whole_part_ang(v):
    x, vv, z, y = v
    assert inside_angle(xy(y), xy(x), xy(vv), xy(z))
    X, V, Z, Y = names(v)
    return gt([ang(X, V, Z)], [ang(X, V, Y)])


def _area_split_tri(v):
    """D on the side BC of the triangle ABC: the triangle is the triangles ABD, ADC. Where the straight line
    through B, D and C is one a proposition proved, that fact is cited last."""
    a, b, c, d = v[:4]
    A, B, C, D = names(v[:4])
    _on_proved_line(v, 4, B + C + D)
    assert between(xy(b), xy(d), xy(c)) and triangle(xy(a), xy(b), xy(c))
    return eq([tri(A, B, C)], [tri(A, B, D), tri(A, D, C)])


def _area_split_quad(v):
    """A diagonal or a cut splits a rectilineal figure: inputs are the figure's
    vertices in order, then the cut's two ends (each a vertex or a point on a side)."""
    *poly, p, q = v
    P = [xy(x) for x in poly]
    n = len(P)
    assert n >= 3
    # convexity and the cut's ends on the boundary
    sgn = {side(P[(i + 2) % n], P[i], P[(i + 1) % n]) for i in range(n)}
    assert sgn in ({1}, {-1})
    names_ = [x["pt"] for x in poly]

    def where(pt):
        if pt["pt"] in names_:
            return ("v", names_.index(pt["pt"]))
        for i in range(n):
            if between(P[i], xy(pt), P[(i + 1) % n]):
                return ("e", i)
        raise AssertionError("cut end not on the figure")
    wp, wq = where(p), where(q)
    # a cut joins two points of the boundary that are not on one side: its
    # middle lies strictly inside the (convex) figure
    mid = ((xy(p)[0] + xy(q)[0]) / 2, (xy(p)[1] + xy(q)[1]) / 2)
    # the reading is that the cut runs inside the figure; its boundary is the
    # cut along a side, both ends on that side's line, so it is measured by
    # the end farther from the line (the midpoint is only the test)
    log, READING["log"] = READING["log"], None
    try:
        inside = {side(mid, P[i], P[(i + 1) % n]) for i in range(n)} == sgn
    finally:
        READING["log"] = log
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        # each end's place off the side's line, measured as that reading is
        # (note 74 Q2)
        held = [_through_known_line((a, b, xy(e)), 2, READING["scale"] or 1.0) for e in (p, q)]
        _read("a cut inside the figure", max(_gap_deg(_off_line(a, b, xy(e))) if h is None else h for e, h in zip((p, q), held)),
              (a, b, xy(p), xy(q)))
    assert inside, "the cut lies along a side"
    # walk the boundary from p to q and back
    def walk(w1, pt1, w2, pt2):
        out = [pt1["pt"]]
        i = w1[1] if w1[0] == "v" else w1[1]
        k = (i + 1) % n
        for _ in range(n + 1):
            if w2[0] == "v" and k == w2[1]:
                break
            if w2[0] == "e" and k == (w2[1] + 1) % n and (w1 != w2):
                out.append(pt2["pt"])
                return out
            out.append(names_[k])
            k = (k + 1) % n
        else:
            raise AssertionError("the walk did not reach the other end")
        out.append(pt2["pt"])
        return out
    side1 = walk(wp, p, wq, q)
    side2 = walk(wq, q, wp, p)
    assert len(side1) >= 3 and len(side2) >= 3

    def area(ns):
        return tri(*ns) if len(ns) == 3 else quad(*ns)
    return eq([area(names_)], [area(side1), area(side2)])


def _par_on_line(v):
    """E on the straight line PK, which is parallel to AB: PE is parallel to AB
    (the same straight line). Inputs: the parallel PK to AB, then P, K, E, and,
    where a proposition proved that P, K, E are on one straight line (I.14),
    that fact (a step reads a proved line only by citing it, as I.13 cites a
    supposed one)."""
    f = one_fact(v[0])
    p, k, e = v[1:4]
    if len(v) == 5:
        assert one_fact(v[4]) is not None and one_fact(v[4])[0] == "line" and \
            {x["pt"] for x in (p, k, e)} <= set(one_fact(v[4])[1]), "not the straight line through P, K, E"
    else:
        assert len(v) == 4
    P_, K, E_ = names(v[1:4])
    assert f[0] == "par" and "".join(sorted(P_ + K)) in (f[1], f[2])
    other = f[2] if "".join(sorted(P_ + K)) == f[1] else f[1]
    assert collinear(xy(p), xy(k), xy(e), ask=2) and dist(xy(p), xy(e)) > EPS
    return par(P_ + E_, other)


reg("fig.par_on_line", "recognize", arity=None, run=_par_on_line)
reg("fig.seg_sum", "recognize", arity=None, run=_seg_sum)
reg("fig.ang_sum", "recognize", arity=4, run=_ang_sum)
reg("fig.same_angle", "recognize", arity=None, run=_same_angle)
reg("fig.area_split_tri", "recognize", arity=None, run=_area_split_tri)
reg("fig.area_split", "recognize", arity=None, run=_area_split_quad)

# Simson's Axiom 9: the whole is greater than its part.
reg("ax.whole_part_seg", "infer", arity=3, run=_whole_part_seg)
reg("ax.whole_part_ang", "infer", arity=4, run=_whole_part_ang)


# ---- the axioms (common notions) on facts

def _trans(v):
    """Axiom 1: things equal to the same thing are equal to one another."""
    f, g = one_fact(v[0]), one_fact(v[1])
    a, b = eq_sides_of(f)
    c, d = eq_sides_of(g)
    for x, y in ((a, b), (b, a)):
        for z, w in ((c, d), (d, c)):
            if y == z and x != w:
                return eq(x, w)
    raise AssertionError("no common term")


def _msub(a, b):
    a = list(a)
    for t in b:
        a.remove(t)
    return a


def _add_options(v):
    """Axiom 2: if equals be added to equals, the wholes are equal. Either side
    of the second equality may be added to either side of the first, so the
    learner says which by the result written; every pairing is an option."""
    f, g = one_fact(v[0]), one_fact(v[1])
    a, b = eq_sides_of(f)
    c, d = eq_sides_of(g)
    opts = []
    for x, y in ((c, d), (d, c)):
        r = eq(a + x, b + y)
        if r not in opts:
            opts.append(r)
    return opts


def _subtract_options(v):
    """Axiom 3: if equals be taken from equals, the remainders are equal.
    The first fact is the wholes, the second the parts taken away; every way
    of taking the parts from the wholes is an option."""
    f, g = one_fact(v[0]), one_fact(v[1])
    a, b = eq_sides_of(f)
    c, d = eq_sides_of(g)
    opts = []
    for x, y in ((c, d), (d, c)):
        try:
            ra, rb = _msub(a, x), _msub(b, y)
        except ValueError:
            continue
        if ra and rb and eq(ra, rb) not in opts:
            opts.append(eq(ra, rb))
    assert opts, "the parts are not in the wholes"
    return opts


def _halves(v):
    """Axiom 7: things which are halves of the same, or of equals, are equal."""
    return _halving(v, "=")


def _halves_unequal(v):
    """Of two unequal things the halves are unequal in the same order. Not an
    axiom of Simson's list: it follows from Axiom 6 (doubles of equals are
    equal) and the whole being greater than its part, so it is its own rule
    (trace review 1, M1)."""
    return _halving(v, ">")


def _halving(v, want):
    f = one_fact(v[0])
    assert is_fact(f) and f[0] in ("=", ">") and len(f) == 3, "not an equality or an inequality"
    rel, a, b = f[0], f[1], f[2]
    assert rel == want and len(a) % 2 == 0 and len(b) % 2 == 0
    ha, hb = a[::2], b[::2]
    assert sorted(ha + ha) == a and sorted(hb + hb) == b
    return eq(ha, hb) if rel == "=" else gt(ha, hb)


def _doubles(v):
    """Axiom 6: doubles of equals are equal."""
    f = one_fact(v[0])
    a, b = eq_sides_of(f)
    return eq(a + a, b + b)


def _subst_options(v):
    """Equals may stand for equals: in the first fact, put Y for X, where X = Y.
    X is a whole side of the second fact; it must occur in the first. Either side
    of the second fact may be the one put out, so the learner says which by the
    result written; every reading that applies is an option."""
    f, g = one_fact(v[0]), one_fact(v[1])
    assert f is not None and f[0] in ("=", ">"), "equals stand for equals in an equation or an inequality"
    x, y = eq_sides_of(g)
    opts = []
    for X, Y in ((x, y), (y, x)):
        out = []
        done = False
        for part in f[1:]:
            if not done:
                try:
                    rest = _msub(part, X)
                    out.append(sorted(rest + Y))
                    done = True
                    continue
                except ValueError:
                    pass
            out.append(part)
        if done:
            res = [f[0], *out]
            if res[0] == "=":
                if res[1] == res[2]:
                    continue
                r = eq(res[1], res[2])
            else:
                r = gt(res[1], res[2])
            if r not in opts:
                opts.append(r)
    assert opts, "nothing to put in place of"
    return opts


def _ineq_add(v):
    """If a greater be added to a greater, or to an equal, the whole is greater."""
    f, g = one_fact(v[0]), one_fact(v[1])
    assert f[0] == ">" and g[0] in (">", "=")
    if g[0] == "=":
        # the equal may be written either way round
        return gt(f[1] + g[1], f[2] + g[2])
    return gt(f[1] + g[1], f[2] + g[2])


def _ineq_trans(v):
    """A > B and B > C (or B = C): A > C."""
    f, g = one_fact(v[0]), one_fact(v[1])
    assert f[0] == ">"
    if g[0] == ">":
        assert f[2] == g[1]
        return gt(f[1], g[2])
    c, d = eq_sides_of(g)
    for x, y in ((c, d), (d, c)):
        if f[2] == x:
            return gt(f[1], y)
        if f[1] == x:
            return gt(y, f[2])
    raise AssertionError("no common term")


def _ineq_sub(v):
    """If equals be taken from unequals, the remainders are unequal."""
    f, g = one_fact(v[0]), one_fact(v[1])
    assert f[0] == ">"
    c, d = eq_sides_of(g)
    for x, y in ((c, d), (d, c)):
        try:
            ra, rb = _msub(f[1], x), _msub(f[2], y)
        except ValueError:
            continue
        if ra and rb:
            return gt(ra, rb)
    raise AssertionError("the equals are not in the unequals")


reg("ax.trans", "infer", arity=2, run=_trans)
reg("ax.add", "infer", arity=2, options=_add_options, check=lambda v, r: r in _add_options(v))
reg("ax.subtract", "infer", arity=2, options=_subtract_options,
    check=lambda v, r: r in _subtract_options(v))
reg("ax.halves", "infer", arity=1, run=_halves)
reg("ax.halves_unequal", "infer", arity=1, run=_halves_unequal)
reg("ax.doubles", "infer", arity=1, run=_doubles)
reg("ax.subst", "infer", arity=2, options=_subst_options,
    check=lambda v, r: r in _subst_options(v))
reg("ax.add_unequal", "infer", arity=2, run=_ineq_add)
reg("ax.trans_unequal", "infer", arity=2, run=_ineq_trans)
reg("ax.subtract_unequal", "infer", arity=2, run=_ineq_sub)


# ---- definitions

def _circle_radii(v):
    """Def. 15: straight lines from the centre to the circumference are equal.
    Inputs: the circle, then the centre, the point it was drawn through, and a
    point marked or taken on that circle (one whose "on" names it: a point that
    only measures the right distance is not on the circle by any step)."""
    c_obj, c, p, q = v
    assert c_obj.get("circle") == [c["pt"], p["pt"]]
    assert c_obj in q.get("on", []) and q["pt"] != p["pt"]
    return eq([seg(c["pt"], p["pt"])], [seg(c["pt"], q["pt"])])


def _def_kind(kind):
    def out(f):
        return f[0] == kind and len(f) == 2
    return out


def _square_parts(name):
    a, b, c, d = name
    sides = [seg(a, b), seg(b, c), seg(c, d), seg(d, a)]
    angles = [ang(d, a, b), ang(a, b, c), ang(b, c, d), ang(c, d, a)]
    return sides, angles


def _def_square_options(v):
    """Def. 30: a square has all its sides equal and all its angles right angles.
    The results: each equality of two sides, each angle a right angle."""
    f = one_fact(v[0])
    assert f and f[0] == "sq"
    sides, angles = _square_parts(f[1])
    return [eq([x], [y]) for x in sides for y in sides if x < y] + [eq([x], ["R"]) for x in angles]


def _def_parallelogram_options(v):
    """A parallelogram is a four-sided figure whose opposite sides are parallel.
    A figure kind carries only what its own definition says: a square (Def. 30)
    or a rhombus (Def. 32) is not a parallelogram by definition (that a square's
    opposite sides are parallel is a theorem)."""
    f = one_fact(v[0])
    assert f and f[0] == "pg"
    a, b, c, d = f[1]
    return [par(a + b, c + d), par(a + d, b + c)]


def _def_rhombus_options(v):
    """Def. 32: a rhombus has all its sides equal."""
    f = one_fact(v[0])
    assert f and f[0] in ("rh", "sq")
    sides, _ = _square_parts(f[1])
    return [eq([x], [y]) for x in sides for y in sides if x < y]


def _is_square(v):
    """Def. 30, read the other way: a four-sided figure with its four sides equal
    and its four angles right angles is a square. Inputs: the four vertices in
    order, then facts giving three side equalities and four right angles."""
    ps, fs = v[:4], v[4:]
    A, B, C, D = names(ps)
    P = [xy(p) for p in ps]
    sgn = {side(P[(i + 2) % 4], P[i], P[(i + 1) % 4]) for i in range(4)}
    assert sgn in ({1}, {-1})
    sides, angles = _square_parts(A + B + C + D)
    have = []
    for x in fs:
        have += facts_of(x)
    # sides: the equalities must link all four sides
    groups = {s: {s} for s in sides}
    for f in have:
        e = eq_sides(f)
        if e and single(e[0]) in groups and single(e[1]) in groups:
            u = groups[single(e[0])] | groups[single(e[1])]
            for s in u:
                groups[s] = u
    assert all(len(groups[s]) == 4 for s in sides)
    for a_ in angles:
        assert eq([a_], ["R"]) in have
    return ["sq", fig_name("sq", A + B + C + D)]


def _is_parallelogram(v):
    """Def.: a four-sided figure whose opposite sides are parallel is a parallelogram."""
    ps, f1, f2 = v[:4], one_fact(v[4]), one_fact(v[5])
    A, B, C, D = names(ps)
    extras(v, 6)
    m = coords(v)
    P = [xy(p) for p in ps]
    sgn = {side(P[(i + 2) % 4], P[i], P[(i + 1) % 4]) for i in range(4)}
    assert sgn in ({1}, {-1})
    pairs = [((A, B), (C, D)), ((A, D), (B, C))]
    assert (lines_match(f1, m, *pairs[0]) and lines_match(f2, m, *pairs[1])) or \
        (lines_match(f1, m, *pairs[1]) and lines_match(f2, m, *pairs[0]))
    return ["pg", fig_name("pg", A + B + C + D)]


reg("def.circle", "infer", arity=None, run=lambda v: _circle_readings(v))
reg("def.square", "infer", arity=1, options=_def_square_options, check=lambda v, r: r in _def_square_options(v))
reg("def.square_from", "infer", arity=None, run=_is_square)
reg("def.parallelogram", "infer", arity=1, options=_def_parallelogram_options,
    check=lambda v, r: r in _def_parallelogram_options(v))
reg("def.parallelogram_from", "infer", arity=None, extras=6, run=_is_parallelogram)
reg("def.rhombus", "infer", arity=1, options=_def_rhombus_options, check=lambda v, r: r in _def_rhombus_options(v))


# ---- propositions used as rules (inferences)

def _tri_of(*ts):
    return set("".join(letters(t) for t in ts))


def _match_sides(f):
    e = eq_sides(f)
    assert e
    x, y = single(e[0]), single(e[1])
    assert x and y
    return x, y


def _I4(v):
    """I.4: two sides and the included angle equal: the bases are equal, the
    remaining angles equal each to each, and the triangles equal."""
    s1, s2 = one_fact(v[0]), one_fact(v[1])
    assert two_sides(s1, s2)
    an = one_fact(v[2])
    sides = [_match_sides(s1), _match_sides(s2)]
    g1, g2 = _match_sides(an)
    assert g1.startswith("a:") and g2.startswith("a:")
    for G, H in ((g1, g2), (g2, g1)):
        X, V, Y = letters(G)
        U, W, Z = letters(H)
        for X2, Y2 in ((U, Z), (Z, U)):
            want = {tuple(sorted([seg(V, X), seg(W, X2)])), tuple(sorted([seg(V, Y), seg(W, Y2)]))}
            if {tuple(sorted(p)) for p in sides} == want:
                return [eq([seg(X, Y)], [seg(X2, Y2)]),
                        eq([ang(V, X, Y)], [ang(W, X2, Y2)]),
                        eq([ang(V, Y, X)], [ang(W, Y2, X2)]),
                        eq([tri(V, X, Y)], [tri(W, X2, Y2)])]
    raise AssertionError("not two sides and the included angle")


def _I5(v):
    """I.5: the angles at the base of an isosceles triangle are equal.
    Input: AB = AC; result: the angle ABC equals the angle ACB."""
    f = one_fact(v[0])
    x, y = _match_sides(f)
    common = set(letters(x)) & set(letters(y))
    assert len(common) == 1 and x != y
    A = common.pop()
    B = letters(x).replace(A, "")
    C = letters(y).replace(A, "")
    return eq([ang(A, B, C)], [ang(A, C, B)])


def _I5_under_tri(v):
    """The triangle I.5.under speaks of: the points of its equality of sides."""
    f = one_fact(v[0])
    x, y = _match_sides(f)
    return ["".join(sorted(set(letters(x)) | set(letters(y))))]


def _I5_under(v):
    """I.5, its second conclusion: the sides AB, AC of an isosceles triangle produced
    beyond B and C to D and E, the angles under the base, CBD and BCE, are equal.
    Inputs: AB = AC, D, E, then the triangle's vertices (as I.5's follow its fact);
    result: the angle CBD equals the angle BCE."""
    f = one_fact(v[0])
    d, e = v[1], v[2]
    assert is_point(d) and is_point(e) and all(is_point(p_) for p_ in v[3:]) and len(v) == 6
    x, y = _match_sides(f)
    common = set(letters(x)) & set(letters(y))
    assert len(common) == 1 and x != y
    A = common.pop()
    B = letters(x).replace(A, "")
    C = letters(y).replace(A, "")
    at = {p_["pt"]: xy(p_) for p_ in v[3:]}
    assert set(at) == {A, B, C} and triangle(at[A], at[B], at[C])
    D, E = d["pt"], e["pt"]
    if not (between(at[A], at[B], xy(d)) and between(at[A], at[C], xy(e))):
        D, E, d, e = E, D, e, d
    assert between(at[A], at[B], xy(d)) and between(at[A], at[C], xy(e)), "D and E are not on AB, AC produced beyond the base"
    return eq([ang(C, B, D)], [ang(B, C, E)])


def _I6(v):
    """I.6: if two angles of a triangle are equal, the sides opposite them are equal.
    Input: the angle ABC equals the angle ACB; result AB = AC."""
    f = one_fact(v[0])
    x, y = _match_sides(f)
    assert x.startswith("a:") and y.startswith("a:")
    for p in (x, y):
        q = y if p == x else x
        P0, B, P2 = letters(p)
        Q0, C, Q2 = letters(q)
        if B != C and C in (P0, P2) and B in (Q0, Q2):
            A = ({P0, P2} - {C}).pop()
            if A in (Q0, Q2) and A not in (B, C):
                return eq([seg(A, B)], [seg(A, C)])
    raise AssertionError("not two angles of one triangle at the base")


def _I8(v):
    """I.8: two sides equal to two sides each to each, and the bases equal: the
    angles contained by the equal sides are equal. Inputs: the two side
    equalities, then the bases' equality; result the angles opposite the bases."""
    assert two_sides(one_fact(v[0]), one_fact(v[1]))
    (p1, q1), (p2, q2), (b1, b2) = (_match_sides(one_fact(x)) for x in v)
    for P1, Q1 in ((p1, q1), (q1, p1)):
        for P2, Q2 in ((p2, q2), (q2, p2)):
            for B1, B2 in ((b1, b2), (b2, b1)):
                c1 = set(letters(P1)) & set(letters(P2))
                c2 = set(letters(Q1)) & set(letters(Q2))
                if len(c1) != 1 or len(c2) != 1:
                    continue
                A, D = c1.pop(), c2.pop()
                X, Y = letters(P1).replace(A, ""), letters(P2).replace(A, "")
                U, W = letters(Q1).replace(D, ""), letters(Q2).replace(D, "")
                if B1 == seg(X, Y) and B2 == seg(U, W) and len({A, X, Y}) == 3 and len({D, U, W}) == 3:
                    return eq([ang(X, A, Y)], [ang(U, D, W)])
    raise AssertionError("not two sides and the bases of two triangles")


def line_fact(c, b, d):
    """A positional fact: C, B, D in one straight line, B between C and D
    (note 52). An input as a supposed fact inside a scope, or as a given:
    the statement's or the snap's stated straight line (note 61 F2)."""
    return ["line", c + b + d]


POSITIONAL_FACTS = {"line"}



def _I13(v):
    """I.13: AB standing on CD at B (C, B, D in one straight line): the angles
    ABC, ABD together equal two right angles. A fifth input, the fact that C,
    B, D are in one straight line, is a scope's supposition (note 52) or a
    given; without it the straight line is one the trace knows (a given or a
    construction's, note 61 F2) and its order is read off the figure."""
    a, b, c, d = v[:4]
    A, B, C, D = names(v[:4])
    if len(v) == 5:
        assert v[4] in (line_fact(C, B, D), line_fact(D, B, C)), "not the supposed straight line"
    else:
        assert len(v) == 4 and between(xy(c), xy(b), xy(d))
    assert not collinear(xy(c), xy(b), xy(a), ask=2) and not collinear(xy(b), xy(d), xy(a), ask=2)
    return eq([ang(A, B, C), ang(A, B, D)], ["R", "R"])


def _I15(v):
    """I.15: AB and CD cut at E: the vertical angles AEC, BED are equal. Where AEB or CED is a straight line a
    proposition proved (I.14), not a drawn one, the step cites it, as I.13 does (note 61 F2)."""
    a, b, c, d, e = v[:5]
    A, B, C, D, Ee = names(v[:5])
    for f in v[5:]:
        f = one_fact(f)
        assert f is not None and f[0] == "line" and set(f[1]) in ({A, Ee, B}, {C, Ee, D}), "not one of the straight lines"
    assert between(xy(a), xy(e), xy(b)) and between(xy(c), xy(e), xy(d))
    assert not collinear(xy(a), xy(b), xy(c), ask=2)
    return eq([ang(A, Ee, C)], [ang(B, Ee, D)])


def _I16(v):
    """I.16: BC of the triangle ABC produced to D: the exterior angle ACD is
    greater than each interior opposite angle. Inputs A, B, C, D; result the pair."""
    a, b, c, d = v
    assert between(xy(b), xy(c), xy(d)) and triangle(xy(a), xy(b), xy(c))
    A, B, C, D = names(v)
    return [gt([ang(A, C, D)], [ang(B, A, C)]), gt([ang(A, C, D)], [ang(A, B, C)])]


def _I18(v):
    """I.18: the greater side of a triangle has the greater angle opposite it.
    Input AC > AB; result the angle ABC > the angle ACB."""
    f = one_fact(v[0])
    assert f[0] == ">"
    x, y = single(f[1]), single(f[2])
    assert x and y and x.startswith("s:") and y.startswith("s:")
    common = set(letters(x)) & set(letters(y))
    assert len(common) == 1
    A = common.pop()
    C = letters(x).replace(A, "")
    B = letters(y).replace(A, "")
    return gt([ang(A, B, C)], [ang(A, C, B)])


def _I19(v):
    """I.19: the greater angle of a triangle has the greater side opposite it.
    Input the angle ABC > the angle ACB; result AC > AB."""
    f = one_fact(v[0])
    assert f[0] == ">"
    x, y = single(f[1]), single(f[2])
    assert x and y and x.startswith("a:") and y.startswith("a:")
    p, B, q = letters(x)
    r, C, s = letters(y)
    assert B != C and C in (p, q) and B in (r, s)
    A = ({p, q} - {C}).pop()
    assert A in (r, s)
    return gt([seg(A, C)], [seg(A, B)])


def _I20(v):
    """I.20: any two sides of a triangle are together greater than the third.
    Inputs A, B, C; result AB, BC together greater than AC."""
    a, b, c = v
    assert triangle(xy(a), xy(b), xy(c))
    A, B, C = names(v)
    return gt([seg(A, B), seg(B, C)], [seg(A, C)])


def _I26(v, case=None):
    """I.26: two angles and one side equal (the side between them, case "asa", or opposite
    equal angles, case "aas"): the triangles are equal in all respects. Inputs: two angle
    equalities, one side equality, then the six vertices in correspondence."""
    ps = v[3:]

    def angle_pair(x):
        """An equality of one angle with one angle of another triangle: the
        shape every reading below requires, checked before the next input is
        read so that a wrong binding is refused early."""
        f = one_fact(x)
        t = (single(f[1]), single(f[2]))
        assert all(isinstance(a, str) and a.startswith("a:") for a in t), "not two angles"
        sets = {frozenset(letters(a)) for a in t}
        assert len(sets) == 2 and all(len(x) == 3 for x in sets), "a triangle paired with itself"
        return f, sets, t
    f1, tri1, t1_ = angle_pair(v[0])
    f2, tri2, t2_ = angle_pair(v[1])
    f3 = one_fact(v[2])
    # the facts name the two triangles: both angle equalities pair the same two
    # vertex sets, and the side equality is a side of each
    tris = [tri1, tri2]
    assert tris[0] == tris[1] and all(len(x) == 3 for x in tris[0])
    s1, s2 = (set(letters(x)) for x in _match_sides(f3))
    assert any(s1 <= x for x in tris[0]) and any(s2 <= x for x in tris[0])
    # the first three points are one triangle's vertices, the last three the other's
    named_seq(ps[:3], set().union(*tris[0]))
    first = frozenset(p["pt"] for p in ps[:3])
    assert first in tris[0]
    other = tris[0] - {first}
    assert other, "a triangle paired with itself"
    # each angle equality pairs the vertex of the first triangle's angle with
    # the vertex of the other's: a correspondence the points must keep,
    # checked as each is read (the angle checks below require it)
    pair = {}
    for a, b in (t1_, t2_):
        for x, y in ((a, b), (b, a)):
            if frozenset(letters(x)) == first:
                pair[letters(x)[1]] = letters(y)[1]
    for p, q in zip(ps[:3], ps[3:]):
        if p["pt"] in pair:
            assert q["pt"] == pair[p["pt"]], "the correspondence the angles fix"
    named_seq(ps[3:], set(next(iter(other))))
    A, B, C, D, Ee, F = names(ps)
    corr = {A: D, B: Ee, C: F}
    t1, t2 = [A, B, C], [D, Ee, F]
    assert triangle(*map(xy, ps[:3])) and triangle(*map(xy, ps[3:]))

    def angle_at(x):
        o = [y for y in t1 if y != x]
        return ang(o[0], x, o[1]), ang(corr[o[0]], corr[x], corr[o[1]])

    def side_of(x, y):
        return seg(x, y), seg(corr[x], corr[y])
    angs = {tuple(sorted(angle_at(x))): x for x in t1}
    got = []
    for f in (f1, f2):
        p, q = _match_sides(f)
        k = tuple(sorted([p, q]))
        assert k in angs
        got.append(angs[k])
    assert got[0] != got[1]
    p, q = _match_sides(f3)
    sides = {tuple(sorted(side_of(x, y))): (x, y) for x, y in [(A, B), (B, C), (A, C)]}
    assert tuple(sorted([p, q])) in sides
    given_side = sides[tuple(sorted([p, q]))]
    out = []
    for x, y in [(A, B), (B, C), (A, C)]:
        s, t = side_of(x, y)
        if tuple(sorted([s, t])) != tuple(sorted([p, q])):
            out.append(eq([s], [t]))
    third = [x for x in t1 if x not in got][0]
    a1, a2 = angle_at(third)
    out.append(eq([a1], [a2]))
    # the two cases are two skills: a problem can need either without the other (P, how skills are
    # found: "Two steps are one skill only when no problem could ever need one without the other")
    between = set(given_side) == set(got)
    if case is not None:
        assert between == (case == "asa"), "the side is " + ("between" if between else "opposite") + " the angles"
    return out


def _on_two_lines(a, b, e, c, d, f):
    """E is on the straight line AB and F on CD, each line given by two points
    (read in that order, so that a binding that fails is refused early)."""
    return (dist(xy(a), xy(b)) > EPS and collinear(xy(a), xy(b), xy(e), ask=2)
            and dist(xy(c), xy(d)) > EPS and collinear(xy(c), xy(d), xy(f), ask=2) and dist(xy(e), xy(f)) > EPS)


def _alt_config(a, b, c, d, e, f):
    """Transversal EF meets AB at E and CD at F; A and D on opposite sides of EF."""
    return (_on_two_lines(a, b, e, c, d, f)
            and opposite_sides(xy(a), xy(d), xy(e), xy(f)))


def _I27(v):
    """I.27: EF falls on AB and CD (at E and F); the alternate angles AEF, EFD equal:
    AB is parallel to CD. Inputs: the fact, then A, B, C, D, E, F."""
    f = one_fact(v[0])
    a, b, c, d, e, ff = v[1:]
    assert f[0] == "=" and len(f[1]) == 1 and len(f[2]) == 1
    angs = {f[1][0], f[2][0]}
    assert all(x.startswith("a:") for x in angs), "not two angles"
    # E and F are the vertices of the two angles, A and D their other ends
    named_in((e,), {letters(x)[1] for x in angs})
    named_in((ff,), {letters(x)[1] for x in angs} - {e["pt"]})
    assert ang(a["pt"], e["pt"], ff["pt"]) in angs and ang(e["pt"], ff["pt"], d["pt"]) in angs
    assert _alt_config(a, b, c, d, e, ff)
    A, B, C, D, Ee, F = names(v[1:])
    assert f == eq([ang(A, Ee, F)], [ang(Ee, F, D)])
    return par(A + B, C + D)


def _I30(v):
    """I.30: straight lines parallel to the same straight line are parallel to one
    another. Inputs: the two parallels, then the points they are written with,
    in the order they are written (each once)."""
    f, g = one_fact(v[0]), one_fact(v[1])
    assert f[0] == "par" and g[0] == "par"
    want = list(dict.fromkeys(f[1] + f[2] + g[1] + g[2]))
    assert len(v) == 2 + len(want)
    for k, p in zip(want, v[2:]):
        assert p["pt"] == k
    m = coords(v)

    def same_line(L, M):
        return all(collinear(m[L[0]], m[L[1]], m[k], ask=2) for k in M)
    for x, y in ((f[1], f[2]), (f[2], f[1])):
        for z, w in ((g[1], g[2]), (g[2], g[1])):
            if same_line(y, z) and not same_line(x, w):
                return par(x, w)
    raise AssertionError("no common straight line")


def _I29(v):
    """I.29: EF falls on the parallels AB, CD: the alternate angles AEF, EFD are equal."""
    f = one_fact(v[0])
    a, b, c, d, e, ff = v[1:7]
    assert _alt_config(a, b, c, d, e, ff)
    A, B, C, D, Ee, F = names(v[1:7])
    extras(v, 7)
    assert lines_match(f, coords(v), (A, B), (C, D))
    return eq([ang(A, Ee, F)], [ang(Ee, F, D)])


def _I29_int(v):
    """I.29: EF falls on the parallels AB, CD (B, D on the same side of EF):
    the interior angles BEF, EFD on the same side together equal two right angles."""
    f = one_fact(v[0])
    a, b, c, d, e, ff = v[1:7]
    assert _on_two_lines(a, b, e, c, d, ff)
    assert same_side(xy(b), xy(d), xy(e), xy(ff))
    A, B, C, D, Ee, F = names(v[1:7])
    extras(v, 7)
    assert lines_match(f, coords(v), (A, B), (C, D))
    return eq([ang(B, Ee, F), ang(Ee, F, D)], ["R", "R"])


def _I28_int(v):
    """I.28: the interior angles BEF, EFD on the same side together equal two right
    angles: AB is parallel to CD."""
    f = one_fact(v[0])
    a, b, c, d, e, ff = v[1:]
    # the fact's shape first (two angles together equal to two right angles),
    # so that a mismatch fails before any point is read
    assert f is not None and f[0] == "=" and ["R", "R"] in (f[1], f[2]), "not two right angles"
    other = f[2] if f[1] == ["R", "R"] else f[1]
    assert len(other) == 2 and all(isinstance(x, str) and x.startswith("a:") for x in other), "not two angles"
    named_in((b, e, ff, d), fact_letters(f))
    assert _on_two_lines(a, b, e, c, d, ff)
    assert same_side(xy(b), xy(d), xy(e), xy(ff))
    A, B, C, D, Ee, F = names(v[1:])
    assert f == eq([ang(B, Ee, F), ang(Ee, F, D)], ["R", "R"])
    return par(A + B, C + D)


def _I32_ext(v):
    """I.32: BC of the triangle ABC produced to D: the exterior angle ACD equals
    the two interior opposite angles together."""
    a, b, c, d = v
    assert between(xy(b), xy(c), xy(d)) and triangle(xy(a), xy(b), xy(c))
    A, B, C, D = names(v)
    return eq([ang(A, C, D)], [ang(B, A, C), ang(A, B, C)])


def _I32_sum(v):
    """I.32: the three angles of a triangle together equal two right angles."""
    a, b, c = v
    assert triangle(xy(a), xy(b), xy(c))
    A, B, C = names(v)
    return eq([ang(B, A, C), ang(A, B, C), ang(A, C, B)], ["R", "R"])


def _I34(v):
    """I.34: the opposite sides and angles of a parallelogram are equal, and the
    diameter bisects it. Input the parallelogram; result all of these."""
    f = one_fact(v[0])
    assert f[0] == "pg"
    a, b, c, d = f[1]
    return [eq([seg(a, b)], [seg(c, d)]), eq([seg(a, d)], [seg(b, c)]),
            eq([ang(d, a, b)], [ang(b, c, d)]), eq([ang(a, b, c)], [ang(c, d, a)]),
            eq([tri(a, b, c)], [tri(a, c, d)]), eq([tri(a, b, d)], [tri(b, c, d)])]


def _I47(v):
    """I.47: in a right-angled triangle the square on the side opposite the right
    angle equals the squares on the sides containing it. Input: the angle BAC = R."""
    f = one_fact(v[0])
    x, y = _match_sides(f)
    a_ = x if y == "R" else y
    assert a_.startswith("a:") and "R" in (x, y)
    B, A, C = letters(a_)
    return eq([sq(B, C)], [sq(A, B), sq(A, C)])


def _I48(v):
    """I.48: if the square on BC equals the squares on AB, AC, the angle BAC is right."""
    f = one_fact(v[0])
    e = eq_sides_of(f)
    one = [s for s in e if len(s) == 1]
    two = [s for s in e if len(s) == 2]
    assert one and two and all(t.startswith("S:") for t in e[0] + e[1])
    one, two = one[0], two[0]
    B, C = letters(one[0])
    p, q = letters(two[0]), letters(two[1])
    A = (set(p) & set(q)).pop()
    assert {B, C} == (set(p) | set(q)) - {A}
    return eq([ang(B, A, C)], ["R"])


def _equal_squares(v):
    """Equal squares stand on equal straight lines (used by Euclid in I.48
    without proof; read off I.46's figure)."""
    f = one_fact(v[0])
    x, y = _match_sides(f)
    assert x.startswith("S:") and y.startswith("S:")
    return eq(["s:" + letters(x)], ["s:" + letters(y)])


def _sq_of_equal(v):
    """Squares on equal straight lines are equal (I.46's construction made on equal lines)."""
    f = one_fact(v[0])
    x, y = _match_sides(f)
    assert x.startswith("s:") and y.startswith("s:")
    return eq(["S:" + letters(x)], ["S:" + letters(y)])


def _terms(result):
    out = []
    for f in (result if isinstance(result[0], list) else [result]):
        for side in f[1:]:
            out += [t for t in side if ":" in t]
    return out


def _tri_by_tri(result):
    """The triangles a result names as figures (I.4)."""
    return [letters(t) for t in _terms(result) if t.startswith("t:")]


def _tri_by_angle(result):
    """One triangle per angle of the result (I.8: the angles at the vertices)."""
    return [letters(t) for t in _terms(result) if t.startswith("a:")]


def _tri_one(result):
    """One triangle: every point the result names (I.5, I.6, I.18, I.19, I.47, I.48)."""
    pts = sorted({c for t in _terms(result) for c in letters(t)})
    assert len(pts) == 3, pts
    return ["".join(pts)]


def with_triangles(fn, nfacts, ntri, tris_of, of_facts=False):
    """A proposition whose hypothesis is "a triangle": after its facts it takes
    the vertices of each triangle it speaks of, which must be those letters
    and not in one straight line (the figure check of the module docstring).
    The triangles are read off the result, or off the facts (`of_facts`)
    where the result does not name them (I.24: the bases alone)."""
    def run(v):
        facts, pts = v[:nfacts], v[nfacts:]
        assert len(pts) == 3 * ntri and all(is_point(p) for p in pts)
        r = fn(facts)
        want = sorted("".join(sorted(t)) for t in tris_of(facts if of_facts else r))
        got = sorted("".join(sorted(p["pt"] for p in pts[3 * i:3 * i + 3])) for i in range(ntri))
        assert want == got, (want, got)
        for i in range(ntri):
            assert triangle(*(xy(p) for p in pts[3 * i:3 * i + 3])), "not a triangle"
        # the enunciations speak of two triangles; no edition searched applies
        # one to itself (DOMAIN.md, Readings: self-pairing)
        assert ntri < 2 or len(set(want)) == ntri, "a triangle paired with itself"
        return r
    return run


def _treg(pid, fn, nfacts, ntri, tris_of, of_facts=False):
    reg(pid, "infer", arity=nfacts + 3 * ntri, run=with_triangles(fn, nfacts, ntri, tris_of, of_facts),
        triangles=(nfacts, (lambda facts: tris_of(facts)) if of_facts else (lambda facts: tris_of(fn(facts)))))


_treg("I.4", _I4, 3, 2, _tri_by_tri)
_treg("I.5", _I5, 1, 1, _tri_one)
reg("I.5.under", "infer", arity=6, run=_I5_under, triangles=(3, _I5_under_tri))
_treg("I.6", _I6, 1, 1, _tri_one)
_treg("I.8", _I8, 3, 2, _tri_by_angle)
reg("I.13", "infer", arity=None, run=_I13)
reg("I.15", "infer", arity=None, run=_I15)
reg("I.16", "infer", arity=4, run=_I16)
_treg("I.18", _I18, 1, 1, _tri_one)
_treg("I.19", _I19, 1, 1, _tri_one)
reg("I.20", "infer", arity=3, run=_I20)
reg("I.26.asa", "infer", arity=9, run=lambda v: _I26(v, "asa"))
reg("I.26.aas", "infer", arity=9, run=lambda v: _I26(v, "aas"))
# a statement whose cases are separate skills: the step names the statement, and the case its inputs
# satisfy is the production applied (tools/trace.py)
CASES = {"I.26": ("I.26.asa", "I.26.aas"), "I.28": ("I.28.int", "I.28.ext"),
         "ax.trichotomy": ("ax.trichotomy.gt", "ax.trichotomy.eq")}
reg("I.27", "infer", arity=7, run=_I27)
reg("I.28.int", "infer", arity=7, run=_I28_int)
reg("I.29.alt", "infer", arity=None, extras=7, run=_I29)
reg("I.30", "infer", arity=None, extras=2, run=_I30)
reg("I.29.int", "infer", arity=None, extras=7, run=_I29_int)
reg("I.32.ext", "infer", arity=4, run=_I32_ext)
reg("I.32.sum", "infer", arity=3, run=_I32_sum)
reg("I.34", "infer", arity=1, run=_I34)
_treg("I.47", _I47, 1, 1, _tri_one)
_treg("I.48", _I48, 1, 1, _tri_one)
reg("lem.equal_squares", "infer", arity=1, run=_equal_squares)
reg("lem.sq_of_equal", "infer", arity=1, run=_sq_of_equal)


# ---- more propositions, axioms and definitions used by the bank

def _I17(v):
    """I.17: any two angles of a triangle are together less than two right angles.
    Inputs A, B, C; result: the angles at B and C together less than two right angles."""
    a, b, c = v
    assert triangle(xy(a), xy(b), xy(c))
    A, B, C = names(v)
    return gt(["R", "R"], [ang(A, B, C), ang(A, C, B)])


def _I29_ext(v):
    """I.29: EF falls on the parallels AB, CD, crossing AB at E and CD at F, with
    G on EF produced beyond E (B, D on the same side of EF): the exterior angle
    GEB equals the interior and opposite angle EFD on the same side.
    Inputs: the parallel, then A, B, C, D, E, F, G."""
    f = one_fact(v[0])
    a, b, c, d, e, ff, g = v[1:8]
    # the transversal first (G, E, F in that order on it), then the lines
    # through E and F: read so that a binding that fails is refused early
    assert between(xy(g), xy(e), xy(ff))
    assert _on_two_lines(a, b, e, c, d, ff)
    assert same_side(xy(b), xy(d), xy(e), xy(ff))
    A, B, C, D, Ee, F, G = names(v[1:8])
    extras(v, 8)
    assert lines_match(f, coords(v), (A, B), (C, D))
    return eq([ang(G, Ee, B)], [ang(Ee, F, D)])


def _I28_ext(v):
    """I.28: the exterior angle GEB equals the interior and opposite angle EFD:
    AB is parallel to CD. Inputs: the equality, then A, B, C, D, E, F, G."""
    f = one_fact(v[0])
    a, b, c, d, e, ff, g = v[1:]
    assert f[0] == "=" and len(f[1]) == 1 and len(f[2]) == 1
    angs = {f[1][0], f[2][0]}
    assert all(x.startswith("a:") for x in angs), "not two angles"
    # G, E, B name one angle of the equality and E, F, D the other, point by point
    named_in((g,), {letters(x)[0] for x in angs} | {letters(x)[2] for x in angs})
    named_in((e,), {letters(x)[1] for x in angs})
    named_in((b,), {letters(x)[2] if letters(x)[0] == g["pt"] else letters(x)[0] for x in angs if e["pt"] == letters(x)[1]})
    named_in((ff,), set("".join(letters(x) for x in angs)))
    named_in((d,), set("".join(letters(x) for x in angs)))
    assert ang(g["pt"], e["pt"], b["pt"]) in angs and ang(e["pt"], ff["pt"], d["pt"]) in angs
    assert _on_two_lines(a, b, e, c, d, ff)
    assert between(xy(g), xy(e), xy(ff)) and same_side(xy(b), xy(d), xy(e), xy(ff))
    A, B, C, D, Ee, F, G = names(v[1:])
    assert f == eq([ang(G, Ee, B)], [ang(Ee, F, D)])
    return par(A + B, C + D)


def _I37_38(v):
    """I.37/I.38: triangles on equal bases (or the same base) in one straight line
    and between the same parallels are equal. Inputs: the bases' equality (or
    None for one base), the parallel, the bases' ends X1, Y1, X2, Y2, the vertices
    V1, V2, then any points the parallel is written with that are not among them.
    The parallel must be the base line and a line through both vertices."""
    fb, fp = one_fact(v[0]), one_fact(v[1])
    x1, y1, x2, y2, v1, v2 = v[2:8]
    if fb[0] == "=":
        # equal bases (I.38): the equality is written with the bases' ends
        named_in(v[2:6], fact_letters(fb))
    X1, Y1, X2, Y2, V1, V2 = names(v[2:8])
    extras(v, 8)
    m = coords(v)
    for p_ in (x2, y2):
        assert collinear(xy(x1), xy(y1), xy(p_), ask=2)
    assert fp[0] == "par"
    l1, l2 = fp[1], fp[2]
    ok = False
    for base_line, top in ((l1, l2), (l2, l1)):
        if all(c in m for c in base_line + top):
            if (collinear(m[base_line[0]], m[base_line[1]], xy(x1), ask=2) and collinear(m[base_line[0]], m[base_line[1]], xy(y1), ask=2)
                    and collinear(m[top[0]], m[top[1]], xy(v1), ask=2) and collinear(m[top[0]], m[top[1]], xy(v2), ask=2)):
                ok = True
    assert ok
    if fb[0] == "=":
        assert {X1, Y1} != {X2, Y2} and fb == eq([seg(X1, Y1)], [seg(X2, Y2)])
    else:
        assert {X1, Y1} == {X2, Y2}
    return eq([tri(X1, Y1, V1)], [tri(X2, Y2, V2)])


def _I37_one(v):
    """I.37: triangles on the same base and between the same parallels are equal.
    Inputs: the parallel, the base's ends X, Y, the vertices V1, V2, then any
    points the parallel is written with that are not among them."""
    f = one_fact(v[0])
    return _I37_38([f, f] + list(v[1:3]) + list(v[1:3]) + list(v[3:]))


def _I39_40(v, same):
    """I.39/I.40: equal triangles on the same base (or equal bases in one straight
    line), on the same side, are between the same parallels. Inputs: the triangles'
    equality, the bases' equality for I.40 (repeat the first for one base),
    X1, Y1, X2, Y2, V1, V2. Result: V1V2 parallel to the base line."""
    f = one_fact(v[0])
    if same:
        # one base: the second input repeats the first (trace review 5 M2)
        assert one_fact(v[1]) == f, "I.39 takes the triangles' equality twice"
    x1, y1, x2, y2, v1, v2 = v[2:]
    assert f[0] == "=" and len(f[1]) == 1 and len(f[2]) == 1
    tris = [set(letters(f[1][0])), set(letters(f[2][0]))]
    if not same:
        # the bases' equality next: a side of one triangle equal to a side of
        # the other (read before any point, so a mismatch fails before points)
        fb0 = one_fact(v[1])
        sb = _match_sides(fb0)
        assert all(x.startswith("s:") for x in sb), "not the bases' equality"
        l1, l2 = set(letters(sb[0])), set(letters(sb[1]))
        assert (l1 <= tris[0] and l2 <= tris[1]) or (l1 <= tris[1] and l2 <= tris[0]), "not the bases' equality"
    # X1, Y1, V1 name one triangle of the equality and X2, Y2, V2 the other
    named_in((x1,), tris[0] | tris[1])
    t1 = next(T for T in tris if x1["pt"] in T)
    t2 = tris[1] if t1 is tris[0] else tris[0]
    named_in((y1, v1), t1)
    named_in((x2, y2, v2), t2)
    X1, Y1, X2, Y2, V1, V2 = names(v[2:])
    # I.39 is on one base, I.40 on two (trace review 4 S3)
    assert ({X1, Y1} == {X2, Y2}) == same, "I.39 is on the same base, I.40 on equal bases"
    fb = one_fact(v[1])
    for p_ in (x2, y2):
        assert collinear(xy(x1), xy(y1), xy(p_), ask=2)
    assert same_side(xy(v1), xy(v2), xy(x1), xy(y1))
    assert f == eq([tri(X1, Y1, V1)], [tri(X2, Y2, V2)])
    if {X1, Y1} != {X2, Y2}:
        assert fb == eq([seg(X1, Y1)], [seg(X2, Y2)])
    return par(V1 + V2, X1 + Y1)


def _common(v):
    """The same straight line or angle, common to two triangles."""
    ns = names(v)
    if len(ns) == 2:
        x = seg(*ns)
    elif len(ns) == 3:
        x = ang(*ns)
    else:
        raise AssertionError
    return ["=", [x], [x]]


def _cancel(v):
    """Axiom 3 (or its form for unequals): take what is common away from both sides."""
    f = one_fact(v[0])
    assert is_fact(f) and f[0] in ("=", ">") and len(f) == 3, "not an equality or an inequality"
    a, b = list(f[1]), list(f[2])
    common = []
    for t in list(a):
        if t in b:
            a.remove(t)
            b.remove(t)
            common.append(t)
    assert common and a and b
    return eq(a, b) if f[0] == "=" else gt(a, b)


def _def_right(v):
    """Def. 10: when a straight line standing on a straight line makes the adjacent
    angles equal, each is a right angle. Inputs: the equality of the adjacent
    angles ABD, DBC, then A, B, C, D (A, B, C in one straight line)."""
    f = one_fact(v[0])
    a, b, c, d = v[1:]
    # the fact first, then each point's name against it as it is read, then
    # the figure (so that a mismatch fails at the first input that shows it)
    x, y = _match_sides(f)
    assert x.startswith("a:") and y.startswith("a:")
    lx, ly = letters(x), letters(y)
    assert lx[1] == ly[1], "not adjacent angles"
    outer = {lx[0], lx[2], ly[0], ly[2]}
    assert a["pt"] in outer and b["pt"] == lx[1] and c["pt"] in outer and d["pt"] in outer
    assert between(xy(a), xy(b), xy(c)) and not collinear(xy(a), xy(c), xy(d), ask=2)
    A, B, C, D = names(v[1:])
    assert f == eq([ang(A, B, D)], [ang(D, B, C)])
    return [eq([ang(A, B, D)], ["R"]), eq([ang(D, B, C)], ["R"])]


def _state(v):
    """Write down the conclusions asked for."""
    out = []
    for x in v:
        out += facts_of(x)
    assert out
    return out


reg("I.17", "infer", arity=3, run=_I17)
reg("I.28.ext", "infer", arity=8, run=_I28_ext)
reg("I.29.ext", "infer", arity=None, extras=8, run=_I29_ext)
reg("I.37", "infer", arity=None, extras=5, run=_I37_one)
reg("I.38", "infer", arity=None, extras=8, run=_I37_38)
reg("I.39", "infer", arity=8, run=lambda v: _I39_40(v, same=True))
reg("I.40", "infer", arity=8, run=lambda v: _I39_40(v, same=False))
reg("ax.common", "infer", arity=None, run=_common)
reg("ax.cancel", "infer", arity=1, run=_cancel)
reg("def.right", "infer", arity=5, run=_def_right)
reg("g.state", "execute", arity=None, run=_state, gesture="state",
    base="writing down a conclusion already reached")


# ---- recognitions: classifying the given figure (note 15 §7.12 item 3)

def _sector(v):
    """Where a straight line BY from B falls among the straight lines BX1, ...,
    BXk drawn from B in order round it: on one of them ("BXj") or inside the
    angle of two in turn ("XjBXj+1", the last with the first). Inputs B, Y,
    X1..Xk, then the stated data: BY is on BXj only by a datum (note 61
    F1-F2)."""
    pts_, data = _split_data(v)
    B, Y, *X = pts_
    assert len(X) >= 2
    b, y = xy(B), xy(Y)
    for i, x in enumerate(X):
        if on_ray(y, b, xy(x)):
            assert _stated_on(data, x["pt"], B["pt"], Y["pt"]), \
                f"B{Y['pt']} on B{x['pt']} is an exact relation: it is read only from a stated datum (note 61 F1)"
            return B["pt"] + x["pt"]
    for i, x in enumerate(X):
        z = X[(i + 1) % len(X)]
        if inside_angle(y, xy(x), b, xy(z)):
            return x["pt"] + B["pt"] + z["pt"]
    raise AssertionError("the line falls nowhere among them")


def _between(v):
    """Of three straight lines from one point V, the one that lies inside the
    angle made by the other two. Inputs V, X, Y, Z; result the line, e.g. "VY"."""
    V, X, Y, Z = v
    assert all(is_point(p) for p in v)
    m = {p["pt"]: tuple(p["at"]) for p in v}
    o = V["pt"]
    for a, b, c in ((X, Y, Z), (Y, X, Z), (Z, X, Y)):
        if inside_angle(m[a["pt"]], m[b["pt"]], m[o], m[c["pt"]]):
            return o + a["pt"]
    raise AssertionError("no line lies between the other two")


def _split_data(v):
    """A recognition's inputs: its points, then the stated data it reads (note
    61 F2), which are facts."""
    k = next((i for i, x in enumerate(v) if not is_point(x)), len(v))
    data = v[k:]
    assert all(is_fact(f) for f in data), "a recognition's data are facts"
    return v[:k], data


def _stated_on(data, X, A, B):
    """Whether a stated datum puts the point X on the straight line AB."""
    return any(f[0] == "line" and {X, A, B} <= set(f[1]) for f in data)


def incident(data, X, A, B, read=True):
    """Whether the point X lies on the straight line AB. An exact relation, so
    it is read only from a stated datum or the letters (note 61 F1-F2): a
    figure that shows it with no datum stating it is refused, and a datum the
    figure does not bear out is false."""
    if X["pt"] in (A["pt"], B["pt"]):
        return True
    st = _stated_on(data, X["pt"], A["pt"], B["pt"]) or known_on(X["pt"], A["pt"], B["pt"])
    # where the answer is the incidence itself, its distance from the line is
    # the reading; where another reading has it for its boundary (`read`
    # false: the order of a meeting point), that one is measured
    log, READING["log"] = READING["log"], (READING["log"] if read else None)
    try:
        on = collinear(xy(A), xy(B), xy(X), ask=2)
    finally:
        READING["log"] = log
    if st:
        assert on, f"the datum puts {X['pt']} on {A['pt']}{B['pt']}, false in the figure"
    else:
        assert not on, f"{X['pt']} on {A['pt']}{B['pt']} is an exact relation: it is read only from a stated datum (note 61 F1)"
    return st


def _on_line(v):
    """Which of the listed straight lines a point X lies on. Inputs X, then
    the two ends of each line, then the stated data; result the line, e.g.
    "AB", the lines joined by "+" when X is on several, or "none". X is on a
    line only by a stated datum or by its letters (note 61 F1-F2)."""
    pts_, data = _split_data(v)
    X, *ends = pts_
    assert is_point(X) and ends and len(ends) % 2 == 0
    on = [a["pt"] + b["pt"] for a, b in zip(ends[::2], ends[1::2]) if incident(data, X, a, b)]
    return "+".join(on) if on else "none"


def _side(v):
    """Whether the points R, S lie on the same side of the straight line PQ or on
    opposite sides. Inputs P, Q, R, S (neither R nor S on PQ); result "same" or
    "opposite"."""
    P_, Q, R, S = v
    assert all(is_point(p) for p in v)
    p, q, r, s_ = (xy(x) for x in v)
    if same_side(r, s_, p, q):
        return "same"
    assert opposite_sides(r, s_, p, q)
    return "opposite"


# Reading where points already drawn lie in the drawn figure is base (P, locked: no player the subject is
# meant for could plausibly fail it): the figure shows it, and the box keeps every such reading at least
# the margin from its boundary (note 64 J1, J6). Where a line not yet drawn will fall or meet (rec.meets,
# rec.foot, rec.sector) is not shown by the figure, so it is a skill. Which reading a step needs is what
# that step's premises are, the step's own skill (note 151 §4).
READ_DRAWN = "reading where drawn points lie in the drawn figure, which the figure shows with every reading at least the margin from its boundary"
reg("rec.between", "recognize", arity=4, run=_between,
    base=READ_DRAWN)
reg("rec.side", "recognize", arity=4, run=_side,
    base=READ_DRAWN)


def _inside(v):
    """Where the point X lies with respect to the angle YVZ: inside it, inside
    the angle vertically opposite it, or neither. Inputs V, Y, Z, X (X on
    neither line); result "inside", "opposite" or "outside"."""
    V, Y, Z, X = v
    assert all(is_point(p) for p in v)
    vv, y, z, x = (xy(p) for p in v)
    assert triangle(y, vv, z) and not collinear(vv, y, x, ask=2) and not collinear(vv, z, x, ask=2)
    if inside_angle(x, y, vv, z):
        return "inside"
    if inside_angle((2 * vv[0] - x[0], 2 * vv[1] - x[1]), y, vv, z):
        return "opposite"
    return "outside"


reg("rec.inside", "recognize", arity=4, run=_inside,
    base=READ_DRAWN)


def _ray(v):
    """Whether the point X, on the straight line VA, lies on the ray from V
    through A, or on the ray opposite. Inputs V, A, X; result "same" or
    "opposite". X is not V: two names are never one place (module docstring)."""
    V, A, X = v
    assert all(is_point(p) for p in v)
    vv, a, x = xy(V), xy(A), xy(X)
    assert collinear(vv, a, x, ask=2) and dist(vv, a) > EPS and dist(vv, x) > EPS
    return "same" if on_ray(x, vv, a) else "opposite"


reg("rec.ray", "recognize", arity=3, run=_ray,
    base=READ_DRAWN)


def _place_on(at, a, b, A, B, at_a=None, at_b=None, measured=False):
    """Where the place `at`, on the straight line AB, lies: at A, at B, between
    them, beyond B or beyond A. `at_a`, `at_b` say whether it is at A or B
    when another test decides that better than the distance. `measured`:
    those two tests are readings already logged, the order's boundaries, so
    the order is not measured again by distance (note 64 J1; note 73 P3)."""
    if same_place(at, a) if at_a is None else at_a:
        return f"at {A}"
    if same_place(at, b) if at_b is None else at_b:
        return f"at {B}"
    if measured:
        log, READING["log"] = READING["log"], None
        try:
            return _place_on(at, a, b, A, B, False, False)
        finally:
            READING["log"] = log
    if between(a, at, b):
        return f"between {A} and {B}"
    return f"beyond {B}" if on_ray(at, a, b) else f"beyond {A}"


def _meets(v):
    """Where the straight line through P and K, drawn as far as need be, meets
    the straight line CD: between P and K, beyond K, beyond P, or at P or K
    itself; and between C and D, beyond D, beyond C, or at C or D. Inputs P,
    K, C, D, then the stated data; result e.g. "beyond K, between C and D". A
    meeting at a point already drawn is that point, named once (note 59 D3,
    note 60), and is read only from a datum that puts it on the other line
    (note 61 F1-F2)."""
    pts_, data = _split_data(v)
    P_, K, C, D = pts_
    p, k, c, d = (xy(x) for x in pts_)
    u, w = sub(k, p), sub(d, c)
    den = cross(u, w)
    assert abs(den) > EPS, "the lines are parallel"
    # where the lines meet turns on whether they are parallel: the angle
    # between them is the reading's distance from that boundary (note 64 J2)
    ang_ = math.degrees(math.asin(min(1.0, abs(den) / (math.hypot(*u) * math.hypot(*w)))))
    # a line the trace holds parallel to another meets the second line where
    # that other does: where the two lines and the second share a point, the
    # three points are a declared relation's, read as it (note 83 R2)
    def alike(L):
        """The line, and every line the trace holds parallel to it."""
        out = [set(L)]
        for x, y in READING.get("pars") or []:
            out += [set(y)] if set(x) == set(L) else [set(x)] if set(y) == set(L) else []
        return out
    for L in alike({P_["pt"], K["pt"]}):
        for M in alike({C["pt"], D["pt"]}):
            if len(L | M) == 3:
                rel = relation_held(L | M)
                if rel is not None:
                    ang_ = max(ang_, rel)
    _read("two lines meet", ang_, (p, k, c, d))
    s_ = cross(sub(c, p), w) / den
    at = (p[0] + s_ * u[0], p[1] + s_ * u[1])
    # a meeting at an end is read from the end lying on the other line, which
    # holds where the lines cross at a small angle (trace review 6 S1); that
    # reading is the end's gap from the other line (note 64 J2; trace review
    # 10 M4)
    on = lambda X, A, B: incident(data, X, A, B)
    first = _place_on(at, p, k, P_['pt'], K['pt'], on(P_, C, D), on(K, C, D), measured=True)
    second = _place_on(at, c, d, C['pt'], D['pt'], on(C, P_, K), on(D, P_, K), measured=True)
    # the figure shows a meeting only where it falls on one of the two finite straight lines (at an end or
    # between): then one of them has its ends on opposite sides of the other line, or the meeting at an end,
    # which the drawn points show. Beyond both, no order of the four points makes the lines meet, so the
    # meeting is Postulate 5's conclusion (post.5), never a reading (note 157)
    assert not (first.startswith("beyond") and second.startswith("beyond")), \
        "a meeting beyond both straight lines is not shown by the figure: Postulate 5 concludes it"
    return f"{first}, {second}"


def _places(A, B):
    return [f"between {A} and {B}", f"beyond {B}", f"beyond {A}", f"at {A}", f"at {B}"]


def meets_options(Pn, Kn, Cn, Dn):
    """Every place the meeting point can have on each line; two drawn points
    are never one place, so it is never at an end of both."""
    return [f"{a}, {b}" for a in _places(Pn, Kn) for b in _places(Cn, Dn)
            if not (a.startswith("at ") and b.startswith("at ") and a != b)]


reg("rec.meets", "recognize", arity=None, run=_meets)


def _post5(v):
    """Postulate 5: the straight line EF falling on the straight lines EB and FD makes the interior angles
    BEF, EFD on one side together less than two right angles: EB and FD, produced indefinitely, meet on that
    side. Inputs: the fact (two right angles greater than the angles BEF, EFD together), then B, D, E, F
    (B and D on one side of EF). Result: where the two straight lines meet, read as rec.meets reads it:
    on EB (between E and B, at B, or beyond B) and on FD; the postulate puts the meeting on the side of B
    and D, and where along each line is read off the figure (note 157)."""
    f = one_fact(v[0])
    assert f is not None and f[0] == ">" and f[1] == ["R", "R"], "not less than two right angles"
    b, d, e, ff = v[1:]
    assert all(is_point(x) for x in (b, d, e, ff))
    B, D, Ee, F = names(v[1:])
    assert f == gt(["R", "R"], [ang(B, Ee, F), ang(Ee, F, D)])
    pb, pd, pe, pf = (xy(x) for x in (b, d, e, ff))
    assert triangle(pb, pe, pf) and triangle(pe, pf, pd) and same_side(pb, pd, pe, pf)
    u, w = sub(pb, pe), sub(pd, pf)
    den = cross(u, w)
    assert abs(den) > EPS
    s_ = cross(sub(pf, pe), w) / den
    t_ = cross(sub(pf, pe), u) / den
    assert s_ > 0 and t_ > 0, "the lines meet on the other side"
    at = (pe[0] + s_ * u[0], pe[1] + s_ * u[1])
    return f"{_place_on(at, pe, pb, Ee, B)}, {_place_on(at, pf, pd, F, D)}"


reg("post.5", "recognize", arity=5, run=_post5)


def _def_I23(v):
    """Def. I.23: parallel straight lines, produced indefinitely, do not meet. Inputs: the parallel, the point
    X, then the two ends of each straight line the parallel names that X is not written with, in its order; result: the
    impossible. X lies on such a line as the figure shows it, read as on_ray reads it: the incidence is exact,
    so the replay refuses it unless a datum or a construction puts X there (note 61 F1-F2)."""
    f = one_fact(v[0])
    assert f is not None and f[0] == "par"
    X, *ends = v[1:]
    off = [L for L in (f[1], f[2]) if X["pt"] not in L]
    assert len(ends) == 2 * len(off), "two ends for each straight line X is not written with"
    pairs = list(zip(ends[::2], ends[1::2]))
    for L, (a, b) in zip(off, pairs):
        # the ends of each such line, in the parallel's order, read by name so a search binds only them
        named_seq([a, b], set(L))
    for a, b in pairs:
        assert collinear(xy(a), xy(b), xy(X), ask=2), "the point is not on both straight lines"
    return ["absurd"]


reg("def.I.23", "infer", arity=None, run=_def_I23, contradiction=True)


def _foot_place(v):
    """Where the perpendicular from P on the straight line AB will fall: between
    A and B, beyond B, beyond A, or at A or B itself (note 60: a foot at a
    point already drawn is that point, named once). Inputs P, A, B, then the
    stated data. The foot is at A only where a datum gives the angle PAB right
    (note 61 F1-F2)."""
    pts_, data = _split_data(v)
    p, a, b = pts_
    assert not collinear(xy(p), xy(a), xy(b), ask=0), "the point is on the line"
    given = [norm(f) for f in data]
    at = {}
    for x, y in ((a, b), (b, a)):
        st = eq([ang(p["pt"], x["pt"], y["pt"])], ["R"]) in given
        f = _foot(xy(p), xy(a), xy(b))
        assert st == same_place(f, xy(x)), (f"the datum gives the angle at {x['pt']} right, false in the figure" if st else
                                             f"a foot at {x['pt']} is an exact relation: it is read only from a stated datum (note 61 F1)")
        at[x["pt"]] = st
    return _place_on(_foot(xy(p), xy(a), xy(b)), xy(a), xy(b), a["pt"], b["pt"], at[a["pt"]], at[b["pt"]])


def foot_options(An, Bn):
    return _places(An, Bn)


reg("rec.foot", "recognize", arity=None, run=_foot_place)
reg("rec.sector", "recognize", arity=None, run=_sector)


def _plan(v, r):
    """The choice of method (note 54 C4): the result names the method chosen;
    the step's options are the admitted methods, its feature what makes each
    available. It reads nothing but the figure as given."""
    return not v and isinstance(r, str) and bool(r)


reg("plan", "choose", arity=0, check=_plan)


def _not_card(v, r):
    """The commit that a card is not the one (note 149 R2): at a site where the card's rule has a binding
    concluding a statement of the needed statement's kind, none of its bindings concludes the needed
    statement itself. Inputs: every value accessible at the site (its points, drawn objects and facts);
    result {"not": <rule>, "needed": <statement>}. Decided by the menus' exhaustive binding search (note 54
    C1-C3): a search that runs out of budget certifies nothing."""
    import menus      # tools/menus.py, on the path wherever the step library is read with the trace tools
    if not (isinstance(r, dict) and r.get("not") in PRODUCTIONS and is_fact(r.get("needed"))):
        return False
    rule, need = r["not"], r["needed"]
    a = {"pt": {}, "obj": [], "fact": []}
    for x in v:
        t = menus.value_type(x)
        if t == "pt":
            a["pt"][x["pt"]] = {k: x[k] for k in ("pt", "at")}
        elif t == "obj":
            a["obj"].append(x)
        a["fact"].extend(f for f in facts_of(x) if f not in a["fact"])
    same = lambda f: f == need or (f[0] == "=" == need[0] and [f[2], f[1]] == need[1:])
    kind = kinds_of(need)
    found_kind = found_need = False
    for sig in menus.signatures(rule, len(a["pt"])):
        k, _ = menus.search(rule, sig, a, kind, menus.LIMIT)
        n, _ = menus.search(rule, sig, a, lambda res: any(same(f) for f in facts_of(res)), menus.LIMIT)
        if k is None or n is None:
            return False
        found_kind |= k
        found_need |= n
    return found_kind and not found_need


reg("pick.not", "choose", arity=None, check=_not_card)
reg("rec.on_line", "recognize", arity=None, run=_on_line)


# ---- constructions of Book I used as tools (each one step: the figure it adds
#      and what its construction guarantees)

# A construction whose point only names the line it makes: the point is taken
# where the learner chooses on that line (note 61 F3). (index of the input the
# line starts from, whether only the ray from it beyond nothing else counts)
FREE_ON = {"c.I9": (1, True), "c.I11": (0, False), "c.I31.line": (0, False), "c.I23": (0, True)}


def free_place_ok(rule, v, at0, at):
    """Whether `at` is a place a free point of the construction may take: on the
    line it makes (through its start and the default place at0), not at the
    start, and on the ray from the start where only that ray is made."""
    o, ray = FREE_ON[rule]
    O = xy(v[o])
    if same_place(at, O) or not collinear(O, at0, at, ask=2):
        return False
    return on_ray(at, O, at0) if ray else True


def _tool_point(v, r, want, rule=None):
    """Check a tool's result: a new point at the computed place (anywhere on
    the line it makes, for a free point), with its facts."""
    if not (isinstance(r, dict) and "pt" in r and "at" in r and "facts" in r):
        return False
    m = coords(v)
    try:
        at, facts = want(v, r["pt"])
    except AssertionError:
        return False
    if not new_place(r["pt"], tuple(r["at"]), m):
        return False                         # one name, one place (note 61 F3)
    placed = free_place_ok(rule, v, at, tuple(r["at"])) if rule in FREE_ON else dist(tuple(r["at"]), at) < 1e-6
    return placed and sorted(map(str, r["facts"])) == sorted(map(str, facts))


def _foot(p, a, b):
    d = sub(b, a)
    t = dot(sub(p, a), d) / dot(d, d)
    return (a[0] + t * d[0], a[1] + t * d[1])


def _want_I10(v, n):
    """I.10: bisect the straight line AB at the new point."""
    a, b = v
    at = ((a["at"][0] + b["at"][0]) / 2, (a["at"][1] + b["at"][1]) / 2)
    A, B = a["pt"], b["pt"]
    return at, [eq([seg(A, n)], [seg(n, B)])]


def _want_I12(v, n):
    """I.12: from P let fall a perpendicular on the straight line AB (produced as
    needed); the new point is its foot. The fact: the angle at the foot towards A
    is right (towards B when the foot is A)."""
    p, a, b = v
    assert not collinear(xy(p), xy(a), xy(b), ask=0), "I.12: the point is off the line"
    at = _foot(xy(p), xy(a), xy(b))
    P_, A, B = p["pt"], a["pt"], b["pt"]
    return at, [eq([ang(P_, n, B if same_place(at, xy(a)) else A)], ["R"])]


def _want_I31_line(v, n):
    """I.31: through P draw a straight line parallel to AB; the new point is on it,
    at the distance AB from P in the direction from A to B."""
    p, a, b = v
    assert dist(xy(a), xy(b)) > EPS and not collinear(xy(a), xy(b), xy(p), ask=2), "the point is on the straight line"
    u = sub(xy(b), xy(a))
    at = (p["at"][0] + u[0], p["at"][1] + u[1])
    return at, [par(p["pt"] + n, a["pt"] + b["pt"])]


def _want_I3_produced(v, n):
    """I.3 on a line produced (Post. 2 is its own step): inputs the ray from A
    through B (drawn by g.produce), then A, B, C, D; from B on the ray beyond B
    cut off BX equal to CD."""
    r = v[0]
    assert isinstance(r, dict) and r.get("ray") == [v[1]["pt"], v[2]["pt"]]
    return _want_I3(v[1:5], n)


def _want_I3(v, n, towards=False):
    """I.3: from the straight line AB produced beyond B cut off BX equal to CD
    (c.I3), or from B along BA cut off BX equal to CD (c.I3.on, BA the greater).
    Inputs A, B, C, D."""
    a, b, c, d = v
    L = dist(xy(c), xy(d))
    u = sub(xy(b), xy(a)) if not towards else sub(xy(a), xy(b))
    k = L / (dot(u, u) ** 0.5)
    at = (b["at"][0] + k * u[0], b["at"][1] + k * u[1])
    return at, [eq([seg(b["pt"], n)], [seg(c["pt"], d["pt"])])]


def _want_I3_on(v, n):
    """I.3 proper: from the greater of two straight lines cut off a part equal to
    the less. Inputs A, B, C, D and the fact that BA is greater than CD."""
    f = one_fact(v[4])
    assert f[0] == ">" and len(f[1]) == 1 and len(f[2]) == 1
    named_in(v[:2], set(letters(f[1][0])))
    named_in(v[2:4], set(letters(f[2][0])))
    B, A, C, D = (x["pt"] for x in (v[1], v[0], v[2], v[3]))
    assert f == gt([seg(B, A)], [seg(C, D)]), "I.3 needs BA greater than CD as a fact"
    return _want_I3(v[:4], n, towards=True)


def _want_I1(v, n):
    """I.1: on the straight line AB describe an equilateral triangle; the new
    vertex lies to the left of the direction A to B."""
    a, b = v
    A, B = xy(a), xy(b)
    u = sub(B, A)
    k = 3 ** 0.5 / 2
    at = ((A[0] + B[0]) / 2 - k * u[1], (A[1] + B[1]) / 2 + k * u[0])
    return at, [eq([seg(a["pt"], n)], [seg(a["pt"], b["pt"])]), eq([seg(b["pt"], n)], [seg(a["pt"], b["pt"])])]


def _want_I11(v, n):
    """I.11: at the point M on the straight line AB draw a straight line at right
    angles to AB; the new point is on it, at the distance AB from M, on the left
    of the direction A to B. Meeting another line is a base step of its own
    (g.produce, g.mark). The fact: the angle at M towards A (towards B when M
    is A) and the new point is right."""
    m_, a, b = v
    M, A, B = map(xy, v)
    assert collinear(A, B, M, ask=2) and dist(A, B) > EPS, "I.11: the point is on the line"
    u = sub(B, A)
    at = (M[0] - u[1], M[1] + u[0])
    other = b["pt"] if same_place(M, A) else a["pt"]
    return at, [eq([ang(other, m_["pt"], n)], ["R"])]


def _want_I9(v, n):
    """I.9: bisect the rectilineal angle BAC (inputs B, A, C). The new point lies
    on the bisector, at half the shorter arm from A. The fact: the angle BAn
    equals the angle nAC."""
    b, a, c = v
    assert triangle(xy(b), xy(a), xy(c))
    A_ = xy(a)
    u1, u2 = sub(xy(b), A_), sub(xy(c), A_)
    d1, d2 = dist(xy(b), A_), dist(xy(c), A_)
    w = (u1[0] / d1 + u2[0] / d2, u1[1] / d1 + u2[1] / d2)
    k = 0.5 * min(d1, d2) / math.hypot(*w)
    B, A, C = names(v)
    return (A_[0] + k * w[0], A_[1] + k * w[1]), [eq([ang(B, A, n)], [ang(n, A, C)])]


def _want_I2(v, n):
    """I.2: at the point A place a straight line equal to the straight line BC
    (inputs A, B, C: A is joined to the end B). Euclid's construction fixes
    the place: the equilateral triangle on AB with its vertex D on the left of
    the direction A to B (as c.I1), and the new point on DA produced beyond
    A, at the distance BC from A."""
    a, b, c = v
    A_, B_ = xy(a), xy(b)
    assert dist(A_, B_) > EPS
    u = sub(B_, A_)
    k = 3 ** 0.5 / 2
    D_ = ((A_[0] + B_[0]) / 2 - k * u[1], (A_[1] + B_[1]) / 2 + k * u[0])
    at = add_at(A_, sub(A_, D_), dist(B_, xy(c)))
    return at, [eq([seg(a["pt"], n)], [seg(b["pt"], c["pt"])])]


def _want_I22(v, n):
    """I.22: out of three straight lines FG, AB, CD, any two of which are
    together greater than the remaining one, construct a triangle on FG: the
    new point K has FK equal to AB and GK equal to CD, on the left of the
    direction F to G (as c.I1). Inputs F, G, A, B, C, D, then the three facts
    that any two are greater than the third (in any order); the facts are read
    first."""
    have = [one_fact(x) for x in v[6:9]]
    assert len(v) == 9 and all(f is not None and f[0] == ">" for f in have)
    # the facts alone must be "any two greater than the third" of three
    # straight lines, read before any point (a menu search settles the rest)
    assert all(len(f[1]) == 2 and len(f[2]) == 1 for f in have), "not two together greater than one"
    three = {x for f in have for x in f[1] + f[2]}
    assert len(three) == 3 and len({f[2][0] for f in have}) == 3, "not any two of three greater than the third"
    named_seq(v[:2], fact_letters(*have))
    named_seq(v[2:4], fact_letters(*have))
    named_seq(v[4:6], fact_letters(*have))
    F, G, A, B, C, D = names(v[:6])
    want = [gt([seg(F, G), seg(A, B)], [seg(C, D)]), gt([seg(F, G), seg(C, D)], [seg(A, B)]),
            gt([seg(A, B), seg(C, D)], [seg(F, G)])]
    assert sorted(map(str, have)) == sorted(map(str, want)), "not any two of the three greater than the third"
    F_, G_ = xy(v[0]), xy(v[1])
    d0, r1, r2 = dist(F_, G_), dist(xy(v[2]), xy(v[3])), dist(xy(v[4]), xy(v[5]))
    x = (d0 ** 2 + r1 ** 2 - r2 ** 2) / (2 * d0)
    h2 = r1 ** 2 - x ** 2
    assert h2 > 0, "the circles do not meet"
    h = h2 ** 0.5
    e = (G_[0] - F_[0]) / d0, (G_[1] - F_[1]) / d0
    at = (F_[0] + x * e[0] - h * e[1], F_[1] + x * e[1] + h * e[0])
    return at, [eq([seg(F, n)], [seg(A, B)]), eq([seg(G, n)], [seg(C, D)])]


def _rotate(u, th):
    c, s = math.cos(th), math.sin(th)
    return (u[0] * c - u[1] * s, u[0] * s + u[1] * c)


def _turn(v_, w, u):
    """The signed angle turning the direction v_w onto v_u (radians)."""
    a, b = sub(w, v_), sub(u, v_)
    return math.atan2(cross(a, b), dot(a, b))


def _want_I23(v, n):
    """I.23: on the straight line AB, at its point A, construct an angle equal
    to the angle DCE (inputs A, B, D, C, E). The new point F only names the
    arm AF (FREE_ON): the angle FAB is DCE turned the same way, F answering
    to D and B to E, so the order of D and E chooses the side of AB. Its
    default place is as far from A as D is from C."""
    a, b, d, c, e = v
    A_, B_ = xy(a), xy(b)
    assert dist(A_, B_) > EPS and triangle(xy(d), xy(c), xy(e))
    w = _rotate(sub(B_, A_), _turn(xy(c), xy(e), xy(d)))
    at = add_at(A_, w, dist(xy(c), xy(d)))
    A, B, D, C, E_ = names(v)
    return at, [eq([ang(n, A, B)], [ang(D, C, E_)])]


# Constructions that make several points (a figure): the result is
# {"points": {name: [x, y], ...}, "facts": [...]}, the points in the order the
# construction names them, and a later step takes one of them as the step's
# component "#X" (`component`). The count each makes:
MAKES = {"c.I42": 3, "c.I44": 2, "c.I45": 2, "c.I46": 2}

# The straight lines each construction is given, as pairs of input positions (Euclid's enunciations: the
# given finite straight line, the given straight lines, the arms of the given angle, the sides of the given
# triangle or rectilineal figure). A function of the number of inputs, for c.I45's figure of any size.
def _figure_sides(k, n):
    return [(k + i, k + (i + 1) % (n - k)) for i in range(n - k)] if n > k else []


GIVEN_LINES = {
    "c.I1": lambda n: [(0, 1)], "c.I10": lambda n: [(0, 1)], "c.I46": lambda n: [(0, 1)],
    "c.I2": lambda n: [(1, 2)], "c.I11": lambda n: [(1, 2)], "c.I12": lambda n: [(1, 2)],
    "c.I31.line": lambda n: [(1, 2)], "c.I3": lambda n: [(3, 4)], "c.I3.on": lambda n: [(0, 1), (2, 3)],
    "c.I9": lambda n: [(1, 0), (1, 2)], "c.I22": lambda n: [(0, 1), (2, 3), (4, 5)],
    "c.I23": lambda n: [(0, 1), (3, 2), (3, 4)],
    "c.I42": lambda n: _figure_sides(0, 3) + [(4, 3), (4, 5)],
    "c.I44": lambda n: [(0, 1), (3, 2), (3, 4)] + _figure_sides(5, 8),
    "c.I45": lambda n: [(0, 1), (3, 2), (3, 4)] + _figure_sides(5, n),
}


def _new_names(ns, k):
    """The k names of the points a construction makes, one letter each."""
    assert isinstance(ns, str) and len(ns) == k and len(set(ns)) == k, f"{k} new names"
    return list(ns)


def new_names(rule):
    """Stand-in names for the points a construction makes, where only the
    kinds of its facts are wanted (the menu search)."""
    return "zyxw"[:MAKES[rule]] if rule in MAKES else "Z"


def _apply(A_, B_, U_, V_, W_, area):
    """I.44's figure: on AB the parallelogram ABXY whose angle ABX is the angle
    UVW turned the same way (X answering to U, B to V, A to W), of the area
    given. Returns the places of X and Y."""
    th = _turn(V_, W_, U_)
    assert abs(math.sin(th)) > EPS
    w = _rotate(sub(A_, B_), th)
    X_ = add_at(B_, w, area / (dist(A_, B_) * abs(math.sin(th))))
    return X_, (A_[0] + X_[0] - B_[0], A_[1] + X_[1] - B_[1])


def _want_I42(v, ns):
    """I.42: in the angle UVW construct a parallelogram equal to the triangle
    ABC (inputs A, B, C, U, V, W). Euclid's figure: E bisects BC, the angle
    CEF is UVW with F on the straight line through A parallel to BC, and G
    completes the parallelogram FECG (so B, E, C and F, A, G each lie on one
    straight line). New points E, F, G."""
    E, F, G = _new_names(ns, 3)
    a, b, c, u, vv, w = v
    A_, B_, C_ = xy(a), xy(b), xy(c)
    assert triangle(A_, B_, C_) and triangle(xy(u), xy(vv), xy(w))
    E_ = ((B_[0] + C_[0]) / 2, (B_[1] + C_[1]) / 2)
    th = abs(_turn(xy(vv), xy(w), xy(u)))
    sg = side(A_, B_, C_)
    d = _rotate(sub(C_, E_), sg * th)
    F_ = add_at(E_, d, _off_line(B_, C_, A_) / math.sin(th))
    G_ = (C_[0] + F_[0] - E_[0], C_[1] + F_[1] - E_[1])
    Cn, A, B, U, V, W = c["pt"], a["pt"], b["pt"], u["pt"], vv["pt"], w["pt"]
    return {E: E_, F: F_, G: G_}, [["pg", fig_name("pg", F + E + Cn + G)], eq([quad(F, E, Cn, G)], [tri(A, B, Cn)]),
                                   eq([ang(Cn, E, F)], [ang(U, V, W)])]


def _want_I44(v, ns):
    """I.44: to the straight line AB apply, in the angle UVW, a parallelogram
    equal to the triangle PQR (inputs A, B, U, V, W, P, Q, R): the
    parallelogram ABXY, its angle ABX the angle UVW turned the same way (the
    order of U and W chooses the side of AB). New points X, Y."""
    X, Y = _new_names(ns, 2)
    a, b, u, vv, w, p, q, r = v
    assert dist(xy(a), xy(b)) > EPS and triangle(xy(u), xy(vv), xy(w)) and triangle(xy(p), xy(q), xy(r))
    m = coords(v)
    A, B, U, V, W, P_, Q, R = names(v)
    X_, Y_ = _apply(xy(a), xy(b), xy(u), xy(vv), xy(w), _area([P_, Q, R], m))
    return {X: X_, Y: Y_}, [["pg", fig_name("pg", A + B + X + Y)], eq([quad(A, B, X, Y)], [tri(P_, Q, R)]),
                            eq([ang(A, B, X)], [ang(U, V, W)])]


def _want_I45(v, ns):
    """I.45, applied to a given straight line (as I.44 from I.42): to the
    straight line AB apply, in the angle UVW, a parallelogram equal to the
    rectilineal figure whose corners in order round it are the inputs after
    U, V, W (four or more, with no re-entrant angle). The parallelogram ABXY
    as c.I44. New points X, Y."""
    X, Y = _new_names(ns, 2)
    poly = v[5:]
    assert len(poly) >= 4
    # the figure first, each corner tested as soon as its point is read, so
    # that a binding that fails is refused early (the menu search)
    P_, turns = [], set()
    for p in poly:
        P_.append(xy(p))
        if len(P_) >= 3:
            turns.add(side(P_[-1], P_[-3], P_[-2]))
            assert turns in ({1}, {-1}), "not a figure without re-entrant angles"
    k = len(P_)
    turns |= {side(P_[(i + 2) % k], P_[i], P_[(i + 1) % k]) for i in (k - 2, k - 1)}
    assert turns in ({1}, {-1}), "not a figure without re-entrant angles"
    whole = sum(_turn(P_[i], P_[i - 1], P_[(i + 1) % k]) for i in range(k))
    assert abs(abs(whole) - k * math.pi + 2 * math.pi) < 1e-6, "a figure that turns more than once round"
    a, b, u, vv, w = v[:5]
    assert dist(xy(a), xy(b)) > EPS and triangle(xy(u), xy(vv), xy(w))
    m = coords(v)
    A, B, U, V, W = names(v[:5])
    fig = names(poly)
    X_, Y_ = _apply(xy(a), xy(b), xy(u), xy(vv), xy(w), _area(fig, m))
    return {X: X_, Y: Y_}, [["pg", fig_name("pg", A + B + X + Y)], eq([quad(A, B, X, Y)], [quad(*fig)]),
                            eq([ang(A, B, X)], [ang(U, V, W)])]


def _want_I46(v, ns):
    """I.46: on the straight line AB describe a square ABXY, on the left of
    the direction A to B (as c.I1, c.I11). New points X (next to B), Y."""
    X, Y = _new_names(ns, 2)
    a, b = v
    A_, B_ = xy(a), xy(b)
    assert dist(A_, B_) > EPS
    u = sub(B_, A_)
    return ({X: (B_[0] - u[1], B_[1] + u[0]), Y: (A_[0] - u[1], A_[1] + u[0])},
            [["sq", fig_name("sq", a["pt"] + b["pt"] + X + Y)]])


def _tool_points(v, r, want):
    """Check the result of a construction that makes several points: each a new
    name at a new place (one name, one place), at the computed place, with
    the construction's facts."""
    if not (isinstance(r, dict) and isinstance(r.get("points"), dict) and "facts" in r and "pt" not in r):
        return False
    ns = "".join(r["points"])
    try:
        ats, facts = want(v, ns)
    except AssertionError:
        return False
    seen = coords(v)
    for k in ns:
        at = tuple(r["points"][k])
        if not new_place(k, at, seen) or dist(at, ats[k]) >= 1e-6:
            return False
        seen[k] = at
    return sorted(map(str, r["facts"])) == sorted(map(str, facts))


WANT = {"c.I9": _want_I9, "c.I10": _want_I10, "c.I12": _want_I12, "c.I3": _want_I3_produced,
        "c.I3.on": _want_I3_on, "c.I11": _want_I11, "c.I1": _want_I1,
        "c.I31.line": _want_I31_line, "c.I2": _want_I2, "c.I22": _want_I22, "c.I23": _want_I23,
        "c.I42": _want_I42, "c.I44": _want_I44, "c.I45": _want_I45, "c.I46": _want_I46}

reg("c.I9", "execute", arity=3, check=lambda v, r: _tool_point(v, r, WANT["c.I9"], "c.I9"))
reg("c.I10", "execute", arity=2, check=lambda v, r: _tool_point(v, r, WANT["c.I10"]))
reg("c.I12", "execute", arity=3, check=lambda v, r: _tool_point(v, r, WANT["c.I12"]))
reg("c.I3", "execute", arity=5, check=lambda v, r: _tool_point(v, r, WANT["c.I3"]))
reg("c.I3.on", "execute", arity=5, check=lambda v, r: _tool_point(v, r, WANT["c.I3.on"]))
reg("c.I1", "execute", arity=2, check=lambda v, r: _tool_point(v, r, WANT["c.I1"]))
reg("c.I31.line", "execute", arity=3, check=lambda v, r: _tool_point(v, r, WANT["c.I31.line"], "c.I31.line"))
reg("c.I11", "execute", arity=3, check=lambda v, r: _tool_point(v, r, WANT["c.I11"], "c.I11"))
reg("c.I2", "execute", arity=3, check=lambda v, r: _tool_point(v, r, WANT["c.I2"]))
reg("c.I22", "execute", arity=9, check=lambda v, r: _tool_point(v, r, WANT["c.I22"]))
reg("c.I23", "execute", arity=5, check=lambda v, r: _tool_point(v, r, WANT["c.I23"], "c.I23"))
reg("c.I42", "execute", arity=6, check=lambda v, r: _tool_points(v, r, WANT["c.I42"]))
reg("c.I44", "execute", arity=8, check=lambda v, r: _tool_points(v, r, WANT["c.I44"]))
reg("c.I45", "execute", arity=None, check=lambda v, r: _tool_points(v, r, WANT["c.I45"]))
reg("c.I46", "execute", arity=2, check=lambda v, r: _tool_points(v, r, WANT["c.I46"]))




def _I33(v):
    """I.33: straight lines joining the ends of equal and parallel straight lines
    towards the same parts are equal and parallel. Inputs: AB = CD, AB parallel
    to CD, then A, B, C, D with A, C at the same end (AC, BD the joining lines),
    then any points the parallel is written with."""
    fe, fp = one_fact(v[0]), one_fact(v[1])
    a, b, c, d = v[2:6]
    named_in(v[2:6], fact_letters(fe))
    A, B, C, D = names(v[2:6])
    extras(v, 6)
    m = coords(v)
    assert fe == eq([seg(A, B)], [seg(C, D)])
    assert lines_match(fp, m, (A, B), (C, D))
    assert dot(sub(xy(b), xy(a)), sub(xy(d), xy(c))) > 0     # towards the same parts
    return [eq([seg(A, C)], [seg(B, D)]), par(A + C, B + D)]


def _I35_36(v, same):
    """I.35/I.36: parallelograms on the same base, or on equal bases in one
    straight line, and between the same parallels are equal. Inputs: the bases'
    equality (for one base, its equality with itself), the parallel, the two parallelograms,
    then their vertices in the parallelograms' order, then the points the
    parallel is written with that are not vertices, in the order written, each
    once. Each parallelogram's first two vertices are its base."""
    # read each parallelogram, then its vertices, then the parallel, then the
    # bases' equality, so that a mismatch fails at the first input that shows it
    q1, q2 = v[4:8], v[8:12]

    def adjacent(nm, x, y):
        i = nm.index(x)
        return y in (nm[(i + 1) % 4], nm[(i - 1) % 4])

    def vertex(nm, ps, k, before):
        """The k-th vertex of the figure nm, in order after `before` (read one
        point at a time, so that a wrong point fails when it is read)."""
        x = ps[k]["pt"]
        assert x in nm and x not in before and (not before or adjacent(nm, before[-1], x))
        return before + [x]
    # the bases' equality first: it names both bases (one base twice for I.35)
    fb = one_fact(v[0])
    x, y = _match_sides(fb)
    assert x.startswith("s:") and y.startswith("s:") and (x == y) == same
    p1 = one_fact(v[2])
    assert p1[0] == "pg"
    p2 = one_fact(v[3])
    assert p2[0] == "pg"
    # each base is a side of its parallelogram (read before the vertices, so
    # that a mismatch fails before any point is read; the menu search's runs)
    sides = lambda nm: {"".join(sorted(nm[i] + nm[(i + 1) % 4])) for i in range(4)}
    bx, by = letters(x), letters(y)
    assert any(set(sides(p1[1])) >= {"".join(sorted(s1))} and set(sides(p2[1])) >= {"".join(sorted(s2))}
               for s1, s2 in ((bx, by), (by, bx))), "the bases are not the parallelograms' sides"
    n1 = []
    for k in range(4):
        n1 = vertex(p1[1], q1, k, n1)
    # the second base first: I.35 is on one base, I.36 on two (trace review 4
    # S3), and the bases' equality names them
    n2 = vertex(p2[1], q2, 0, [])
    if same:
        assert n2[0] in n1[:2], "I.35 is on the same base"
    n2 = vertex(p2[1], q2, 1, n2)
    assert (set(n1[:2]) == set(n2)) == same, "I.35 is on the same base, I.36 on equal bases"
    assert one_fact(v[0]) == eq([seg(n1[0], n1[1])], [seg(*n2)])
    for k in (2, 3):
        n2 = vertex(p2[1], q2, k, n2)
    fp = one_fact(v[1])
    assert fp[0] == "par"
    want = [k for k in dict.fromkeys(fp[1] + fp[2]) if k not in n1 + n2]
    assert len(v) == 12 + len(want)
    for k, p in zip(want, v[12:]):
        assert p["pt"] == k
    m = coords(v)
    b1, b2 = (n1[0], n1[1]), (n2[0], n2[1])
    t1, t2 = (n1[2], n1[3]), (n2[2], n2[3])
    base_line = [k for k in (fp[1], fp[2]) if all(collinear(m[k[0]], m[k[1]], m[x], ask=2) for x in b1 + b2)]
    top_line = [k for k in (fp[1], fp[2]) if all(collinear(m[k[0]], m[k[1]], m[x], ask=2) for x in t1 + t2)]
    assert base_line and top_line and base_line != top_line
    fb = one_fact(v[0])
    assert fb == eq([seg(*b1)], [seg(*b2)])
    return eq([quad(*n1)], [quad(*n2)])


def _sq_figure(v):
    """The square described on a straight line is the square on it (Def. 30 with
    I.46): the square figure ABCD is the square on its side AB. Inputs: the square,
    then the two ends of one of its sides."""
    f = one_fact(v[0])
    assert f[0] == "sq"
    X, Y = names(v[1:3])
    nm = f[1]
    sides = {frozenset((nm[i], nm[(i + 1) % 4])) for i in range(4)}
    assert frozenset((X, Y)) in sides
    return eq([quad(*nm)], [sq(X, Y)])


reg("I.33", "infer", arity=None, extras=6, run=_I33)
reg("I.35", "infer", arity=None, extras=12, run=lambda v: _I35_36(v, same=True))
reg("I.36", "infer", arity=None, extras=12, run=lambda v: _I35_36(v, same=False))
reg("lem.square_figure", "infer", arity=3, run=_sq_figure)

# ---- indirect proof (note 51): contradiction and the denial of unequals

def _whole_part_sum(v):
    """Axiom 9, read on a sum: a whole made up of parts is greater than any one part.
    Input: the whole equal to its parts (at least two); the part named second."""
    f = one_fact(v[0])
    a, b = eq_sides_of(f)
    whole, parts = (a, b) if len(a) == 1 else (b, a)
    assert len(whole) == 1 and len(parts) >= 2
    return [gt(whole, [p]) for p in parts]


def _absurd(v):
    """Two facts that cannot both hold: X equal to Y and X greater than Y (or Y than X),
    or a statement and its denial."""
    f, g = one_fact(v[0]), one_fact(v[1])
    for e, u in ((f, g), (g, f)):
        if u[0] == "not" and list(u[1]) == list(e):
            return ["absurd"]
        if e[0] == "=" and u[0] == ">" and sorted([u[1], u[2]]) == sorted([e[1], e[2]]):
            return ["absurd"]
        if e[0] == ">" and u[0] == ">" and e[1] == u[2] and e[2] == u[1]:
            return ["absurd"]
    raise AssertionError("the facts are not incompatible")


reg("ax.whole_part_sum", "infer", arity=1, run=_whole_part_sum)
reg("ax.absurd", "infer", arity=2, run=_absurd, contradiction=True)


# ---- the rest of Book I's theorems (note 134 §3 step 0: Π holds every
#      statement of the target, not only those the traces so far needed)

def _adjacent(nm, x, y):
    """x and y are neighbouring corners of the figure named nm."""
    i = nm.index(x)
    return y in (nm[(i + 1) % len(nm)], nm[(i - 1) % len(nm)])


def _corners_in_order(nm, ps):
    """The points ps are the corners of the figure nm in its order round it
    (from any corner, either way), read one point at a time so that a wrong
    point fails when it is read."""
    out = []
    for p in ps:
        x = p["pt"]
        assert x in nm and x not in out and (not out or _adjacent(nm, out[-1], x))
        out.append(x)
    return out


def _I7(v):
    """I.7: on one straight line AB, two straight lines AC, BC from its ends
    meeting at C cannot be equal, each to each, to two others AD, BD from the
    same ends meeting at another point D on the same side of it. Inputs:
    AC = AD, BC = BD, then A, B, C, D (C and D two places: one name, one
    place); the result is the contradiction (note 51)."""
    f1, f2 = one_fact(v[0]), one_fact(v[1])
    a, b, c, d = v[2:6]
    named_in((a,), fact_letters(f1))
    named_in((b,), fact_letters(f2))
    named_in((c, d), fact_letters(f1) & fact_letters(f2))
    A, B, C, D = names(v[2:6])
    assert f1 == eq([seg(A, C)], [seg(A, D)]) and f2 == eq([seg(B, C)], [seg(B, D)]), \
        "not two pairs of equal straight lines from the ends of AB"
    assert same_side(xy(c), xy(d), xy(a), xy(b))
    return ["absurd"]


def _I14(v):
    """I.14: with the straight line AB, at its point B, two straight lines BC,
    BD not on the same side of it make the adjacent angles ABC, ABD together
    equal to two right angles: CB and BD are in one straight line. Inputs the
    equality, then A, B, C, D. The result is the straight line as a proved
    fact (a proof is one of the sources of an exact relation, note 61 F2)."""
    f = one_fact(v[0])
    x, y = eq_sides_of(f)
    assert ["R", "R"] in (x, y), "not two right angles"
    angs = x if y == ["R", "R"] else y
    assert len(angs) == 2 and all(t.startswith("a:") for t in angs), "not two angles"
    a, b, c, d = v[1:5]
    named_in((b,), {letters(t)[1] for t in angs})
    named_in((a,), set(letters(angs[0])[::2]) & set(letters(angs[1])[::2]))
    named_in((c, d), fact_letters(f))
    A, B, C, D = names(v[1:5])
    assert f == eq([ang(A, B, C), ang(A, B, D)], ["R", "R"]), "not the adjacent angles at B"
    assert opposite_sides(xy(c), xy(d), xy(a), xy(b))
    return norm(["line", C + B + D])


def _I21(v):
    """I.21: on the side BC of the triangle ABC, two straight lines BD, DC from
    its ends meet at D within the triangle: they are together less than BA,
    AC, but contain a greater angle. Inputs A, B, C, D; result both."""
    a, b, c, d = v
    A_, B_, C_, D_ = (xy(p) for p in v)
    assert triangle(A_, B_, C_)
    assert same_side(D_, A_, B_, C_) and same_side(D_, C_, A_, B_) and same_side(D_, B_, A_, C_), \
        "D is not within the triangle"
    A, B, C, D = names(v)
    return [gt([seg(B, A), seg(A, C)], [seg(B, D), seg(D, C)]), gt([ang(B, D, C)], [ang(B, A, C)])]


def _I24(v):
    """I.24: two triangles have two sides equal to two sides each to each,
    and the angle contained by the equal sides in one greater than in the
    other: its base is greater. Inputs AB = DE, AC = DF and the angle BAC
    greater than EDF; result BC greater than EF."""
    f1, f2, f3 = (one_fact(x) for x in v[:3])
    assert f3[0] == ">"
    g, h = single(f3[1]), single(f3[2])
    assert g and h and g.startswith("a:") and h.startswith("a:"), "not one angle greater than another"
    sides = {tuple(sorted(_match_sides(f1))), tuple(sorted(_match_sides(f2)))}
    X, V, Y = letters(g)
    U, W, Z = letters(h)
    assert g != h, "one angle given twice"
    for X2, Y2 in ((U, Z), (Z, U)):
        want = {tuple(sorted([seg(V, X), seg(W, X2)])), tuple(sorted([seg(V, Y), seg(W, Y2)]))}
        if sides == want:
            return gt([seg(X, Y)], [seg(X2, Y2)])
    raise AssertionError("not two sides each to each about the unequal angles")


def _I24_tris(facts):
    """I.24's triangles: one at each angle of its inequality."""
    f3 = one_fact(facts[2])
    assert f3 is not None and f3[0] == ">"
    g, h = single(f3[1]), single(f3[2])
    assert g and h
    return [letters(g), letters(h)]


def _I25(v):
    """I.25: two triangles have two sides equal to two sides each to each,
    and the base of one greater than the base of the other: the angle
    contained by the equal sides is greater in that one. Inputs AB = DE,
    AC = DF and BC greater than EF; result the angle BAC greater than EDF."""
    assert two_sides(one_fact(v[0]), one_fact(v[1]))
    (p1, q1), (p2, q2) = (_match_sides(one_fact(x)) for x in v[:2])
    f3 = one_fact(v[2])
    assert f3[0] == ">"
    b1, b2 = single(f3[1]), single(f3[2])
    assert b1 and b2 and b1.startswith("s:") and b2.startswith("s:"), "not one base greater than another"
    for P1, Q1 in ((p1, q1), (q1, p1)):
        for P2, Q2 in ((p2, q2), (q2, p2)):
            c1 = set(letters(P1)) & set(letters(P2))
            c2 = set(letters(Q1)) & set(letters(Q2))
            if len(c1) != 1 or len(c2) != 1:
                continue
            A, D = c1.pop(), c2.pop()
            X, Y = letters(P1).replace(A, ""), letters(P2).replace(A, "")
            U, W = letters(Q1).replace(D, ""), letters(Q2).replace(D, "")
            if len({A, X, Y}) == 3 and len({D, U, W}) == 3 and b1 == seg(X, Y) and b2 == seg(U, W):
                return gt([ang(X, A, Y)], [ang(U, D, W)])
    raise AssertionError("not two sides each to each and their bases")


def _I41(v):
    """I.41: a parallelogram with the same base as a triangle and in the same
    parallels is double of the triangle. Inputs: the parallel (the base's
    straight line and the one through the corners opposite it), the
    parallelogram, its corners in its order (the first two its base), the
    triangle's vertex, then the points the parallel is written with that are
    not among them, in the order written, each once; result the
    parallelogram equal to the triangle twice."""
    fg = one_fact(v[1])
    assert fg[0] == "pg"
    n = _corners_in_order(fg[1], v[2:6])
    V = v[6]["pt"]
    fp = one_fact(v[0])
    assert fp[0] == "par"
    extras(v, 7)
    m = coords(v)
    X, Y = n[0], n[1]
    on = lambda L, xs: all(collinear(m[L[0]], m[L[1]], m[x], ask=2) for x in xs)
    base = [L for L in (fp[1], fp[2]) if on(L, (X, Y))]
    top = [L for L in (fp[1], fp[2]) if on(L, (n[2], n[3], V))]
    assert base and top and base != top, "not the base's parallel and the parallel through the vertex"
    return eq([quad(*n)], [tri(X, Y, V), tri(X, Y, V)])


def _I43(v):
    """I.43: in the parallelogram ABCD the complements of the parallelograms
    about the diameter AC are equal. Inputs: the parallelogram ABCD, the
    parallelogram about the diameter at A (AEKH), the one at C (CFKG), then
    A, B, C, D in the first's order, E on AB, F on BC, G on CD, H on DA and K
    on AC; result the complements EBFK and HKGD equal."""
    big, p1, p2 = (one_fact(x) for x in v[:3])
    assert big[0] == "pg" and p1[0] == "pg" and p2[0] == "pg"
    ps = v[3:12]
    A, B, C, D = _corners_in_order(big[1], ps[:4])
    e, f, g, h, k = ps[4:9]
    named_in((e, h, k), set(p1[1]))
    named_in((f, g, k), set(p2[1]))
    E, F, G, H, K = names(ps[4:9])
    for fig, corner, s1, s2 in ((p1[1], A, E, H), (p2[1], C, F, G)):
        assert set(fig) == {corner, s1, s2, K} and _adjacent(fig, corner, s1) and _adjacent(fig, corner, s2), \
            "not a parallelogram about the diameter"
    m = {p["pt"]: xy(p) for p in ps}
    for x, y, z in ((A, E, B), (B, F, C), (C, G, D), (D, H, A), (A, K, C)):
        assert between(m[x], m[y], m[z]), f"{y} is not on {x}{z}"
    return eq([quad(E, B, F, K)], [quad(H, K, G, D)])


reg("I.7", "infer", arity=6, run=_I7, contradiction=True)
reg("I.14", "infer", arity=5, run=_I14)
reg("I.21", "infer", arity=4, run=_I21)
_treg("I.24", _I24, 3, 2, _I24_tris, of_facts=True)
_treg("I.25", _I25, 3, 2, _tri_by_angle)
reg("I.41", "infer", arity=None, extras=7, run=_I41)
reg("I.43", "infer", arity=12, run=_I43)


# --- area: Book II's Definitions 1 and 2, the later books' notions the area
#     items name (DOMAIN.md, the trace test: a notion a later book defines
#     enters by its definition, and every property of it the solution needs is
#     proved inside from Book I). Each is a magnitude term of its own kind, so
#     that the item's statement can name it and only its definition reads it.

def rect(a, b, c, d):
    """The term for the rectangle contained by the straight lines AB and CD
    (Book II Def. 1): "r:" and the two segments' letters, each segment's
    sorted and the two in order, e.g. "r:ABAF"."""
    x, y = sorted(["".join(sorted(a + b)), "".join(sorted(c + d))])
    return "r:" + x + y


def gnomon(*vs):
    """The term for a gnomon (Book II Def. 2), named by the corners of its
    outline in order round it: "n:" and the least rotation or reflection,
    as a rectilineal figure is named (`quad`)."""
    return "n:" + quad(*vs)[2:]


def _def_II_1_options(v):
    """Book II Def. 1: any rectangular parallelogram is said to be contained by
    the two straight lines containing the right angle. Inputs: the
    parallelogram, then the right angle at one of its corners (an angle whose
    arms are the two sides of the figure at that corner), then optionally an
    equality of one of those sides, or of each, with another straight line;
    result: the parallelogram is the rectangle contained by those two sides, or
    by the lines equal to them. Euclid reads the definition so: "AE is the
    rectangle contained by AB, BC, for it is contained by AB, BE, and BE is
    equal to BC" (II.3; Heath's text). That two figures contained by equal
    straight lines are equal is a theorem (I.4, I.34), which no step here
    takes: the definition names the one figure. An equality of the one side with
    the other (AB equal to AD, of the figure contained by AB, AD) names either
    side as the one it puts another line for, so it has two readings, and the
    step writes the one it takes."""
    fg, fr = one_fact(v[0]), one_fact(v[1])
    assert fg is not None and fg[0] == "pg", "not a parallelogram"
    x, y = eq_sides_of(fr)
    assert ["R"] in (x, y), "not a right angle"
    a = single(y if x == ["R"] else x)
    assert a is not None and a.startswith("a:"), "not a right angle"
    X, V, Y = letters(a)
    nm = fg[1]
    assert all(p in nm for p in (X, V, Y)) and _adjacent(nm, V, X) and _adjacent(nm, V, Y), \
        "not an angle of the parallelogram"
    eqs = []
    for f in v[2:]:
        p, q = _match_sides(one_fact(f))
        assert p.startswith("s:") and q.startswith("s:"), "not an equality of straight lines"
        eqs.append((p, q))

    def readings(sides, used, rest):
        # each equality puts the other straight line for a side of the right angle it names, a side once
        if not rest:
            yield sides
            return
        (p, q), more = rest[0], rest[1:]
        for i in (0, 1):
            if not used[i] and sides[i] in (p, q):
                s2, u2 = list(sides), list(used)
                s2[i], u2[i] = (q if sides[i] == p else p), True
                yield from readings(s2, u2, more)
    out = []
    for s1, s2 in readings([seg(X, V), seg(V, Y)], [False, False], eqs):
        r = eq([quad(*nm)], [rect(*letters(s1), *letters(s2))])
        if r not in out:
            out.append(r)
    assert out, "an equality names no side of the right angle"
    return out


def _def_II_2(v):
    """Book II Def. 2: in any parallelogrammic area, any one of the
    parallelograms about its diameter with the two complements is called a
    gnomon. Inputs as I.43's: the parallelogram ABCD, the parallelogram about
    the diameter AC at A (AEKH, the one the gnomon leaves out), the one at C
    (CFKG, the one it takes), then A, B, C, D in the first's order, E on AB, F
    on BC, G on CD, H on DA and K on AC. Result: the gnomon whose outline runs
    E, B, C, D, H, K is the parallelogram CFKG with the complements EBFK and
    HKGD."""
    big, p1, p2 = (one_fact(x) for x in v[:3])
    assert big[0] == "pg" and p1[0] == "pg" and p2[0] == "pg", "not three parallelograms"
    ps = v[3:12]
    A, B, C, D = _corners_in_order(big[1], ps[:4])
    e, f, g, h, k = ps[4:9]
    named_in((e, h, k), set(p1[1]))
    named_in((f, g, k), set(p2[1]))
    E_, F_, G_, H_, K_ = names(ps[4:9])
    for fig, corner, s1, s2 in ((p1[1], A, E_, H_), (p2[1], C, F_, G_)):
        assert set(fig) == {corner, s1, s2, K_} and _adjacent(fig, corner, s1) and _adjacent(fig, corner, s2), \
            "not a parallelogram about the diameter"
    m = {p["pt"]: xy(p) for p in ps}
    for x, y, z in ((A, E_, B), (B, F_, C), (C, G_, D), (D, H_, A), (A, K_, C)):
        assert between(m[x], m[y], m[z]), f"{y} is not on {x}{z}"
    return eq([gnomon(E_, B, C, D, H_, K_)], [quad(C, F_, K_, G_), quad(E_, B, F_, K_), quad(H_, K_, G_, D)])


reg("def.II.1", "infer", arity=None, options=_def_II_1_options, check=lambda v, r: r in _def_II_1_options(v))
reg("def.II.2", "infer", arity=12, run=_def_II_2)


def circ(o):
    """The name of a drawn or given circle: its centre and the point it was drawn through."""
    assert isinstance(o, dict) and isinstance(o.get("circle"), list) and len(o["circle"]) == 2, "not a circle"
    return "".join(o["circle"])


def on_circle(x, cn, facts=()):
    """x lies on the circle cn by a step or a datum: the point it was drawn
    through, a point marked or taken on it, or a fact ["on", x, cn]."""
    n = x["pt"]
    return n == cn[1] or {"circle": [cn[0], cn[1]]} in (x.get("on") or []) or \
        any(one_fact(f) == ["on", n, cn] for f in facts)


def _on_all(ps, cn, facts):
    """Each point lies on the circle, read one point at a time; every fact
    given is an "on" fact about one of them (no input is idle)."""
    for p in ps:
        assert is_point(p) and on_circle(p, cn, facts), f"{p['pt']} is not on the circle {cn} by any step or datum"
    ns = {p["pt"] for p in ps}
    for f in facts:
        g = one_fact(f)
        assert g is not None and g[0] == "on" and g[1] in ns and g[2] == cn, "a fact that is not one of these points on the circle"


def _circle_of(o, c, p):
    """The circle o with its centre c and the point p it was drawn through."""
    cn = circ(o)
    assert o["circle"] == [c["pt"], p["pt"]], "not the circle's centre and the point it was drawn through"
    return cn


def _circle_readings(v):
    """Def. 15: a circle is a figure contained by one line such that all the
    straight lines falling on it from the centre are equal. Inputs the circle,
    its centre C, the point P it was drawn through, then
    - a point Q on it (marked or taken there): CP equals CQ (the radii);
    - a point X and the fact that X is on it: CP equals CX;
    - a point X and CX equal to, less than or greater than CP: X is on the
      circumference, within the circle or without it (the definition read the
      other way, as Book III reads it);
    - a point X and that X is within or without (or not within, not without):
      CX is less (greater, not less, not greater) than CP."""
    if len(v) == 4:
        return _circle_radii(v)
    o, c, p, x, f = v
    cn = _circle_of(o, c, p)
    f = one_fact(f)
    assert f is not None, "not one fact"
    C, X = c["pt"], x["pt"]
    r, d = seg(C, p["pt"]), seg(C, X)
    readings = [(["on", X, cn], eq([r], [d])), (eq([r], [d]), ["on", X, cn]),
                (gt([r], [d]), ["in", X, cn]), (gt([d], [r]), ["out", X, cn]),
                (["in", X, cn], gt([r], [d])), (["out", X, cn], gt([d], [r])),
                (["not", ["in", X, cn]], ["not", gt([r], [d])]), (["not", ["out", X, cn]], ["not", gt([d], [r])])]
    for have, out in readings:
        if f == have:
            return out
    raise AssertionError("not where X lies, nor its distance from the centre against the radius")


def _equal_circles(v):
    """III Def. 1: equal circles are those whose radii are equal. Inputs the
    two circles and their radii equal (each from its centre to the point it
    was drawn through): the circles are equal; or the circles equal: their
    radii are equal."""
    if len(v) == 1:
        x, y = eq_sides_of(one_fact(v[0]))
        a, b = single(x), single(y)
        assert a and b and a.startswith("c:") and b.startswith("c:"), "not two circles equal"
        return eq([seg(*letters(a))], [seg(*letters(b))])
    o1, o2, f = v
    c1, c2 = circ(o1), circ(o2)
    assert c1 != c2, "one circle given twice"
    assert one_fact(f) == eq([seg(*c1)], [seg(*c2)]), "not the radii of the two circles equal"
    return eq(["c:" + c1], ["c:" + c2])


def _touch_line(v):
    """III Def. 2: a straight line touches a circle which, meeting the circle
    and being produced, does not cut it. Two readings:
    - the touching line TU and a point X on it other than T: X is not within
      the circle;
    - the circle, its centre and the point it was drawn through, a point T on
      the circle, a point U, and any point X of the straight line TU other
      than T (taken there freely, so that what is shown of X is shown of every
      point of the line) without the circle: TU touches the circle at T."""
    if len(v) == 4:
        f = one_fact(v[0])
        assert f is not None and f[0] == "touch", "not a touching line"
        t_, u, x = v[1:]
        assert t_["pt"] == f[2][0] and u["pt"] == f[2][1], "not the touching line's points"
        assert collinear(xy(t_), xy(u), xy(x), ask=2), "X is not on the touching line"
        return ["not", ["in", x["pt"], f[1]]]
    o, c, p, t_, u, x, f = v[:7]
    cn = _circle_of(o, c, p)
    _on_all([t_], cn, v[7:])
    T, U, X = t_["pt"], u["pt"], x["pt"]
    assert one_fact(f) == ["out", X, cn], "not X without the circle"
    assert collinear(xy(t_), xy(u), xy(x), ask=2), "X is not on the straight line TU"
    return ["touch", cn, T + U]


def _touch_circles(v):
    """III Def. 3: circles are said to touch one another which, meeting one
    another, do not cut one another. Two readings:
    - the touching and a point X of one circle other than the contact: X is
      not within the other (touching without), or not without the circle it
      touches within (touching within);
    - the two circles, each with its centre and the point it was drawn
      through, a point T on both, and any point X of the second other than T
      (taken there freely) without the first (within it): the circles touch at
      T, each without the other (the second within the first)."""
    if len(v) == 2:
        f = one_fact(v[0])
        assert f is not None and f[0] in ("touch_out", "touch_in"), "not two circles touching"
        c1, c2, T = f[1], f[2], f[3]
        x = v[1]
        assert x["pt"] != T, "X is the contact"
        if f[0] == "touch_in":
            assert on_circle(x, c2), "X is not on the circle within"
            return ["not", ["out", x["pt"], c1]]
        if on_circle(x, c1):
            return ["not", ["in", x["pt"], c2]]
        assert on_circle(x, c2), "X is on neither circle"
        return ["not", ["in", x["pt"], c1]]
    o1, k1, p1, o2, k2, p2, t_, x, f = v[:9]
    c1, c2 = _circle_of(o1, k1, p1), _circle_of(o2, k2, p2)
    assert c1 != c2, "one circle given twice"
    ons = v[9:]
    for p in (t_,):
        assert on_circle(p, c1, ons) and on_circle(p, c2, ons), "T is not on both circles"
    assert on_circle(x, c2, ons), "X is not on the second circle"
    for g in ons:
        g1 = one_fact(g)
        assert g1 is not None and g1[0] == "on" and g1[1] in (t_["pt"], x["pt"]) and g1[2] in (c1, c2), "an idle fact"
    T, X = t_["pt"], x["pt"]
    f = one_fact(f)
    if f == ["out", X, c1]:
        a, b = sorted([c1, c2])
        return ["touch_out", a, b, T]
    if f == ["in", X, c1]:
        return ["touch_in", c1, c2, T]
    raise AssertionError("not X without or within the first circle")


def _right_at(f):
    """A fact saying an angle XEY is a right angle: (the ends X, Y, the vertex E)."""
    assert f is not None and f[0] == "=", "not a right angle"
    sides = [x for x in (f[1], f[2]) if x == ["R"]]
    other = f[2] if f[1] == ["R"] else f[1]
    assert sides and len(other) == 1 and other[0].startswith("a:"), "not a right angle"
    X, E, Y = letters(other[0])
    return (X, Y), E


def _foot_on(f, O, E, a, b):
    """f says the straight line from O falls at right angles on the straight
    line ab at E (E on ab). Each point is checked against the fact's letters
    as it is read."""
    ends, vtx = _right_at(f)
    assert O["pt"] in ends, "not the perpendicular from this centre"
    assert E["pt"] == vtx, "not the foot of the perpendicular"
    other = ends[1] if O["pt"] == ends[0] else ends[0]
    A, B = a["pt"], b["pt"]
    assert other in (A, B), "not the perpendicular on this straight line"
    assert f in (eq([ang(O["pt"], E["pt"], A)], ["R"]), eq([ang(O["pt"], E["pt"], B)], ["R"])), \
        "not the perpendicular from the centre on the straight line"
    assert collinear(xy(a), xy(b), xy(E), ask=2), "the foot is not on the straight line"


def _foot_points(v, k, f):
    """Read the centre, foot and ends v[k..k+3] of the perpendicular in f one
    at a time, checking each against f's letters as it is read; then the
    whole of _foot_on. The first end is the end of the right angle's arm."""
    ends, vtx = _right_at(f)
    O = v[k]
    assert O["pt"] in ends, "not the perpendicular from this centre"
    E = v[k + 1]
    assert E["pt"] == vtx, "not the foot of the perpendicular"
    other = ends[1] if O["pt"] == ends[0] else ends[0]
    # the straight line is named first by the point on the right angle's arm
    # (one name for each straight line, so a menu meets each line once)
    a = v[k + 2]
    assert a["pt"] == other, "not the perpendicular on this straight line"
    b = v[k + 3]
    _foot_on(f, O, E, a, b)
    return O, E, a, b


def _chord(o, a, b):
    return o + "".join(sorted(a + b))


def _distance(v, rel):
    """III Defs. 4 and 5: in a circle straight lines are equally distant from
    the centre when the perpendiculars drawn to them from the centre are
    equal; and that one is at a greater distance on which the greater
    perpendicular falls. Inputs: OE equal to PF (Def. 4) or PF greater than
    OE (Def. 5), the perpendicular OE on AB and PF on CD (each a right angle
    at its foot), then O, E, A, B, P, F, C, D (O and P the centres, one point
    for one circle): AB and CD are equally distant, or CD is the farther; or
    that statement in place of the perpendiculars' relation: the relation.
    The relation comes first and each perpendicular is matched to it as it is
    read, before any point, so a wrong choice fails at once."""
    f0 = one_fact(v[0])
    assert f0 is not None, "not a fact"
    stmt_first = f0[0] in ("eqdist", "farther")
    if stmt_first:
        assert f0[0] == ("eqdist" if rel == "=" else "farther"), "not the statement of this definition"
    else:
        assert f0[0] == rel and len(f0[1]) == 1 and len(f0[2]) == 1, "not the perpendiculars' relation"
        assert f0[1][0].startswith("s:") and f0[2][0].startswith("s:"), "not the perpendiculars' relation"
        m1, m2 = set(letters(f0[1][0])), set(letters(f0[2][0]))
        # the relation names OE and PF in its own order: OE = PF, or PF > OE
        want = {1: m1, 2: m2} if rel == "=" else {1: m2, 2: m1}
    perps = []
    for k in (1, 2):
        f = one_fact(v[k])
        e, x = _right_at(f)
        if not stmt_first:
            # the perpendicular runs from an end of the right angle to its foot
            assert any({x, o} == want[k] for o in e), "not the perpendiculars' relation"
        perps.append(f)
    assert perps[0] != perps[1], "one perpendicular given twice"
    if not stmt_first:
        # the letters the facts fix are held to the inputs' distinctness now,
        # before any point is read: the feet E, F differ from each other and
        # from the other centre, and the first end of each straight line (the
        # arm of its right angle) from the other perpendicular's foot
        (ea, xa), (eb, xb) = _right_at(perps[0]), _right_at(perps[1])
        oa = (want[1] - {xa}).pop()
        ob = (want[2] - {xb}).pop()
        arm_a = [y for y in ea if y != oa][0]
        arm_b = [y for y in eb if y != ob][0]
        assert len({xa, xb, oa}) == 3 and len({xa, xb, ob}) == 3, "a foot given as another point"
        assert arm_a not in (xb, ob, oa) and arm_b not in (xa, oa, ob), "a straight line through another perpendicular's point"
    perp1, perp2 = perps
    if not stmt_first:
        (e1, x1), (e2, x2) = _right_at(perp1), _right_at(perp2)
        s1, s2 = [{x1, o} for o in e1], [{x2, o} for o in e2]
        assert (m1 in s1 and m2 in s2) or (m1 in s2 and m2 in s1), "not the perpendiculars' relation"
    O, E, A, B = _foot_points(v, 3, perp1)
    Pp, F, C, D = _foot_points(v, 7, perp2)
    ab, cd = _chord(O["pt"], A["pt"], B["pt"]), _chord(Pp["pt"], C["pt"], D["pt"])
    assert ab != cd, "one straight line given twice"
    if rel == "=":
        stmt, measure = ["eqdist", *sorted([ab, cd])], eq([seg(O["pt"], E["pt"])], [seg(Pp["pt"], F["pt"])])
    else:
        stmt, measure = ["farther", cd, ab], gt([seg(Pp["pt"], F["pt"])], [seg(O["pt"], E["pt"])])
    if stmt_first:
        assert f0 == stmt, "not the statement about these straight lines"
        return measure
    assert f0 == measure, "not the perpendiculars' relation"
    return stmt


def seg_name(a, d, b):
    """A segment's name: its base's ends in order of their letters, the point
    of its circumference between them."""
    a, b = sorted([a, b])
    return a + d + b


def _segment(v):
    """III Def. 6: a segment of a circle is the figure contained by a straight
    line and a circumference of a circle. Inputs the circle, then A, D, B on it
    (and the facts that put them there, if any): the straight line AB cuts off
    the segment whose circumference passes through D."""
    o, a, d, b = v[:4]
    cn = circ(o)
    _on_all([a, d, b], cn, v[4:])
    A, D, B = a["pt"], d["pt"], b["pt"]
    assert len({A, D, B}) == 3, "one point given twice"
    return ["segment", cn, seg_name(A, D, B)]


def _angle_in(v):
    """III Def. 8: an angle in a segment is the angle which, when a point is
    taken on the circumference of the segment and straight lines are joined
    from it to the extremities of the straight line which is the base of the
    segment, is contained by the straight lines so joined. Inputs the segment,
    its base's ends A and B, the point D its circumference passes through, a
    point E on the circle on the same side of AB as D (or D itself), and the
    fact that puts E on the circle, if any: the angle AEB is in the segment."""
    f = one_fact(v[0])
    assert f is not None and f[0] == "segment", "not a segment"
    a, d, b, e = v[1:5]
    cn, nm = f[1], f[2]
    assert nm == seg_name(a["pt"], d["pt"], b["pt"]) and d["pt"] == nm[1], "not the segment's base and circumference"
    _on_all([e], cn, v[5:])
    E = e["pt"]
    assert E not in (a["pt"], b["pt"]), "E is an end of the base"
    assert E == d["pt"] or same_side(xy(e), xy(d), xy(a), xy(b)), "E is not on the circumference of the segment"
    return ["angle_in", ang(a["pt"], E, b["pt"]), cn, nm]


def _similar(v):
    """III Def. 11: similar segments of circles are those which admit equal
    angles, or in which the angles are equal to one another. Inputs the
    segments similar and an angle in each: the angles are equal; or an angle
    in each and the angles equal: the segments are similar."""
    fs = [one_fact(x) for x in v]
    assert all(f is not None for f in fs), "not three facts"
    if fs[0][0] == "similar":
        s, g, h = fs
        assert g[0] == "angle_in" and h[0] == "angle_in", "not an angle in each segment"
        assert sorted([g[2:], h[2:]]) == sorted([s[1], s[2]]), "not an angle in each of the similar segments"
        return eq([g[1]], [h[1]])
    g, h, e = fs
    assert g[0] == "angle_in" and h[0] == "angle_in", "not an angle in each segment"
    assert g[2:] != h[2:], "one segment given twice"
    assert e == eq([g[1]], [h[1]]), "not the angles in them equal"
    return ["similar", *sorted([g[2:], h[2:]])]


def _fit(v):
    """IV Def. 7: a straight line is said to be fitted into a circle when its
    extremities are on the circumference of the circle. Inputs the circle and
    the ends A, B (and the facts that put them on it, if any): AB is fitted
    into it; or AB fitted into it and one end: that end is on the circle."""
    if len(v) == 2 and one_fact(v[0]) is not None:
        f = one_fact(v[0])
        assert f[0] == "fit" and v[1]["pt"] in f[1], "not an end of the straight line fitted"
        return ["on", v[1]["pt"], f[2]]
    o, a, b = v[:3]
    cn = circ(o)
    _on_all([a, b], cn, v[3:])
    return ["fit", "".join(sorted(a["pt"] + b["pt"])), cn]


def _corners(v):
    """The figure's corners: the leading points of v, at least three, in order
    round it (a convex figure: each turns the same way)."""
    ps = []
    for x in v:
        if not is_point(x):
            break
        ps.append(x)
    assert len(ps) >= 3, "not a figure"
    P_ = [xy(p) for p in ps]
    n = len(P_)
    sgn = {side(P_[(i + 2) % n], P_[i], P_[(i + 1) % n]) for i in range(n)}
    assert sgn in ({1}, {-1}), "not the corners of a figure in order"
    return ps


def _in_circle(kind):
    """IV Def. 3 (kind "in_circle"): a rectilineal figure is said to be
    inscribed in a circle when each angle of the inscribed figure lies on the
    circumference of the circle. IV Def. 6 (kind "circle_about"): a circle is
    said to be described about a figure when the circumference of the circle
    passes through each angle of the figure. Inputs the circle, the corners in
    order, and the facts that put them on it, if any; or the statement and a
    corner: that corner is on the circle."""
    def run(v):
        f = one_fact(v[0])
        if f is not None and len(v) == 2:
            assert f[0] == kind, f"not a {kind} statement"
            fig, cn = (f[1], f[2]) if kind == "in_circle" else (f[2], f[1])
            assert v[1]["pt"] in fig, "not a corner of the figure"
            return ["on", v[1]["pt"], cn]
        o = v[0]
        cn = circ(o)
        # the facts follow the corners: read them first (a menu's fact* port
        # fills them whole), then each corner on the circle and turning one
        # way, checked as it is read
        k = len(v)
        while k > 1 and isinstance(v[k - 1], list):     # a fact, told apart without reading a point
            k -= 1
        facts = v[k:]
        seen, turn = [], None
        for p in v[1:k]:
            assert on_circle(p, cn, facts), f"{p['pt']} is not on the circle {cn} by any step or datum"
            seen.append(xy(p))
            if len(seen) >= 3:
                sd = side(seen[-1], seen[-3], seen[-2])
                assert sd != 0 and sd == (turn or sd), "not the corners of a figure in order"
                turn = sd
        ps = _corners(v[1:k])
        _on_all(ps, cn, facts)
        nm = fig_name("q", "".join(p["pt"] for p in ps))
        assert len(set(nm)) == len(nm), "one point given twice"
        return [kind, nm, cn] if kind == "in_circle" else [kind, cn, nm]
    return run


def _about_circle(kind):
    """IV Def. 4 (kind "about_circle"): a rectilineal figure is said to be
    described about a circle when each side of the circumscribed figure
    touches the circumference of the circle. IV Def. 5 (kind "circle_in"): a
    circle is said to be inscribed in a figure when the circumference of the
    circle touches each side of the figure. Inputs the corners in order, then
    for each side (from the k-th corner to the next) the point where it
    touches, then the touching of each side (its line named by that point and
    a corner at an end of the side), all of one circle."""
    def run(v):
        pts = [x for x in v if is_point(x)]
        fs = [one_fact(x) for x in v[len(pts):]]
        n = len(pts) // 2
        assert len(pts) == 2 * n and len(fs) == n and all(is_point(x) for x in v[:2 * n]), "not the corners, the contacts and the touchings"
        ps, ts = _corners(pts[:n]), pts[n:]
        assert len(ps) == n
        cns = set()
        for i in range(n):
            a, b, t_, f = ps[i], ps[(i + 1) % n], ts[i], fs[i]
            assert f is not None and f[0] == "touch", "not a touching"
            assert between(xy(a), xy(t_), xy(b)), f"{t_['pt']} is not on the side {a['pt']}{b['pt']}"
            assert f[2] in (t_["pt"] + a["pt"], t_["pt"] + b["pt"]), "not the touching of this side at this point"
            cns.add(f[1])
        assert len(cns) == 1, "not one circle"
        cn = cns.pop()
        nm = fig_name("q", "".join(p["pt"] for p in ps))
        assert len(set(nm + "".join(t["pt"] for t in ts))) == 2 * n, "one point given twice"
        return [kind, nm, cn] if kind == "about_circle" else [kind, cn, nm]
    return run


def _in_fig(v):
    """IV Def. 1: a rectilineal figure is said to be inscribed in a
    rectilineal figure when the respective angles of the inscribed figure lie
    on the respective sides of that in which it is inscribed. Inputs the
    corners of the outer figure in order, then those of the inner, its k-th on
    the side from the outer's k-th corner to the next."""
    n = len(v) // 2
    assert len(v) == 2 * n and n >= 3 and all(is_point(x) for x in v), "not two figures' corners"
    outer, inner = _corners(v[:n]), v[n:]
    assert len(outer) == n
    for i in range(n):
        a, b, x = outer[i], outer[(i + 1) % n], inner[i]
        assert between(xy(a), xy(x), xy(b)), f"{x['pt']} is not on the side {a['pt']}{b['pt']}"
    _corners(inner)
    ns = [p["pt"] for p in v]
    assert len(set(ns)) == len(ns), "one point given twice"
    return ["in_fig", "".join(p["pt"] for p in inner), "".join(p["pt"] for p in outer)]


reg("def.III.1", "infer", arity=None, run=_equal_circles)
reg("def.III.2", "infer", arity=None, run=_touch_line)
reg("def.III.3", "infer", arity=None, run=_touch_circles)
reg("def.III.4", "infer", arity=11, run=lambda v: _distance(v, "="))
reg("def.III.5", "infer", arity=11, run=lambda v: _distance(v, ">"))
reg("def.III.6", "infer", arity=None, run=_segment)
reg("def.III.8", "infer", arity=None, run=_angle_in)
reg("def.III.11", "infer", arity=3, run=_similar)


def arc_term(cn, b, x, c):
    """The arc of the circle cn from b to c through x, as a magnitude term."""
    return "u:" + cn + seg_name(b, x, c)


def _arcs(v):
    """Common Notions 4 and 5 applied to arcs by superposition, as I.4's proof
    applies them to triangles: equal circles are those whose radii are equal
    (III Def. 1, the definition of the notion), so when applied centre to
    centre they coincide. Apply them so that the angle at the
    one centre falls on the angle at the other: if the angles are equal, their
    arms coincide (Common Notion 4), the ends of the arcs fall on one another
    (the radii are equal) and so do the arcs, the circumferences coinciding;
    if one angle is greater, the less falls within it and its arc is a part
    of the greater's (Common Notion 5). So an arc is compared with an arc by
    the angles at the centres standing on them, in one circle or in equal
    circles. Inputs: the two circles (one circle given twice for one circle),
    the circles equal (only for two circles), the angles at the centres equal
    or one greater, then B, X, C on the first circle and E, Y, F on the
    second, X within the angle BOC and Y within EPF: the arc BXC equals (is
    greater than) the arc EYF. Inputs in order: the first circle and its
    centre O, the second circle and its centre P (the same circle and centre
    again for one circle), the circles equal if two, the angles' relation,
    then B, X, C, E, Y, F."""
    o1, O, o2, Pc = v[:4]
    c1, c2 = circ(o1), circ(o2)
    assert o1["circle"][0] == O["pt"] and o2["circle"][0] == Pc["pt"], "not the circles' centres"
    k = 4
    if c1 != c2:
        e = one_fact(v[4])
        assert e is not None and e == eq(["c:" + c1], ["c:" + c2]), "not the circles equal"
        k = 5
    f = one_fact(v[k])
    assert f is not None and f[0] in ("=", ">") and len(f[1]) == 1 and len(f[2]) == 1, "not the angles at the centres equal or unequal"
    assert len(v) == k + 7, "not three points on each circle"
    b, x, c, e_, y, ff = v[k + 1:k + 7]
    for p in (b, x, c):
        assert on_circle(p, c1), f"{p['pt']} is not on the circle {c1}"
    for p in (e_, y, ff):
        assert on_circle(p, c2), f"{p['pt']} is not on the circle {c2}"
    g1, g2 = ang(b["pt"], O["pt"], c["pt"]), ang(e_["pt"], Pc["pt"], ff["pt"])
    assert g1 != g2, "one arc given twice"
    assert f in (eq([g1], [g2]), gt([g1], [g2])), "not the angles at the centres on these arcs"
    assert inside_angle(xy(x), xy(b), xy(O), xy(c)) and inside_angle(xy(y), xy(e_), xy(Pc), xy(ff)), \
        "a point of the arc is not within the angle at the centre"
    return (eq if f[0] == "=" else gt)([arc_term(c1, b["pt"], x["pt"], c["pt"])], [arc_term(c2, e_["pt"], y["pt"], ff["pt"])])


reg("ax.coincide.arc", "infer", arity=None, run=_arcs)


def _sector(v):
    """III Def. 10: a sector of a circle is the figure which, when an angle is
    constructed at the centre of the circle, is contained by the straight
    lines containing the angle and the circumference cut off by them. Inputs
    the circle, its centre O, then B, X, C on it (and the facts that put them
    there, if any), X within the angle BOC: the radii OB, OC and the arc BXC
    contain a sector."""
    o, c = v[0], v[1]
    cn = circ(o)
    assert o["circle"][0] == c["pt"], "not the circle's centre"
    b, x, cc = v[2:5]
    _on_all([b, x, cc], cn, v[5:])
    assert len({b["pt"], x["pt"], cc["pt"]}) == 3, "one point given twice"
    assert inside_angle(xy(x), xy(b), xy(c), xy(cc)), "the arc's point is not within the angle at the centre"
    return ["sector", cn, seg_name(b["pt"], x["pt"], cc["pt"])]


reg("def.III.10", "infer", arity=None, run=_sector)
reg("def.IV.1", "infer", arity=None, run=_in_fig)
reg("def.IV.3", "infer", arity=None, run=_in_circle("in_circle"))
reg("def.IV.4", "infer", arity=None, run=_about_circle("about_circle"))
reg("def.IV.5", "infer", arity=None, run=_about_circle("circle_in"))
reg("def.IV.6", "infer", arity=None, run=_in_circle("circle_about"))
reg("def.IV.7", "infer", arity=None, run=_fit)


def _lines_of_circle_fact(f):
    """The straight lines a circle statement speaks of (`_lines_named`): a
    touching line, a segment's base, the arms of an angle in a segment, the
    perpendiculars' straight lines, a fitted line, a figure's sides."""
    k = f[0]
    if k == "touch":
        return [tuple(f[2])]
    if k == "segment":
        return [(f[2][0], f[2][2])]
    if k == "sector":
        return [(f[1][0], f[2][0]), (f[1][0], f[2][2])]
    if k == "angle_in":
        a, e, b = letters(f[1])
        return [(e, a), (e, b), (f[3][0], f[3][2])]
    if k in ("eqdist", "farther"):
        return [(x[1], x[2]) for x in f[1:]]
    if k == "fit":
        return [tuple(f[1])]
    if k in ("in_circle", "about_circle", "circle_in", "circle_about", "in_fig"):
        out = []
        for n in ([f[1]] if k in ("in_circle", "about_circle") else [f[2]] if k != "in_fig" else [f[1], f[2]]):
            out += [(n[i], n[(i + 1) % len(n)]) for i in range(len(n))]
        return out
    return []


CIRCLE_LINES = {k: _lines_of_circle_fact for k in
                ("touch", "segment", "sector", "angle_in", "eqdist", "farther", "fit",
                 "in_circle", "about_circle", "circle_in", "circle_about", "in_fig")}


def _num_on(m, x, cn, tol=1e-6):
    return abs(dist(m[cn[0]], m[x]) - dist(m[cn[0]], m[cn[1]])) < tol * max(1.0, dist(m[cn[0]], m[cn[1]]))


def _line_gap(m, o, a, b):
    """The distance of the point o from the straight line ab."""
    u = sub(m[b], m[a])
    return abs(cross(u, sub(m[o], m[a]))) / math.hypot(*u)


def _num_inscribed_angle(m, cn, nm):
    a, d, b = nm
    u, w = sub(m[a], m[d]), sub(m[b], m[d])
    return math.atan2(abs(cross(u, w)), dot(u, w))


def circle_numeric(f, m):
    """Whether the circle statement f holds on the coordinates m (the step
    builder's independent guard, trace.numeric)."""
    k = f[0]
    if k == "on":
        return _num_on(m, f[1], f[2])
    if k in ("in", "out"):
        d, r = dist(m[f[2][0]], m[f[1]]), dist(m[f[2][0]], m[f[2][1]])
        return d < r - 1e-9 if k == "in" else d > r + 1e-9
    if k == "touch":
        cn, (T, U) = f[1], f[2]
        u, w = sub(m[U], m[T]), sub(m[T], m[cn[0]])
        return _num_on(m, T, cn) and abs(dot(u, w)) < 1e-6 * math.hypot(*u) * math.hypot(*w)
    if k in ("touch_out", "touch_in"):
        c1, c2, T = f[1], f[2], f[3]
        r1, r2 = dist(m[c1[0]], m[c1[1]]), dist(m[c2[0]], m[c2[1]])
        d = dist(m[c1[0]], m[c2[0]])
        want = r1 + r2 if k == "touch_out" else r1 - r2
        return _num_on(m, T, c1) and _num_on(m, T, c2) and abs(d - want) < 1e-6 * max(1.0, r1 + r2)
    if k == "segment":
        return all(_num_on(m, x, f[1]) for x in f[2])
    if k == "sector":
        b, x, c = f[2]
        return all(_num_on(m, y, f[1]) for y in f[2]) and \
            same_side(m[x], m[c], m[f[1][0]], m[b]) and same_side(m[x], m[b], m[f[1][0]], m[c])
    if k == "angle_in":
        a, e, b = letters(f[1])
        nm = f[3]
        return _num_on(m, e, f[2]) and (e == nm[1] or side(m[e], m[nm[0]], m[nm[2]]) == side(m[nm[1]], m[nm[0]], m[nm[2]]))
    if k == "similar":
        (c1, s1), (c2, s2) = f[1], f[2]
        return abs(_num_inscribed_angle(m, c1, s1) - _num_inscribed_angle(m, c2, s2)) < 1e-6
    if k in ("eqdist", "farther"):
        g1, g2 = (_line_gap(m, x[0], x[1], x[2]) for x in f[1:])
        return abs(g1 - g2) < 1e-6 if k == "eqdist" else g1 > g2 + 1e-9
    if k == "fit":
        return all(_num_on(m, x, f[2]) for x in f[1])
    if k in ("in_circle", "circle_about"):
        fig, cn = (f[1], f[2]) if k == "in_circle" else (f[2], f[1])
        return all(_num_on(m, x, cn) for x in fig)
    if k in ("about_circle", "circle_in"):
        fig, cn = (f[1], f[2]) if k == "about_circle" else (f[2], f[1])
        r = dist(m[cn[0]], m[cn[1]])
        return all(abs(_line_gap(m, cn[0], fig[i], fig[(i + 1) % len(fig)]) - r) < 1e-6 * max(1.0, r)
                   for i in range(len(fig)))
    if k == "in_fig":
        inner, outer = f[1], f[2]
        n = len(outer)
        return all(abs(cross(sub(m[outer[(i + 1) % n]], m[outer[i]]), sub(m[inner[i]], m[outer[i]]))) < 1e-6
                   for i in range(n))
    raise ValueError(f)


CIRCLE_KINDS = ("on", "in", "out", "touch", "touch_out", "touch_in", "segment", "sector", "angle_in", "similar",
                "eqdist", "farther", "fit", "in_circle", "about_circle", "circle_in", "circle_about", "in_fig")


# --- segs: the last step of Euclid's indirect proofs of a greater (I.19, I.25):
#     of two magnitudes, the one neither equal to nor less than the other is
#     greater (note 134 §3 step 0: Π holds the principle Book I uses)

def _trichotomy(v):
    """Of two magnitudes, either they are equal or one is the greater: two of
    the three denied, the third holds. This case: the denial that X equals Y
    and the denial that Y is greater than X, in either order; concludes X
    greater than Y."""
    f, g = v[0], v[1]
    for d, u in ((f, g), (g, f)):
        if d[0] == "not" and u[0] == "not" and d[1][0] == "=" and u[1][0] == ">":
            e, r = d[1], u[1]
            assert sorted([e[1], e[2]]) == sorted([r[1], r[2]]), "the denials are not of the same two magnitudes"
            return gt(r[2], r[1])
    raise AssertionError("not a denied equality and a denied inequality")


def _trichotomy_eq(v):
    """The case of the same statement: the denials that X is greater than Y
    and that Y is greater than X; concludes X equal to Y."""
    d, u = v[0], v[1]
    assert d[0] == "not" and u[0] == "not" and d[1][0] == ">" and u[1][0] == ">", "not two denied inequalities"
    assert [d[1][1], d[1][2]] == [u[1][2], u[1][1]], "the denials are not of the same two magnitudes either way"
    return eq(d[1][1], d[1][2])


reg("ax.trichotomy.gt", "infer", arity=2, run=_trichotomy)
reg("ax.trichotomy.eq", "infer", arity=2, run=_trichotomy_eq)


# --- quad: the common figure and the denial of a denial (Euclid uses both:
#     "let the common figure be added", and the conclusion of an indirect
#     proof stated positively; note 134 §3 step 0, note 51 N3)

def _common_figure(v):
    """A thing is equal to itself (Common notion 4 read on a figure): the
    rectilineal figure common to two wholes, a triangle or a four-sided figure
    named by its vertices in order, equals itself. Kept apart from ax.common,
    whose three points name an angle."""
    assert len(v) in (3, 4), "a triangle or a four-sided figure"
    P_ = [xy(x) for x in v]
    if len(v) == 3:
        assert triangle(*P_), "the three points are on one straight line"
        x = tri(*names(v))
    else:
        sgn = {side(P_[(i + 2) % 4], P_[i], P_[(i + 1) % 4]) for i in range(4)}
        assert sgn in ({1}, {-1}), "not a four-sided figure with its vertices in order"
        x = quad(*names(v))
    return ["=", [x], [x]]


def _not_not(v):
    """The denial of a denial: from "not (not X)" conclude X. An indirect proof
    supposes the contrary of X, reaches the impossible, and so denies the
    supposition (note 51 N3); this states the result positively."""
    f = v[0]
    assert is_fact(f) and f[0] == "not" and is_fact(f[1]) and f[1][0] == "not", "not the denial of a denial"
    return f[1][1]


reg("ax.common_figure", "infer", arity=None, run=_common_figure)
reg("ax.not_not", "infer", arity=1, run=_not_not)


# ---------------------------------------------------------------- base, readers, checkers

# ---- ports and conclusions (note 57 R3)
#
# Each taught production declares the input signatures a learner can bind
# (the step builder adds a triangle's vertices and a parallel's extra points
# itself) and the kinds of statement it can conclude. Tokens: "pt", "obj",
# "fact", "fact:<kinds>" (a fact of one of the kinds, "|"-separated: the
# production refuses any other); "pt{a,b}" is a to b points (b None: as many as there are), and
# "fact*" one or more facts where the production is monotone in them (a
# fact more never undoes a binding). A kind is the relation with the types
# of its terms (`=:a` an equality of angles, `>:s` of straight lines, `par`,
# `sq` ...); None means whatever kinds the premises have (the axioms). Every
# run is held to its declaration (ContractError, which no search catches).

def term_type(t):
    return "a" if t == "R" else t.split(":")[0]


def fact_kind(f):
    if not is_fact(f):
        return None
    k = f[0]
    if k in ("=", ">"):
        return k + ":" + "".join(sorted({term_type(t) for side in f[1:] for t in side}))
    if k == "not":
        return "not:" + str(fact_kind(f[1]))
    return k


def kinds_of(v):
    return frozenset({fact_kind(f) for f in facts_of(v)} - {None})


F, PT, OB = "fact", "pt", "obj"
PAR, PG = "fact:par", "fact:pg"
_P3, _P4, _P5, _P6, _P7 = [PT] * 3, [PT] * 4, [PT] * 5, [PT] * 6, [PT] * 7
DECL = {
    "fig.par_on_line": ([[PAR] + _P3, [PAR] + _P3 + ["fact:line"]], {"par"}),
    "fig.seg_sum": ([_P3, _P3 + ["fact:line"]], {"=:s"}),
    "fig.ang_sum": ([_P4], {"=:a"}),
    "fig.same_angle": ([_P4, _P4 + ["fact:line"]], {"=:a"}),
    "fig.area_split_tri": ([_P4, _P4 + ["fact:line"]], {"=:t"}),
    "fig.area_split": ([["pt{3,4}", PT, PT]], {"=:t", "=:q", "=:qt"}),
    "ax.whole_part_seg": ([_P3], {">:s"}),
    "ax.whole_part_ang": ([_P4], {">:a"}),
    "ax.trans": ([[F, F]], None),
    "ax.add": ([[F, F]], None),
    "ax.subtract": ([[F, F]], None),
    "ax.halves": ([[F]], None),
    "ax.halves_unequal": ([[F]], None),
    "ax.doubles": ([[F]], None),
    "ax.subst": ([[F, F]], None),
    "ax.add_unequal": ([[F, F]], None),
    "ax.trans_unequal": ([[F, F]], None),
    "ax.subtract_unequal": ([[F, F]], None),
    "ax.common": ([[PT, PT], _P3], {"=:s", "=:a"}),
    "ax.cancel": ([[F]], None),
    "ax.whole_part_sum": ([[F]], None),
    "ax.absurd": ([[F, F]], {"absurd"}),
    "def.circle": ([[OB + ":circle", PT, PT, PT], [OB + ":circle", PT, PT, PT, "fact:on|in|out|not:in|not:out|=:s|>:s"]],
                   {"=:s", ">:s", "on", "in", "out", "not:>:s"}),
    "def.square": ([["fact:sq"]], {"=:s", "=:a"}),
    "def.square_from": ([_P4 + ["fact*"]], {"sq"}),
    "def.parallelogram": ([[PG]], {"par"}),
    "def.parallelogram_from": ([_P4 + [PAR, PAR]], {"pg"}),
    "def.rhombus": ([["fact:rh|sq"]], {"=:s"}),
    "def.right": ([["fact:=:a"] + _P4], {"=:a"}),
    "I.4": ([["fact:=:s", "fact:=:s", "fact:=:a"]], {"=:s", "=:a", "=:t"}),
    "I.5": ([["fact:=:s"]], {"=:a"}),
    "I.5.under": ([["fact:=:s", PT, PT]], {"=:a"}),
    "I.6": ([["fact:=:a"]], {"=:s"}),
    "I.8": ([["fact:=:s", "fact:=:s", "fact:=:s"]], {"=:a"}),
    "I.13": ([_P4, _P4 + ["fact:line"]], {"=:a"}),
    "I.15": ([_P5, _P5 + ["fact:line"], _P5 + ["fact:line", "fact:line"]], {"=:a"}),
    "I.16": ([_P4], {">:a"}),
    "I.17": ([_P3], {">:a"}),
    "I.18": ([["fact:>:s"]], {">:a"}),
    "I.19": ([["fact:>:a"]], {">:s"}),
    "I.20": ([_P3], {">:s"}),
    **{r: ([["fact:=:a", "fact:=:a", "fact:=:s"] + _P6], {"=:s", "=:a"}) for r in ("I.26.asa", "I.26.aas")},
    "I.27": ([["fact:=:a"] + _P6], {"par"}),
    "I.28.int": ([["fact:=:a"] + _P6], {"par"}),
    "I.28.ext": ([["fact:=:a"] + _P7], {"par"}),
    "I.29.alt": ([[PAR] + _P6], {"=:a"}),
    "I.29.int": ([[PAR] + _P6], {"=:a"}),
    "I.29.ext": ([[PAR] + _P7], {"=:a"}),
    "I.30": ([[PAR, PAR]], {"par"}),
    "I.32.ext": ([_P4], {"=:a"}),
    "I.32.sum": ([_P3], {"=:a"}),
    "I.33": ([["fact:=:s", PAR] + _P4], {"=:s", "par"}),
    "I.34": ([[PG]], {"=:s", "=:a", "=:t"}),
    "I.35": ([["fact:=:s", PAR, PG, PG] + _P4 * 2], {"=:q"}),
    "I.36": ([["fact:=:s", PAR, PG, PG] + _P4 * 2], {"=:q"}),
    "I.37": ([[PAR] + _P4], {"=:t"}),
    "I.38": ([["fact:=:s", PAR] + _P6], {"=:t"}),
    "I.39": ([["fact:=:t", "fact:=:t"] + _P6], {"par"}),
    "I.40": ([["fact:=:t", "fact:=:t|=:s"] + _P6], {"par"}),
    "I.47": ([["fact:=:a"]], {"=:S"}),
    "I.48": ([["fact:=:S"]], {"=:a"}),
    "lem.equal_squares": ([["fact:=:S"]], {"=:s"}),
    "lem.sq_of_equal": ([["fact:=:s"]], {"=:S"}),
    "lem.square_figure": ([["fact:sq", PT, PT]], {"=:Sq"}),
    "g.state": ([["fact*"]], None),
    "c.I1": ([[PT, PT]], {"=:s"}),
    "c.I3": ([[OB + ":ray"] + _P4], {"=:s"}),
    "c.I3.on": ([_P4 + ["fact:>:s"]], {"=:s"}),
    "c.I9": ([_P3], {"=:a"}),
    "c.I10": ([[PT, PT]], {"=:s"}),
    "c.I11": ([_P3], {"=:a"}),
    "c.I12": ([_P3], {"=:a"}),
    "c.I31.line": ([_P3], {"par"}),
    "I.7": ([["fact:=:s", "fact:=:s"] + _P4], {"absurd"}),
    "post.5": ([["fact:>:a"] + _P4], set()),
    "def.I.23": ([[PAR, PT, PT, PT], [PAR, PT, PT, PT, PT, PT]], {"absurd"}),
    "I.14": ([["fact:=:a"] + _P4], {"line"}),
    "I.21": ([_P4], {">:s", ">:a"}),
    "I.24": ([["fact:=:s", "fact:=:s", "fact:>:a"]], {">:s"}),
    "I.25": ([["fact:=:s", "fact:=:s", "fact:>:s"]], {">:a"}),
    "I.41": ([[PAR, PG] + _P5], {"=:qt"}),
    "I.43": ([[PG, PG, PG] + [PT] * 9], {"=:q"}),
    "c.I2": ([_P3], {"=:s"}),
    "c.I22": ([_P6 + ["fact:>:s"] * 3], {"=:s"}),
    "c.I23": ([_P5], {"=:a"}),
    "c.I42": ([_P6], {"pg", "=:qt", "=:a"}),
    "c.I44": ([[PT] * 8], {"pg", "=:qt", "=:a"}),
    "c.I45": ([_P5 + ["pt{4,None}"]], {"pg", "=:q", "=:a"}),
    "c.I46": ([[PT, PT]], {"sq"}),
    # --- circle: the definitions of Books III and IV (the circle block above)
    "def.III.1": ([["fact:=:c"], [OB + ":circle", OB + ":circle", "fact:=:s"]], {"=:s", "=:c"}),
    "def.III.2": ([["fact:touch", PT, PT, PT]] + [[OB + ":circle"] + _P5 + ["fact:out"] + ["fact:on"] * k for k in range(2)],
                  {"not:in", "touch"}),
    "def.III.3": ([["fact:touch_out|touch_in", PT]]
                  + [[OB + ":circle", PT, PT, OB + ":circle", PT, PT, PT, PT, "fact:out|in"] + ["fact:on"] * k for k in range(3)],
                  {"not:in", "not:out", "touch_out", "touch_in"}),
    "def.III.4": ([["fact:=:s", "fact:=:a", "fact:=:a"] + [PT] * 8, ["fact:eqdist", "fact:=:a", "fact:=:a"] + [PT] * 8],
                  {"eqdist", "=:s"}),
    "def.III.5": ([["fact:>:s", "fact:=:a", "fact:=:a"] + [PT] * 8, ["fact:farther", "fact:=:a", "fact:=:a"] + [PT] * 8],
                  {"farther", ">:s"}),
    "def.III.6": ([[OB + ":circle"] + _P3 + ["fact:on"] * k for k in range(4)], {"segment"}),
    "def.III.8": ([["fact:segment"] + _P4 + ["fact:on"] * k for k in range(2)], {"angle_in"}),
    "def.III.10": ([[OB + ":circle", PT] + _P3 + ["fact:on"] * k for k in range(4)], {"sector"}),
    "ax.coincide.arc": ([[OB + ":circle", PT, OB + ":circle", PT, "fact:=:a|>:a"] + _P6,
                       [OB + ":circle", PT, OB + ":circle", PT, "fact:=:c", "fact:=:a|>:a"] + _P6], {"=:u", ">:u"}),
    "def.III.11": ([["fact:similar", "fact:angle_in", "fact:angle_in"], ["fact:angle_in", "fact:angle_in", "fact:=:a"]],
                   {"=:a", "similar"}),
    "def.IV.1": ([["pt{6,None}"]], {"in_fig"}),
    "def.IV.3": ([["fact:in_circle", PT], [OB + ":circle", "pt{3,None}", "fact*"], [OB + ":circle", "pt{3,None}"]], {"in_circle", "on"}),
    "def.IV.4": ([["pt{6,None}", "fact*"]], {"about_circle"}),
    "def.IV.5": ([["pt{6,None}", "fact*"]], {"circle_in"}),
    "def.IV.6": ([["fact:circle_about", PT], [OB + ":circle", "pt{3,None}", "fact*"], [OB + ":circle", "pt{3,None}"]], {"circle_about", "on"}),
    "def.IV.7": ([["fact:fit", PT]] + [[OB + ":circle", PT, PT] + ["fact:on"] * k for k in range(3)], {"fit", "on"}),
    # --- area: Book II Defs. 1, 2
    "def.II.1": ([[PG, "fact:=:a"], [PG, "fact:=:a", "fact:=:s"], [PG, "fact:=:a", "fact:=:s", "fact:=:s"]], {"=:qr"}),
    "def.II.2": ([[PG, PG, PG] + [PT] * 9], {"=:nq"}),
    # --- quad: the common figure, the denial of a denial
    "ax.common_figure": ([_P3, _P4], {"=:t", "=:q"}),
    "ax.not_not": ([[F]], None),
    # --- segs: neither equal nor less, therefore greater
    "ax.trichotomy.gt": ([[F, F]], None),
    "ax.trichotomy.eq": ([[F, F]], None),
}


class ContractError(BaseException):
    """A production concluded a kind it does not declare."""


def expand(sig, v, extras=None):
    """The signature sig written out for the inputs v: `pt{lo,hi}` as that many
    points and `fact*` as every remaining input (each a fact), and after the
    first `extras` inputs only points (the parallels' points). None when the
    count of v does not fit sig (note 57 R3: the ports are held, counts too)."""
    def go(i, toks):
        if not toks:
            if i == len(v) or (extras is not None and i == extras
                               and all(is_point(x) for x in v[i:])):
                return []
            return None
        tok, rest = toks[0], toks[1:]
        if tok.startswith("pt{"):
            lo, hi = tok[3:-1].split(",")
            hi = len(v) - i if hi == "None" else int(hi)
            for n in range(int(lo), hi + 1):
                if i + n <= len(v):
                    tail = go(i + n, rest)
                    if tail is not None:
                        return ["pt"] * n + tail
            return None
        if tok == "fact*":
            return ["fact"] * (len(v) - i) if not rest else None
        if i >= len(v):
            return None
        tail = go(i + 1, rest)
        return None if tail is None else [tok] + tail
    return go(0, list(sig))


def port_ok(tok, x):
    """Does the input x fit the port token tok (a typed fact port)? Point ports
    are held after the run (`distinct`), so that a point is read only when the
    production reads it."""
    tok = tok.split("{")[0].rstrip("*")       # a count is the signature's, not the carrier's
    if not tok.startswith("fact:"):
        return True
    # a point a construction made carries the construction's fact, and stands
    # for it where a production takes that fact (I.5 on the point cut off)
    f = one_fact(x)
    return f is not None and fact_kind(f) in tok[5:].split("|")


# Point inputs that may be one point (one name, one place: the module
# docstring). By default every two point inputs of a production are
# different points, because its enunciation names them with different
# letters. A production lists here the input positions (counted in its
# inputs, facts included) whose letters its enunciation lets fall together.
def _cross(xs, ys):
    return [{x, y} for x in xs for y in ys]


SHARE = {
    # two triangles may have vertices in common
    **{r: _cross((3, 4, 5), (6, 7, 8)) for r in ("I.4", "I.8", "I.26.asa", "I.26.aas")},
    # the straight line AB is named by any two of its points, and E is on it
    # (so with CD and F)
    **{r: _cross((1, 2), (5,)) + _cross((3, 4), (6,))
       for r in ("I.27", "I.28.int", "I.28.ext", "I.29.alt", "I.29.int", "I.29.ext")},
    # bases in one straight line may have an end in common, and the triangles
    # a vertex
    "I.38": _cross((2, 3), (4, 5)) + [{6, 7}],
    # one base, or equal bases in one straight line with an end in common
    "I.39": _cross((2, 3), (4, 5)),
    "I.40": _cross((2, 3), (4, 5)),
    # two parallelograms between the same parallels may have vertices in common
    "I.35": _cross(range(4, 8), range(8, 12)),
    "I.36": _cross(range(4, 8), range(8, 12)),
    # I.3: the line cut off may be measured on the line it is cut from
    "c.I3": _cross((1, 2), (3, 4)),
    "c.I3.on": _cross((0, 1), (2, 3)),
    # I.11 at a point of AB, which may be an end of it (Euclid in I.46)
    "c.I11": [{0, 1}, {0, 2}],
    # a cut's ends may be vertices of the figure
    "fig.area_split": lambda n: _cross(range(n - 2), (n - 2, n - 1)),
    # two triangles may have vertices in common (as I.4, I.8)
    **{r: _cross((3, 4, 5), (6, 7, 8)) for r in ("I.24", "I.25")},
    # the triangle's vertex may be a corner of the parallelogram opposite its base
    "I.41": _cross((4, 5), (6,)),
    # the three straight lines may have ends in common
    "c.I22": _cross((0, 1), (2, 3)) + _cross((0, 1), (4, 5)) + _cross((2, 3), (4, 5)),
    # the given angle may share points with the straight line, and with the
    # triangle or figure
    "c.I23": _cross((0, 1), (2, 3, 4)),
    "c.I42": _cross((0, 1, 2), (3, 4, 5)),
    "c.I44": _cross((0, 1), (2, 3, 4)) + _cross((0, 1), (5, 6, 7)) + _cross((2, 3, 4), (5, 6, 7)),
    "c.I45": lambda n: _cross((0, 1), (2, 3, 4)) + _cross((0, 1), range(5, n)) + _cross((2, 3, 4), range(5, n)),
    # --- circle: the contact may be the point a circle was drawn through; one
    # centre for two straight lines in one circle, which may have an end in
    # common; the angle in a segment may be at the point that names it
    "def.III.2": [{2, 3}],
    "def.III.3": [{2, 6}, {5, 6}, {2, 5}],
    "def.III.4": [{3, 7}] + _cross((5, 6), (9, 10)),
    "def.III.5": [{3, 7}] + _cross((5, 6), (9, 10)),
    "def.III.8": [{2, 4}],
    # one circle given twice has one centre; two arcs may share an end or a point
    "ax.coincide.arc": lambda n: [{1, 3}] + _cross(range(n - 6, n - 3), range(n - 3, n)),
}


def distinct(rule, v, toks):
    """Different point inputs are different points, by name and by place,
    except the positions SHARE[rule] lets coincide. The points are the inputs
    at point ports (toks) and the parallels' points after them."""
    share = SHARE.get(rule, ())
    if callable(share):
        share = share(len(v))
    pts = [(i, x) for i, x in enumerate(v) if (toks[i] == "pt" if i < len(toks) else is_point(x))]
    assert all(is_point(x) for _, x in pts), f"{rule}: a point port given something else"
    for j, (i, x) in enumerate(pts):
        for k, y in pts[:j]:
            if any(i in g and k in g for g in share):
                continue
            assert x["pt"] != y["pt"] and not same_place(xy(x), xy(y)), \
                f"{rule}: one point given twice ({y['pt']}, {x['pt']})"


class _Ported(list):
    """A production's inputs whose typed fact ports are checked as the run
    reads them: an input is refused before the run sees it, as the eager check
    did, but only when the run reaches it, so that the production's own
    fail-first order decides what a search binds first (an eager check of
    every port read all of a production's facts before any of its checks,
    and I.26's menus in a figure with many facts ran out of budget)."""
    def __init__(self, v, rule, ports):
        super().__init__(v)
        self.rule, self.ports, self.seen = rule, ports, set()

    def _check(self, i):
        if i not in self.seen:
            x = list.__getitem__(self, i)
            assert any(port_ok(sig[i], x) for sig in self.ports if i < len(sig)) \
                or all(i >= len(sig) for sig in self.ports), \
                f"{self.rule}: an input is not of the kind its port takes"
            self.seen.add(i)

    def __getitem__(self, i):
        n = list.__len__(self)
        for k in (range(*i.indices(n)) if isinstance(i, slice) else [i % n if -n <= i < n else i]):
            if 0 <= k < n:
                self._check(k)
        return list.__getitem__(self, i)

    def __iter__(self):
        for k in range(list.__len__(self)):
            yield self[k]


def _held(rule, fn, many=False):
    def run(v):
        prod = PRODUCTIONS[rule]
        # a typed fact port refuses another kind before the run reads it
        if type(v) is list:
            v = _Ported(v, rule, prod["ports"])
        else:
            assert any(all(port_ok(t, x) for t, x in zip(sig, v)) for sig in prod["ports"]), \
                f"{rule}: an input is not of the kind its port takes"
        # the counts and the points are held after the run, so that the run
        # reads its inputs in its own order (fail-first) and the search binds
        # only what it reads
        r = fn(v)
        fits = [t for t in (expand(sig, v, prod.get("extras")) for sig in prod["ports"]) if t is not None]
        assert fits, f"{rule}: {len(v)} inputs do not fit its ports"
        toks = next((t for t in fits if all(port_ok(k, x) for k, x in zip(t, v))), None)
        assert toks is not None, f"{rule}: an input is not of the kind its port takes"
        distinct(rule, v, toks)
        for x in (r if many else [r]):
            got = kinds_of(x)
            want = PRODUCTIONS[rule]["concludes"]
            if want is not None and not got <= want:
                raise ContractError(f"{rule} concluded {sorted(got)}, declares {sorted(want)}")
            rel = RELATION.get(rule)
            if rel is not None and not all(k.split(":", 1)[0] in rel for k in got):
                raise ContractError(f"{rule} concluded {sorted(got)}, declares the relation {rel}")
        return r
    return run


def _held_want(rule, fn):
    """A construction held to its ports. Where its point may stand is one
    rule, `new_place`, which the step builder, the tools' check, the replay
    and the search apply alike (trace review 6 M2; note 61 F3)."""
    def want(vals, name):
        out = {}

        def run(v):
            at, facts = out.setdefault("r", fn(v, name))
            return facts
        _held(rule, run)(vals)
        return out["r"]
    return want


# The relation every result of a production states, where its kinds are open (concludes None: the
# terms' sorts vary) but its relation is fixed. The menu search passes over such a production when the
# step's goal states another relation, which it could never give (tools/menus.py); _held holds every
# run to it (a ContractError otherwise).
RELATION = {"ax.trans": "=", "ax.add": "=", "ax.subtract": "=", "ax.halves": "=", "ax.doubles": "=",
            "ax.add_unequal": ">", "ax.trans_unequal": ">", "ax.subtract_unequal": ">",
            "ax.halves_unequal": ">", "ax.whole_part_sum": ">",
            # --- segs
            "ax.trichotomy.gt": ">", "ax.trichotomy.eq": "=",
            # a common notion that keeps the relation of the statement it is applied to: an equality gives an
            # equality and an inequality an inequality
            "ax.subst": ("=", ">"), "ax.cancel": ("=", ">")}

for _r, (_ports, _kinds) in DECL.items():
    _p = PRODUCTIONS[_r]
    if "triangles" in _p:
        # a proposition about triangles takes their vertices after its facts
        _ports = [sig + [PT] * (_p["arity"] - _p["triangles"][0]) for sig in _ports]
    _p["ports"], _p["concludes"] = _ports, (None if _kinds is None else frozenset(_kinds))
    if "run" in _p:
        _p["run"] = _held(_r, _p["run"])
    if "options" in _p:
        _p["options"] = _held(_r, _p["options"], many=True)
    if _r in WANT:
        WANT[_r] = _held_want(_r, WANT[_r])

# The ports of the gestures, the recognitions and the plan (note 69 §4-§5:
# every step type is on a palette). They are data for the item compiler and
# the check's fit (procedure/construct.py, port_table, fits); the runs of
# these productions already refuse what they cannot take, so they are not
# wrapped by `_held`. A gesture's points after its objects, and a
# recognition's stated data after its points, are read for their places.
PORTS = {
    "g.join": [[PT, PT]],
    "g.circle": [[PT, PT]],
    "g.produce": [[OB + ":seg", PT, PT]],
    "g.mark": [[OB, OB, "pt{0,None}"]],
    "g.point": [[], [OB, "pt{0,None}"]],
    "plan": [[]],
    "rec.between": [_P4],
    "rec.side": [_P4],
    "rec.inside": [_P4],
    "rec.ray": [_P3],
    "rec.meets": [_P4 + ["fact:line{0,None}"]],
    "rec.foot": [_P3 + ["fact:=:a{0,None}"]],
    "rec.sector": [["pt{4,None}", "fact:line{0,None}"]],
    # a point, then the two ends of each line (as many lines as the letters allow)
    "rec.on_line": [[PT] + [PT, PT] * k + ["fact:line{0,None}"] for k in range(1, 13)],
}
for _r, _ports in PORTS.items():
    PRODUCTIONS[_r]["ports"] = _ports

# The sorts of carrier a port takes, and a fact's refinement (note 69 §5;
# procedure/construct.py): a point, a drawn object, a fact. A fact port
# takes whatever carries facts: a fact, a conjunction, or a construction's
# point with the facts it brings (as `port_ok` has always read "fact"); a
# refined port takes one fact of a listed kind.
SORTS = {
    PT: lambda x: is_point(x),
    OB: lambda x: isinstance(x, dict) and any(k in x for k in ("seg", "ray", "circle")),
    F: lambda x: bool(facts_of(x)),
}
# a port's sort is the set of carriers its run accepts (trace review 12 M4):
# a drawn object refined by its kind, a fact by its kind (a conjunction has
# none, so a refined fact port refuses it)
REFINE = {F: lambda x: fact_kind(one_fact(x)), OB: lambda x: next((k for k in ("seg", "ray", "circle") if k in x), None)}

BASE = {k for k, p in PRODUCTIONS.items() if p.get("base")}


def PURPOSEFUL(rule):
    """Whether a step can be what an auxiliary construction is made for (tools/purposes.py; note 147 §4):
    a proposition, a taught construction or a lemma. A definition, an axiom, a reading of the figure or a
    recognition restates what the figure or a fact already shows, so a construction is never made for it
    alone; the purpose is the first proposition-level step the restatement feeds."""
    return rule.startswith(("I.", "c.", "lem."))

# every taught production is declared (note 57 R2-R3)
_undeclared = {k for k, p in PRODUCTIONS.items()
               if k not in BASE and p["role"] in ("infer", "recognize", "execute") and not k.startswith("rec.") and k not in DECL
               and not p.get("gesture")}   # a gesture's ports are in PORTS
assert not _undeclared, f"productions without declared ports: {sorted(_undeclared)}"

READERS = set()


def norm(f):
    """A fact written by hand in families.json, put in the form the productions write."""
    k = f[0]
    if k == "=":
        return eq(f[1], f[2])
    if k == ">":
        return gt(f[1], f[2])
    if k == "par":
        return par(f[1], f[2])
    if k in ("sq", "pg", "rh"):
        return [k, fig_name(k, f[1])]
    if k == "line":
        c, b, d = f[1]
        c, d = sorted((c, d))
        return line_fact(c, b, d)
    return f


def _case(spec, params):
    """A hand-written list of facts, or {"by": param, "cases": {value: list}},
    or {"base": spec, "stated": param}: the base facts and, for each entry of
    the parameter, the straight line it names ("AEB": A, E, B in one straight
    line, E between them). The snap writes that parameter: it is the datum
    the problem states where the figure is on an exact relation (note 61 F2,
    F4)."""
    if isinstance(spec, dict) and ("stated" in spec or "lines" in spec):
        # "lines": the points the statement puts on one straight line (note 61
        # F2: a given point on a given line is a datum, trace review 9 S6)
        return (list(_case(spec.get("base", []), params)) + [["line", x] for x in params.get(spec.get("stated"), [])]
                + [["line", x] for x in _case(spec.get("lines", []), params)])
    if isinstance(spec, dict) and "by" in spec:
        v = params[spec["by"]]
        keys = [str(v).lower()] + ([str(int(v))] if isinstance(v, float) and v.is_integer() else [])
        return next((spec["cases"][k] for k in keys if k in spec["cases"]), spec.get("else"))
    return spec


def _area(ns, m):
    P_ = [m[n] for n in ns]
    return abs(sum(cross(P_[i], P_[(i + 1) % len(P_)]) for i in range(len(P_)))) / 2


def _divides_through(have, m, fig, through):
    """Some fact of the result says two figures are equal, and they are the two
    pieces of the figure `fig` cut by one straight line through the point
    `through` (read on the coordinates of the named points)."""
    whole = _area(fig, m)
    for f in have:
        e = eq_sides(f)
        if not e or len(e[0]) != 1 or len(e[1]) != 1:
            continue
        x, y = letters(e[0][0]), letters(e[1][0])
        if not all(k in m for k in x + y) or e[0][0][0] not in "tq" or e[1][0][0] not in "tq":
            continue
        cut = sorted(set(x) & set(y))
        if len(cut) != 2 or abs(_area(x, m) + _area(y, m) - whole) > 1e-6 or abs(_area(x, m) - _area(y, m)) > 1e-6:
            continue
        if not set(fig) <= set(x) | set(y):
            continue
        if collinear(m[cut[0]], m[cut[1]], m[through], ask=2):
            return True
    return False


def _angles_in_turn(have, m, given, c, b, d, rights):
    """Some fact of the result says that the angles made in turn at b by the given
    straight lines from b equal two right angles (from bc round to bd, through the
    side where the other given points lie) or four (all round b)."""
    others = sorted((k for k in given if k not in (b, c, d)),
                    key=lambda k: math.atan2(given[k][1] - given[b][1], given[k][0] - given[b][0]))
    if rights == "four":
        ring = others
        want = [ang(ring[i], b, ring[(i + 1) % len(ring)]) for i in range(len(ring))]
        n = 4
    else:
        u = sub(given[c], given[b])
        key = lambda k: math.atan2(cross(u, sub(given[k], given[b])), dot(u, sub(given[k], given[b])))
        if not all(cross(u, sub(given[k], given[b])) > 0 for k in others) and \
           not all(cross(u, sub(given[k], given[b])) < 0 for k in others):
            return False
        ring = [c] + sorted(others, key=lambda k: abs(key(k))) + [d]
        want = [ang(ring[i], b, ring[i + 1]) for i in range(len(ring) - 1)]
        n = 2
    return eq(want, ["R"] * n) in have


def _exterior_angles(have, m, given, made):
    """Some fact of the result says that the exterior angles of the figure whose
    corners are the given points, in order of their letters, together equal four
    right angles, each exterior angle read at a point made on a side produced."""
    V = sorted(given)
    n = len(V)
    for f in have:
        e = eq_sides(f)
        if not e:
            continue
        for x, y in (e, e[::-1]):
            if y != ["R"] * 4 or len(x) != n:
                continue
            ok = True
            for i in range(n):
                a, v, c = V[i], V[(i + 1) % n], V[(i + 2) % n]
                hit = [t for t in x if t[0] == "a" and letters(t)[1] == v and c in letters(t)[::2]
                       and (set(letters(t)[::2]) - {c}) <= made
                       and between(m[a], m[v], m[(set(letters(t)[::2]) - {c}).pop()])]
                ok = ok and len(hit) == 1
            if ok:
                return True
    return False


def _where(kind, args, m):
    """Where a point the trace constructs must be (families.json "construct")."""
    if kind == "made":            # any point a step produces
        return True
    q = m[args[0]]
    a = [m[k] for k in args[1:]]
    if kind == "mid":
        return dist(q, ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2)) < 1e-6
    if kind == "meet":            # on the straight lines a0a1 and a2a3
        return collinear(a[0], a[1], q, ask=2) and collinear(a[2], a[3], q, ask=2)
    if kind == "foot":            # foot of the perpendicular from a0 on the straight line a1a2
        return collinear(a[1], a[2], q, ask=2) and abs(dot(sub(a[0], q), sub(a[2], a[1]))) < 1e-6
    if kind == "bisectors_meet":  # on the bisectors of the angles a0 a1 a2 and a3 a4 a5
        def on_bis(x, v, z):
            if same_place(q, v):
                return False
            # by position, as "mid" and "foot" are: the point's distance
            # from the bisector, at the precision of the stored coordinates
            # (an angle compared at a point near the vertex would magnify
            # the rounding of the coordinates)
            u1, u2, w = sub(x, v), sub(z, v), sub(q, v)
            b = (u1[0] / dist(x, v) + u2[0] / dist(z, v), u1[1] / dist(x, v) + u2[1] / dist(z, v))
            return abs(cross(b, w)) / math.hypot(*b) < 1e-6 and inside_angle(q, x, v, z)
        return on_bis(a[0], a[1], a[2]) and on_bis(a[3], a[4], a[5])
    raise ValueError(kind)


def _renamed_term(t, ren):
    if not isinstance(t, str) or ":" not in t:
        return t
    k, l = t.split(":")
    l = "".join(ren.get(c, c) for c in l)
    return {"s": lambda: seg(*l), "S": lambda: sq(*l), "a": lambda: ang(*l), "t": lambda: tri(*l)}.get(k, lambda: quad(*l) if k == "q" else t)()


def _renamed(f, ren):
    """A hand-written fact or goal with points renamed (note 60 E2)."""
    if not ren:
        return f
    if isinstance(f, dict):
        out = dict(f)
        if "args" in f:
            out["args"] = ["".join(ren.get(c, c) for c in a) for a in f["args"]]
        if "any" in f:
            out["any"] = [[_renamed(x, ren) for x in alt] for alt in f["any"]]
        return out
    if isinstance(f, list) and f and f[0] in ("=", ">"):
        return [f[0], [_renamed_term(t, ren) for t in f[1]], [_renamed_term(t, ren) for t in f[2]]]
    if isinstance(f, list) and f and f[0] == "par":
        return ["par", "".join(ren.get(c, c) for c in f[1]), "".join(ren.get(c, c) for c in f[2])]
    if isinstance(f, list) and f and f[0] in ("sq", "pg", "rh", "line"):
        return [f[0], "".join(ren.get(c, c) for c in f[1])]
    if isinstance(f, list):
        return [_renamed(x, ren) for x in f]
    return f


def _constructed_names(family, g, steps):
    """The name each point the family constructs has in the trace (note 60
    E2): its own name where a step makes it, else the one point of the figure
    at the declared place, where the construction landed on a point already
    drawn and the step named it once. None if some point is not where the
    family declares it."""
    m = coords(list(g.values()))
    for st in steps:
        m.update(coords([st.get("result")]))
        if isinstance(st.get("result"), dict) and "pt" in st["result"]:
            m[st["result"]["pt"]] = tuple(st["result"]["at"])
    # every point a step makes, the points of a construction that makes several (MAKES) included
    made = {p["pt"] for st in steps for p in result_points(st.get("result"))}
    ren = {}
    for name, (kind, *args) in family.get("construct", {}).items():
        if name in made:
            if not _where(kind, [name, *args], m):
                return None
            continue
        if kind == "made":
            return None
        at = [k for k in m if k != name and _where(kind, [k, *args], m)]
        if len(at) != 1:
            return None
        ren[name] = at[0]
    return ren, m, made


def _given_names(family, g):
    """The one name a family gives a place where two of its given points fall
    together (families.json "one_name", note 60 E2): {"E": ["A", ...]} says
    that when the given point E is at the place of A (or another listed
    point), that place is named E and A is not given."""
    ren = {}
    for keep, others in family.get("one_name", {}).items():
        gone = [o for o in others if o not in g]
        if len(gone) == 1 and keep in g:
            ren[gone[0]] = keep
    return ren


def _family_check(g, params, r, family=None, steps=None):
    """Trace review 1, B4: the goal and the hypotheses come from the family's
    declaration (families.json "hyp", "goal", "construct", "palette"),
    never from the solver. The givens' facts must be exactly the declared
    hypotheses; the last result must state every declared goal fact (or pass
    the declared predicate); every point the goal names that is not given must
    be produced by a step, at the declared place; the rules the palette masks
    are unused, inside suppositions too (§7.12 item 7, §7.16 rule 10)."""
    if family is None or steps is None or "goal" in g:
        return False
    gren = _given_names(family, g)
    def key(f):
        # a straight line's points are its datum; their order along it is
        # co-exact, read off the figure (note 61 F1)
        return str(["line", "".join(sorted(f[1]))]) if is_fact(f) and f[0] == "line" else str(f)
    hyp = sorted(key(norm(f)) for f in _renamed(_case(family.get("hyp", []), params), gren)
                 if not (is_fact(f) and f[0] == "line" and len(set(norm(f)[1])) < len(norm(f)[1])))
    given = sorted(key(v) for v in g.values() if is_fact(v) or (isinstance(v, list) and v and is_fact(v[0])))
    if hyp != given:
        return False
    named = _constructed_names(family, g, steps)
    if named is None:
        return False
    ren, m, made = named
    ren = {**gren, **ren}
    mask = set(family.get("palette", {}).get("mask", []))

    def uses_masked(sts):
        return any(st.get("rule") in mask or uses_masked(st.get("expansion") or []) for st in sts)
    if uses_masked(steps):
        return False
    have = facts_of(r)
    goal = _renamed(_case(family["goal"], params), ren)
    if isinstance(goal, dict) and "any" in goal:      # equivalent statements of the one result
        return bool(have) and any(all(norm(f) in have for f in alt) for alt in goal["any"])
    if isinstance(goal, dict):
        given = {k: tuple(v["at"]) for k, v in g.items() if is_point(v)}
        if goal["pred"] == "divides_through":
            return _divides_through(have, m, *goal["args"])
        if goal["pred"] == "angles_in_turn":
            return _angles_in_turn(have, m, given, *goal["args"])
        if goal["pred"] == "exterior_angles":
            return _exterior_angles(have, m, given, made - set(given))
        return False
    return bool(have) and all(norm(f) in have for f in goal)


def read_by_check(family, params, r, g=None, steps=None):
    """The positions, in facts_of(r), of the facts of the last result that the
    family's check reads (note 58 L1): those it matches to the declared goal
    (for equivalent alternatives, the first one it accepts); every fact when
    the goal is a predicate on the result as a whole. With the trace's givens
    and steps, a constructed point keeps the name the trace gives it (note 60)."""
    have = facts_of(r)
    ren = {**_given_names(family, g), **(_constructed_names(family, g, steps) or ({},))[0]} if steps is not None else {}
    goal = _renamed(_case(family["goal"], params), ren)
    if isinstance(goal, dict) and "any" in goal:
        alt = next((a for a in goal["any"] if all(norm(f) in have for f in a)), None)
        assert alt is not None, "the last result does not state the goal"
        want = [norm(f) for f in alt]
    elif isinstance(goal, dict):
        return list(range(len(have)))
    else:
        want = [norm(f) for f in goal]
    out = [i for i, f in enumerate(have) if f in want]
    assert out, "the last result does not state the goal"
    return out


def _anchor_check(g, params, r, family=None, steps=None):
    """P step 4: an anchor problem isolates one atom (or, for a step concluding the impossible about a figure,
    poses it inside the supposition it closes: family "within"; for a step on a denied denial, poses it after
    the supposition that brings it: family "after"). Its declared rule is the
    only non-base step (scopes included), every input of that step is a given,
    every given fact other than a stated straight line is an input of it
    (nothing else is supposed), and only base steps follow it."""
    if family is None or steps is None:
        return False
    if family.get("within") == "suppose":
        # a step concluding the impossible about a figure, posed inside the supposition it closes: the
        # supposition is the one top step, its inputs given, and the step ends its scope
        top = [x for x in steps if x.get("kind") == "suppose" or x.get("rule") not in BASE]
        return (len(top) == 1 and top[0].get("kind") == "suppose" and bool(top[0].get("expansion"))
                and top[0]["expansion"][-1].get("rule") == family["rule"]
                and all(str(i).split("#")[0].startswith("given:") for i in top[0]["inputs"]))
    if family.get("after") == "suppose":
        # a step whose premise is a denied denial, posed after the supposition that brings it: the supposition,
        # its inputs given, then the step on the supposition's conclusion, and only base steps after
        top = [x for x in steps if x.get("kind") == "suppose" or x.get("rule") not in BASE]
        return (len(top) == 2 and top[0].get("kind") == "suppose" and bool(top[0].get("expansion"))
                and all(str(i).split("#")[0].startswith("given:") for i in top[0]["inputs"])
                and top[1].get("rule") == family["rule"]
                and [str(i).split("#")[0] for i in top[1]["inputs"]] == [f"step:{top[0]['id']}"])
    def walk(sts):
        out = []
        for st in sts:
            if st.get("kind") == "suppose":
                out.append(st)
                out += walk(st.get("expansion") or [])
            elif st.get("rule") not in BASE:
                out.append(st)
        return out
    taught = walk(steps)
    if len(taught) != 1 or taught[0].get("rule", taught[0].get("kind")) != family["rule"]:
        return False
    st = taught[0]
    if not all(str(i).split("#")[0].startswith("given:") for i in st["inputs"]):
        return False
    # a pick's anchor may also give statements its source held at the step, on which a rival card binds
    # (anchors._gate); they are the family's rival_givens
    if family.get("rival_givens") and not st.get("pick"):
        return False
    used = {str(i).split("#")[0][len("given:"):] for i in st["inputs"]} | set(family.get("rival_givens") or [])
    # a stated straight line is where the figure's points lie, not a premise
    # (note 61 F2): it need not be an input
    facts = {k for k, v in g.items() if (is_fact(v) and v[0] not in POSITIONAL_FACTS)
             or (isinstance(v, list) and v and is_fact(v[0]))}
    # what follows the atom's step is base (the joins of what it speaks of)
    after = steps[steps.index(st) + 1:] if st in steps else None
    return facts <= used and after is not None and all(x.get("rule") in BASE for x in after)


def _all_steps(sts):
    for x in sts:
        yield x
        yield from _all_steps(x.get("expansion") or [])


def _aux_check(g, params, r, family=None, steps=None):
    """Note 147 §4: an auxiliary construction's anchor poses the construction with what it is for. Its first
    step is the construction, carrying `aux`; its last non-base step applies the rule it is for (itself, or
    within the supposition it takes whole), or ends the scope whose goal it is for, and states the family's goal; every given fact is an input of some step; no step but the first carries `aux`. A choice made for the
    supposition it refutes is posed inside that supposition, taken whole as the first step."""
    if family is None or not steps:
        return False
    first = steps[0]
    if first.get("kind") == "suppose":
        # a choice made for the supposition it refutes is posed with the supposition taken whole: the choice
        # is the one step of its scope that carries `aux`
        inner = [x for x in first.get("expansion") or [] if isinstance(x.get("aux"), dict)]
        if len(inner) != 1 or inner[0]["aux"].get("for") != "suppose":
            return False
        first = inner[0]
    if first.get("rule") != family["rule"] or not isinstance(first.get("aux"), dict):
        return False
    taught = [x for x in steps if x.get("rule") not in BASE]

    def applies(x, rule):        # the step, or a supposition whose scope applies the rule (reductio)
        # a step made for the goal of its scope (the trace's end, or the supposition it refutes) is posed with
        # the steps to that end, and the last of them states it (note 147 §4)
        return rule in ("goal", "suppose") or x.get("rule") == rule or any(applies(z, rule) for z in x.get("expansion") or [])
    end = steps[-1] if first["aux"].get("for") in ("goal", "suppose") else (taught[-1] if taught else None)
    if not taught or not applies(end, first["aux"].get("for")) or end.get("result") != family.get("goal"):
        return False
    if any(isinstance(x.get("aux"), dict) for x in steps[1:]):
        return False
    # the source's statements given so that the choice has wrong bindings (anchors._gate) need not be read
    used = {str(i).split("#")[0][len("given:"):] for x in _all_steps(steps) for i in x.get("inputs") or []
            if str(i).startswith("given:")} | set(family.get("rival_givens") or [])
    facts = {k for k, v in g.items() if (is_fact(v) and v[0] not in POSITIONAL_FACTS)
             or (isinstance(v, list) and v and is_fact(v[0]))}
    return facts <= used


def _suppose_check(g, params, r, family=None, steps=None):
    """Note 51 with P step 4: supposing the contrary is posed with the argument it opens. The only step
    outside base gestures at the top is the supposition, every input of it is a given, its result is the
    family's goal, and every given fact is an input of a step (nothing else is supposed)."""
    if family is None or not steps:
        return False
    top = [x for x in steps if x.get("kind") == "suppose" or x.get("rule") not in BASE]
    if len(top) != 1 or top[0].get("kind") != "suppose" or top[0].get("result") != family.get("goal"):
        return False
    if not all(str(i).split("#")[0].startswith("given:") for i in top[0]["inputs"]):
        return False

    def inputs(sts):
        for x in sts:
            yield from x.get("inputs") or []
            yield from inputs(x.get("expansion") or [])
    used = {str(i).split("#")[0][len("given:"):] for i in inputs(steps) if str(i).startswith("given:")}
    facts = {k for k, v in g.items() if (is_fact(v) and v[0] not in POSITIONAL_FACTS)
             or (isinstance(v, list) and v and is_fact(v[0]))}
    return facts <= used


CHECKERS = {"family": _family_check, "anchor": _anchor_check, "aux": _aux_check, "suppose": _suppose_check}


# ---------------------------------------------------------------- what is drawn

# A construction gives its point and its fact; every straight line on the
# figure is drawn by a base gesture (a join or a line produced), which is
# also what a mark is made on. So nothing else draws.
DRAWS = {}


def _lines_named(f):
    """The straight lines (pairs of point names) a fact speaks of: the line of
    a segment, the arms of an angle, the sides of a triangle or a figure, the
    two lines of a parallel. A square on a line (S:) is a magnitude and needs
    nothing drawn."""
    out = []
    if not is_fact(f):
        return out
    if f[0] == "par":
        return [tuple(f[1]), tuple(f[2])]
    if f[0] in ("pg", "sq", "rh"):
        n = f[1]
        return [(n[i], n[(i + 1) % len(n)]) for i in range(len(n))]
    if f[0] == "not":
        return _lines_named(f[1])
    if f[0] in CIRCLE_LINES:
        return CIRCLE_LINES[f[0]](f)
    if f[0] not in ("=", ">"):
        return out
    for side in f[1:]:
        for t in side:
            if not isinstance(t, str) or ":" not in t:
                continue
            k, n = t.split(":", 1)
            if k == "s":
                out.append((n[0], n[1]))
            elif k == "a":
                out += [(n[1], n[0]), (n[1], n[2])]
            elif k == "t":
                out += [(n[0], n[1]), (n[1], n[2]), (n[0], n[2])]
            elif k in ("q", "n"):        # a figure, or a gnomon by its outline
                out += [(n[i], n[(i + 1) % len(n)]) for i in range(len(n))]
            elif k == "r":               # the rectangle contained by two straight lines
                out += [(n[0], n[1]), (n[2], n[3])]
    return out


def _covered(m, objs, x, y):
    """Whether the segment xy lies within the union of the drawn objects on its line."""
    p, q = m[x], m[y]
    u = sub(q, p)
    L2 = dot(u, u)
    if same_place(p, q):
        return True
    par_ = lambda z: dot(sub(z, p), u) / L2
    iv = []
    for kind, a, b in objs:
        if a not in m or b not in m or not (collinear(p, q, m[a], ask=2) and collinear(p, q, m[b], ask=2)):
            continue
        ta, tb = par_(m[a]), par_(m[b])
        if kind == "seg":
            iv.append((min(ta, tb), max(ta, tb)))
        else:                                   # a ray from a through b, beyond b
            iv.append((ta, math.inf) if tb > ta else (-math.inf, ta))
    reach = 0.0
    for lo, hi in sorted(iv):
        if lo > reach + 1e-9:
            break
        reach = max(reach, hi)
        if reach >= 1 - 1e-9:
            return True
    return False


def _figure_findings(givens, steps):
    """Every straight line a fact speaks of is drawn by the time the fact is
    used: a given segment, a join, or a line produced (trace review 2 S2). A
    given fact is read at the start; a step's conclusion when a later step
    takes it as input, and the last step's at the end. (A construction states
    its fact about the line it makes before the line is drawn; a rule with
    several conclusions says the unused ones only implicitly.) Steps inside a
    supposition speak of its own figure and are not read here."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    objs = [("seg", v["seg"][0], v["seg"][1]) for v in givens.values() if isinstance(v, dict) and "seg" in v]
    out = []
    # one name, one place (module docstring; trace review 5 S2)
    ks = sorted(m)
    for i, x in enumerate(ks):
        for y in ks[:i]:
            if same_place(m[x], m[y]):
                out.append(f"the given points {y} and {x} are at one place")

    def read(facts, who):
        for f in facts:
            for x, y in _lines_named(f):
                if x in m and y in m and not _covered(m, objs, x, y):
                    out.append(f"{who} speaks of the straight line {x}{y}, which is not drawn")
    for k, v in givens.items():
        if not is_point(v) and not (isinstance(v, dict) and "seg" in v):
            read(facts_of(v), f"given {k}")
    res = {}
    for st in steps:
        for ref in st["inputs"]:
            ref, _, comp = str(ref).partition("#")
            if ref.startswith("step:") and ref[5:] in res:
                if (is_point(res[ref[5:]]) and not comp and PRODUCTIONS[st["rule"]]["role"] != "infer") \
                        or (comp and not comp.isdigit()):
                    continue                 # the point itself, not its facts
                fs = facts_of(res[ref[5:]])
                read(fs if not comp else [fs[int(comp)]], f"step {st['id']} ({st['rule']}) uses {ref[5:]}, which")
        prod = PRODUCTIONS.get(st["rule"], {})
        if "triangles" in prod:
            # a proposition about triangles speaks of their sides (trace review 3 M6)
            vs = []
            for ref in st["inputs"][prod["triangles"][0]:]:
                kind, _, name = str(ref).partition(":")
                name, _, comp = name.partition("#")
                vs.append(givens[name]["pt"] if kind == "given" else component(res[name], comp)["pt"] if comp else res[name]["pt"])
            for i in range(0, len(vs) - 2, 3):
                a, b, c = vs[i:i + 3]
                for x, y in ((a, b), (b, c), (c, a)):
                    if not _covered(m, objs, x, y):
                        out.append(f"step {st['id']} ({st['rule']}) speaks of the triangle {a}{b}{c}, whose side {x}{y} is not drawn")
        if st["rule"] in GIVEN_LINES:
            # a construction speaks of the straight lines it is given (Euclid's "a given finite straight
            # line", "a given angle", "a given triangle"): they are drawn before it is made (§7.16 rule 1)
            names_ = []
            for ref in st["inputs"]:
                kind, _, name = str(ref).partition(":")
                name, _, comp = name.partition("#")
                v = givens.get(name) if kind == "given" else (component(res[name], comp) if comp else res.get(name))
                names_.append(v["pt"] if is_point(v) else None)
            for i, j in GIVEN_LINES[st["rule"]](len(names_)):
                x, y = names_[i], names_[j]
                if x and y and x != y and x in m and y in m and not _covered(m, objs, x, y):
                    out.append(f"step {st['id']} ({st['rule']}) is given the straight line {x}{y}, which is not drawn")
        r = st["result"]
        if st["rule"] == "g.join" and isinstance(r, dict) and "seg" in r and _covered(m, objs, *r["seg"]):
            # a step a learner does not take (trace review 5 S1, review 6 M3)
            out.append(f"step {st['id']} joins {r['seg']}, which is already drawn")
        for p in result_points(r):
            ok = new_place(p["pt"], tuple(p["at"]), m)
            if not ok:
                out.append(f"step {st['id']} ({st['rule']}) puts {p['pt']} at the place of {place_of(tuple(p['at']), m) or p['pt']}")
            m[p["pt"]] = tuple(p["at"])
        if isinstance(r, dict) and "seg" in r:
            objs.append(("seg", r["seg"][0], r["seg"][1]))
        if isinstance(r, dict) and "ray" in r:
            objs.append(("ray", r["ray"][0], r["ray"][1]))
        res[st["id"]] = r
    if steps:
        read(facts_of(steps[-1]["result"]), f"the last step {steps[-1]['id']}")
    return out


def dead_produces(givens, steps, ends=None):
    """The produces no later step uses beyond the end produced (trace review
    5 S1). A line produced beyond B is used when a later step that takes it
    puts a point beyond B, or when a straight line a later fact speaks of is
    drawn only because of it (run as if the line were not produced)."""
    import copy
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    for st in steps:
        for p in result_points(st["result"]):
            m.setdefault(p["pt"], tuple(p["at"]))
    out = []
    base = _figure_findings(givens, steps)
    for i, st in enumerate(steps):
        if st["rule"] != "g.produce":
            continue
        a, b = st["result"]["ray"]
        # the ends where the line was produced, when the builder knows them (a name can name another point in
        # a later figure); else the first place each name has
        pa, pb = (ends or {}).get(st["id"]) or (m[a], m[b])
        ref = f"step:{st['id']}"
        live = any(ref in later["inputs"] and is_point(later["result"])
                   and on_ray(tuple(later["result"]["at"]), pa, pb)
                   and not between(pa, tuple(later["result"]["at"]), pb)
                   for later in steps[i + 1:])
        if not live:
            alt = copy.deepcopy(steps)
            alt[i]["result"] = {"seg": "".join(sorted(a + b))}
            live = len(_figure_findings(givens, alt)) > len(base)
        if not live:
            out.append(st["id"])
    return out


def figure_findings(givens, steps, family=None):
    """The replay's figure checks: the lines facts speak of are drawn, one
    name for one place, no join of a line already drawn, and no line produced
    that nothing uses beyond its end. The step builder refuses the same, so
    that a stored trace and a built one are held alike (trace review 6 M3)."""
    out = _figure_findings(givens, steps) + [
        f"step {k} produces a straight line nothing uses beyond its end" for k in dead_produces(givens, steps)]
    # no reading within the margin of its boundary (note 62 G2), as the
    # builder refuses, at the figure's scale (note 64 J5)
    out += reading_findings(givens, steps, family)
    # a supposition's argument has its own figure: the builder's refusals hold
    # there too (trace review 7 M2)
    for st in steps:
        if st.get("kind") == "suppose":
            out += [f"in the supposition at {st['id']}: {f}" for f in _builder_refusals(st["figure"], st.get("expansion") or [])]
    return out


def _builder_refusals(givens, steps):
    """What the step builder refuses as each step is made, read back from the
    steps: a point at a drawn place under another name, and a join of a line
    already drawn (the replay of `Trace.step`)."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if is_point(v)}
    objs = [("seg", v["seg"][0], v["seg"][1]) for v in givens.values() if isinstance(v, dict) and "seg" in v]
    out = []
    for st in steps:
        r = st["result"]
        if st["rule"] == "g.join" and isinstance(r, dict) and "seg" in r and all(x in m for x in r["seg"]) \
                and _covered(m, objs, *r["seg"]):
            out.append(f"step {st['id']} joins {r['seg']}, which is already drawn")
        for p in result_points(r):
            ok = new_place(p["pt"], tuple(p["at"]), m)
            if not ok:
                out.append(f"step {st['id']} ({st['rule']}) puts {p['pt']} at the place of {place_of(tuple(p['at']), m) or p['pt']}")
            m[p["pt"]] = tuple(p["at"])
        if isinstance(r, dict) and "seg" in r:
            objs.append(("seg", r["seg"][0], r["seg"][1]))
        if isinstance(r, dict) and "ray" in r:
            objs.append(("ray", r["ray"][0], r["ray"][1]))
        if st.get("kind") == "suppose":
            out += [f"in the supposition at {st['id']}: {f}" for f in _builder_refusals(st["figure"], st.get("expansion") or [])]
    return out



# ---------------------------------------------------------------- superposition (Common Notion 4; I.4, I.8)
#
# Euclid proves I.4 and I.8 by applying one triangle to another. The application is written as facts that
# name it, "ABC|DEF": the triangle ABC applied to DEF with A on D, the straight line AB along DE, and C on
# the side of DE where F is. What falls where under it is a fact of its own:
#   ["applied", "ABC", "DEF"]          the application
#   ["falls", "ABC|DEF", X, Y]         the point X falls on the point Y
#   ["along", "ABC|DEF", "XZ", "YW"]   the straight line from X through Z falls along the one from Y through W
#   ["fits", "ABC|DEF", "XZ", "YW"]    the finite straight line XZ coincides with YW
# A figure's coordinates check each (trace.numeric): the motion that takes A to D and AB along DE, turned
# over where C and F would otherwise lie on opposite sides, takes each point where its fact says.

SUP_KINDS = ("applied", "falls", "along", "fits")


def sup_motion(app, m):
    """The motion of an application "ABC|DEF" on the coordinates m: a function taking a place to its image."""
    (A, B, C), (D, E, F) = app.split("|")[0], app.split("|")[1]
    a, b, c, d, e, f = (m[x] for x in (A, B, C, D, E, F))
    u = sub(b, a)
    w = sub(e, d)
    lu, lw = math.hypot(*u), math.hypot(*w)
    cu, su = u[0] / lu, u[1] / lu
    cw, sw = w[0] / lw, w[1] / lw
    flip = (cross(u, sub(c, a)) > 0) != (cross(w, sub(f, d)) > 0)

    def img(p):
        x, y = p[0] - a[0], p[1] - a[1]
        # into AB's frame, turned over if need be, then out along DE's
        s, t = x * cu + y * su, -x * su + y * cu
        if flip:
            t = -t
        return (d[0] + s * cw - t * sw, d[1] + s * sw + t * cw)
    return img


def sup_numeric(f, m):
    k = f[0]
    if k == "applied":
        return True
    img = sup_motion(f[1], m)
    near = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1]) < 1e-6
    if k == "falls":
        return near(img(m[f[2]]), m[f[3]])
    if k == "along":
        (X, Z), (Y, W) = f[2], f[3]
        if not near(img(m[X]), m[Y]):
            return False
        u = sub(img(m[Z]), m[Y])
        w = sub(m[W], m[Y])
        return abs(cross(u, w)) < 1e-6 * max(1.0, math.hypot(*u) * math.hypot(*w)) and dot(u, w) > 0
    if k == "fits":
        (X, Z), (Y, W) = f[2], f[3]
        return near(img(m[X]), m[Y]) and near(img(m[Z]), m[W])
    raise ValueError(f)


def _sup_apply(v):
    """Apply the triangle ABC to DEF, A on D and AB along DE, C towards F. Inputs A, B, C, D, E, F; the
    application, A falling on D and AB falling along DE."""
    assert len(v) == 6 and all(is_point(p) for p in v)
    A, B, C, D, Ee, F = names(v)
    assert triangle(xy(v[0]), xy(v[1]), xy(v[2])) and triangle(xy(v[3]), xy(v[4]), xy(v[5])), "not two triangles"
    assert len({A, B, C}) == 3 and {A, B, C} != {D, Ee, F}, "a triangle applied to itself"
    p = f"{A}{B}{C}|{D}{Ee}{F}"
    return [["applied", A + B + C, D + Ee + F], ["falls", p, A, D], ["along", p, A + B, D + Ee]]


def _sup_point(v):
    """A straight line falling along another from the point it falls on, and equal to it: its end falls on the
    other's end. Inputs: XZ along YW, then XZ = YW; the result Z falls on W."""
    al, e = one_fact(v[0]), one_fact(v[1])
    assert al[0] == "along", "not a straight line falling along another"
    (X, Z), (Y, W) = al[2], al[3]
    assert e[0] == "=" and sorted([e[1], e[2]]) == sorted([[seg(X, Z)], [seg(Y, W)]]), "not those two straight lines equal"
    return ["falls", al[1], Z, W]


def _sup_line(v):
    """An angle applied to an equal angle, one arm along the other's: the other arms fall along each other.
    Inputs: XZ along YW, then the angle ZXU equal to the angle WYV, U and V vertices of the applied triangles;
    the result XU falls along YV."""
    al, e = one_fact(v[0]), one_fact(v[1])
    assert al[0] == "along", "not a straight line falling along another"
    p = al[1]
    (X, Z), (Y, W) = al[2], al[3]
    s1, s2 = eq_sides_of(e)
    s1, s2 = single(s1), single(s2)
    assert s1 and s2 and s1.startswith("a:") and s2.startswith("a:"), "not two angles equal"
    for g, h in ((s1, s2), (s2, s1)):
        a1, x, b1 = letters(g)
        a2, y, b2 = letters(h)
        if x != X or y != Y:
            continue
        for U, Z1 in ((a1, b1), (b1, a1)):
            for V, W1 in ((a2, b2), (b2, a2)):
                if Z1 == Z and W1 == W:
                    T1, T2 = p.split("|")
                    assert U in T1 and V in T2, "the other arms are not sides of the applied triangles"
                    return ["along", p, X + U, Y + V]
    raise AssertionError("the angles are not at the points that fall on each other, on those arms")


def _sup_join(v):
    """Two points falling on two points: the straight lines joining them coincide, since two straight lines
    cannot enclose a space. Inputs: X falls on Y, Z falls on W."""
    f1, f2 = one_fact(v[0]), one_fact(v[1])
    assert f1[0] == "falls" and f2[0] == "falls" and f1[1] == f2[1], "not two points of one application"
    X, Y, Z, W = f1[2], f1[3], f2[2], f2[3]
    assert X != Z and Y != W
    return ["fits", f1[1], X + Z, Y + W]


def _cn4(v):
    """Common Notion 4: things which coincide with one another are equal to one another. A finite straight
    line that fits another equals it; an angle or a triangle whose vertices fall on another's equals it.
    Inputs: the fits fact, or the falls facts of the vertices (the angle's in order round it)."""
    fs = [one_fact(x) for x in v]
    assert fs and all(f and f[0] in ("fits", "falls") for f in fs) and len({f[1] for f in fs}) == 1
    if len(fs) == 1 and fs[0][0] == "fits":
        (X, Z), (Y, W) = fs[0][2], fs[0][3]
        return eq([seg(X, Z)], [seg(Y, W)])
    assert all(f[0] == "falls" for f in fs)
    src, dst = [f[2] for f in fs], [f[3] for f in fs]
    if len(fs) == 3:
        raise AssertionError("three points: write the angle (cn.4.angle) or the triangle (cn.4.triangle)")
    raise AssertionError("not a coincidence cn.4 reads")


def _cn4_angle(v):
    """The angle whose vertex and arms' points fall on another's equals it. Inputs X, V, Z falling on
    X', V', Z' (in that order: the angle XVZ)."""
    fs = [one_fact(x) for x in v]
    assert len(fs) == 3 and all(f[0] == "falls" for f in fs) and len({f[1] for f in fs}) == 1
    (X, V, Z), (X2, V2, Z2) = [f[2] for f in fs], [f[3] for f in fs]
    return eq([ang(X, V, Z)], [ang(X2, V2, Z2)])


def _cn4_triangle(v):
    fs = [one_fact(x) for x in v]
    assert len(fs) == 3 and all(f[0] == "falls" for f in fs) and len({f[1] for f in fs}) == 1
    (X, V, Z), (X2, V2, Z2) = [f[2] for f in fs], [f[3] for f in fs]
    return eq([tri(X, V, Z)], [tri(X2, V2, Z2)])


def _sup_only_place(v):
    """A point that falls on no place but one falls on that one: from "the point X does not fall on G", G
    any place other than Y (the supposition's), X falls on Y. Inputs: the denial, then the point Y."""
    f, y = v
    assert is_fact(f) and f[0] == "not" and f[1][0] == "falls" and is_point(y)
    return ["falls", f[1][1], f[1][2], y["pt"]]


reg("sup.apply", "infer", arity=6, run=_sup_apply)
reg("sup.point", "infer", arity=2, run=_sup_point)
reg("sup.line", "infer", arity=2, run=_sup_line)
reg("sup.join", "infer", arity=2, run=_sup_join)
reg("sup.only_place", "infer", arity=2, run=_sup_only_place)
reg("cn.4", "infer", arity=1, run=_cn4)
reg("cn.4.angle", "infer", arity=3, run=_cn4_angle)
reg("cn.4.triangle", "infer", arity=3, run=_cn4_triangle)


# Productions may also live in productions_<group>.py beside this file: each runs in this module's namespace
# (reg, the term helpers, the checks), so a group of primitives can be written apart from this file. Each
# file holds only primitive steps (definitions, postulates, common notions, readings of the figure); every
# proposition's proof is a call (tools/props.py).
import pathlib as _pl  # noqa: E402
for _mod in sorted(_pl.Path(__file__).resolve().parent.glob("productions_*.py")):
    exec(compile(_mod.read_text(), str(_mod), "exec"), globals())


# ---------------------------------------------------------------- which case of a proposition the figure is

def _equal_case(v):
    """Inside a proposition's proof: the case its figure is in, where the proof argues each case apart and the
    case is that two angles of the figure are equal (I.13: the straight line stands at right angles, the angles
    it makes equal). The proposition is proved for both cases, so reading which one the citing figure is in
    assumes nothing; the trace refuses it outside a proposition's proof. Inputs: X, V, Y, then X2, V2, Y2; the
    angle XVY equals X2V2Y2, as the figure has it exactly."""
    assert len(v) == 6 and all(is_point(p) for p in v)
    a = [xy(p) for p in v]
    n = names(v)
    assert equal_case_holds(*a), "the angles are not equal: this is the other case"
    return eq([ang(*n[:3])], [ang(*n[3:])])


def equal_case_holds(x, v, y, x2, v2, y2):
    """Whether the angles xvy, x2v2y2 are equal as the figure has them exactly: the one test both a proof choosing
    its case and the step case.equal apply."""
    def angle(p, q, r):
        u, w = sub(p, q), sub(r, q)
        return math.atan2(abs(cross(u, w)), dot(u, w))
    return abs(angle(x, v, y) - angle(x2, v2, y2)) < 1e-7


reg("case.equal", "choose", arity=6, run=_equal_case)
