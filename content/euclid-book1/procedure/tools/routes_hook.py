"""Book I's end states for the route search (procedure/routes.py; note 158 §2).

Book I's written-anchor checkers (`anchor`, `aux`, `suppose` in productions.py) judge an anchor's stored trace:
that its declared rule is its one taught step. That is a check that the anchor isolates its atom (P step 4),
not an end state, so a route the search finds is judged here by what the anchor asks for: its family's goal,
the statement it concludes. A route passes when its last result states every fact of the goal (`norm`, as
`_family_check` reads a goal); a decision's anchor, when it decides the option its stored step decides. A sampled family's checker (`family`) reads the steps for the points a
construction names, so no end state is given for it here and the search does not judge one.

`apply` applies a production as the step builder does (tools/trace.py `Trace.step`, `Trace.tool`): a
statement's cases by the case its inputs fit, a triangle's vertices and the points a parallel is written with
completed from the page, a construction's new point computed by its rule (`P.WANT`) under a fresh name once
the straight lines it is given are drawn (`P.GIVEN_LINES`), a
meeting of two drawn objects marked where they meet. It reads the figure with no margin and no exact-incidence
refusal, so its results are a superset of the step builder's: a route it finds is a candidate to replay with
the step builder, and a closure it finishes with none holds every result the step builder could reach, except
where a step takes a place from a continuum. Those are `FREE` (a point taken anywhere on an object, and a
construction whose point only names its line, P.FREE_ON): `apply` gives them no result, or the default place
only, so a closure that allows one is not every valid derivation and certifies nothing.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import math  # noqa: E402

sys.path.insert(0, str(HERE.parents[3] / "procedure"))
import construct  # noqa: E402

from trace import P  # noqa: E402

# Steps that take a place from a continuum: the closure has no finite set of their results (above).
FREE = frozenset({"g.point", *P.FREE_ON})
# Steps whose result is a choice the search does not enumerate: a method's name, read by no port, and a
# negative commit's option, judged by the decision's own end state.
CHOICES = frozenset({"plan", "pick.not"})
NAMES = "ZYXWVUTSRQONMLKJIHGFEDCBA"


def end_state(family, problem):
    """judge(givens, params, result) for a written anchor's family, or None. A goal that is a statement (a fact
    or a conjunction) is reached when the last result states every fact of it; a goal that is a decision
    (`decide`) is reached by the option its stored step decides, which its production computes from the
    figure. A construction's goal (its new points with the facts they carry) is reached by its facts."""
    if family.get("kind") != "anchor" or family.get("goal") is None:
        return None
    goal = family["goal"]
    if isinstance(goal, dict) and "facts" not in goal:
        if "decide" not in goal:
            return None
        steps = (problem.get("traces") or [{}])[0].get("steps") or []
        if not steps:
            return None
        want = steps[-1].get("result")
        return lambda g, params, r: r == want
    facts = [goal] if P.is_fact(goal) else P.facts_of(goal)
    if not facts:
        return None
    want = [P.norm(f) for f in facts]

    def judge(g, params, r):
        have = P.facts_of(r)
        return bool(have) and all(f in have for f in want)
    return judge


_PAGE = {"id": None, "n": 0}


def _page(page):
    """The page's points by name (givens, construction results, the points a construction makes), its drawn
    straight lines and its parallels, read once per carrier: the closure's page only grows."""
    c = _PAGE
    if c["id"] != id(page) or c["n"] > len(page) or (page and c.get("first") is not page[0]):
        c.clear()
        c.update(id=id(page), n=0, pts={}, objs=[], pars=[], first=page[0] if page else None)
    for v in page[c["n"]:]:
        if P.is_point(v):
            c["pts"].setdefault(v["pt"], v)
        elif isinstance(v, dict) and isinstance(v.get("points"), dict):
            for k, at in v["points"].items():
                c["pts"].setdefault(k, {"pt": k, "at": at})
        if isinstance(v, dict):
            c["objs"] += [(k, *v[k]) for k in ("seg", "ray") if k in v]
        c["pars"] += P.pars_of(v)
    c["n"] = len(page)
    return c


def _fresh(pts, n):
    free = [c for c in NAMES if c not in pts]
    if len(free) < n:
        raise ValueError("no fresh names")
    return "".join(free[:n])


def _meetings(o1, o2, m):
    """Where two drawn objects meet, each as drawn (a segment between its ends, a ray from its origin)."""
    a, b = P._obj_pts(o1, m), P._obj_pts(o2, m)
    cands = []
    if a[0] != "circle" and b[0] != "circle":
        (p, q), (r, s_) = a[1:3], b[1:3]
        d = (q[0] - p[0]) * (s_[1] - r[1]) - (q[1] - p[1]) * (s_[0] - r[0])
        if abs(d) > 1e-12:
            t = ((r[0] - p[0]) * (s_[1] - r[1]) - (r[1] - p[1]) * (s_[0] - r[0])) / d
            cands.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    elif a[0] == "circle" and b[0] == "circle":
        (c1, r1), (c2, r2) = a[1:], b[1:]
        dx, dy = c2[0] - c1[0], c2[1] - c1[1]
        d = math.hypot(dx, dy)
        if 0 < d <= r1 + r2 and d >= abs(r1 - r2):
            x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
            h = math.sqrt(max(r1 * r1 - x * x, 0.0))
            mx, my = c1[0] + x * dx / d, c1[1] + x * dy / d
            cands += [(mx - h * dy / d, my + h * dx / d), (mx + h * dy / d, my - h * dx / d)]
    else:
        ln, ci = (a, b) if b[0] == "circle" else (b, a)
        (p, q), (c, r) = ln[1:3], ci[1:]
        ux, uy = q[0] - p[0], q[1] - p[1]
        fx, fy = p[0] - c[0], p[1] - c[1]
        A, B, C = ux * ux + uy * uy, 2 * (fx * ux + fy * uy), fx * fx + fy * fy - r * r
        disc = B * B - 4 * A * C
        if A > 0 and disc >= 0:
            for sg in (-1, 1):
                t = (-B + sg * math.sqrt(disc)) / (2 * A)
                cands.append((p[0] + t * ux, p[1] + t * uy))
    return [x for x in cands if P._on(a, x) and P._on(b, x)]


def apply(rule, vals, page):
    """The results the step builder can give applying `rule` to vals with the page's points (above)."""
    if rule in CHOICES:
        return []
    prod = P.PRODUCTIONS[rule]
    pg = _page(page)
    pts = pg["pts"]
    vals = list(vals)
    if "triangles" in prod and len(vals) == prod["triangles"][0]:
        tris = prod["triangles"][1](vals)
        vals += [pts[c] for tr in tris for c in tr]
    if "extras" in prod:
        k = prod["extras"]
        tail = [pts[n] for n in P.extra_names(vals[:k], k)]
        if len(vals) > k and [v.get("pt") if isinstance(v, dict) else None for v in vals[k:]] != [t["pt"] for t in tail]:
            return []
        vals = vals[:k] + tail
    if prod.get("arity") is not None and prod["arity"] != len(vals):
        return []
    if "ports" in prod and getattr(P, "SORTS", None) and not construct.fits(P, rule, vals):
        return []
    if "in_bounds" in prod and not prod["in_bounds"](vals):
        return []
    if rule in P.GIVEN_LINES:
        # a construction's given straight lines are drawn first (productions.GIVEN_LINES, §7.16 rule 1)
        m = {k: tuple(v["at"]) for k, v in pts.items()}
        objs = pg["objs"]
        ns = [v.get("pt") if isinstance(v, dict) else None for v in vals]
        for i, j in P.GIVEN_LINES[rule](len(ns)):
            x, y = ns[i], ns[j]
            if x and y and x != y and x in m and y in m and not P._covered(m, objs, x, y):
                return []
    old = dict(P.READING)
    P.READING.update(scale=None, log=None, known=None, relations=None,
                     pars=list(pg["pars"]))
    try:
        if "run" in prod:
            r = prod["run"](vals)
            return [] if r is None else [r]
        if "options" in prod:
            return [o for o in prod["options"](vals) if prod["check"](vals, o)]
        if rule == "g.mark":
            pts = dict(pts)
            m = P.coords(vals[2:])
            out = []
            for at in _meetings(vals[0], vals[1], m):
                if P.place_of(at, {k: tuple(v["at"]) for k, v in pts.items()}) is not None:
                    continue
                r = {"pt": _fresh(pts, 1), "at": [round(at[0], 12), round(at[1], 12)], "on": [vals[0], vals[1]]}
                if prod["check"](vals, r):
                    out.append(r)
                    pts[r["pt"]] = r
            return out
        if rule in P.WANT:
            n = P.MAKES.get(rule, 1)
            name = _fresh(pts, n)
            if rule in P.MAKES:
                ats, facts = P.WANT[rule](vals, name)
                r = {"points": {k: [round(ats[k][0], 12), round(ats[k][1], 12)] for k in name}, "facts": facts}
            else:
                at, facts = P.WANT[rule](vals, name)
                r = {"pt": name, "at": [round(at[0], 12), round(at[1], 12)], "facts": facts}
            return [r] if prod["check"](vals, r) else []
        return []
    except (AssertionError, ValueError, KeyError, IndexError, TypeError, ZeroDivisionError):
        return []
    finally:
        P.READING.clear()
        P.READING.update(old)
