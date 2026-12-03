"""P step 4, Translate (note 15 §7.18; resolution of problem 38; note 69): part 1, the step types.

Publishes Book I's instrument conventions (§7.18 rule 6, content/euclid-book1/TRANSLATE.md §1) as data
and, for every step type of the problems the game poses (every skill's problems, solved/, the problems
stage), the candidate templates with their evidence e = 1 − s − g at every commit of every stored trace
(rules 7–9). It reads the skill side only through the skill definitions (../skills.json) and the posed
problems, never the bank or the domain (procedure/tasks.md). Under the published laws the able responder always
gives a legal correct response (s = 0); the blind responder is uniform on the distinct responses the
template can produce at that commit (g = a/m). The selection (rule 11) is made by
`procedure/check.py`'s joint rule on the recorded candidates: this file never declares which types are
dragged or typed.

The commit's binding. Note 69 §4 rule 4 counts every legal binding of visible carriers to a type's
ports in m, and rule 2 counts as right every act that equals an enabled step of an alive method: e here
is computed so (tool review 1, F1-F2). The item compiler binds each commit to its trace step's inputs
for now (interfaces/src/engine/compile.ts, "theory/69 §4 not yet compiled"); the evidence at that
binding is recorded beside e as `e_at_binding`, the residual (W9) until the compiler offers every
binding.

Run from content/euclid-book1/procedure: python3 tools/translate.py  (writes translation_types.json; the
pipeline's types stage runs it). `--out PATH` writes elsewhere, for a look before a run.
`--preview FAMILY DIR` writes one family's record to DIR/translation.json (TRANSLATE.md §5), for
`pipeline.py preview`; it makes no certificate.
"""
import collections
import copy
import itertools
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tools"))
from trace import P  # noqa: E402
import relabel as RL  # noqa: E402
import menus as M  # noqa: E402
import bindings as BI  # noqa: E402
sys.path.insert(0, str(HERE.parent.parent.parent / "procedure"))
import construct as C  # noqa: E402

# the skill side's handoff (procedure/definitions.py): the families' declarations, a written anchor's by its step
DEFS = json.loads((HERE.parent / "skills.json").read_text())


def all_families():
    """Every family by id; a written anchor's (one step posed alone) shelf is the whole palette."""
    return {f: {"id": f, **d, **({"palette": {"full": True, "mask": []}} if d.get("kind") == "anchor" else {})}
            for f, d in DEFS["families"].items()}


def posed(families=None):
    """Every problem the game poses, in the bank's format, from solved/ (tools/problems.py): {id:
    <family>@<seed>, family, node, params, givens, traces}, with a renamed problem's renaming (`names`) and a
    step's own goal (`own`)."""
    out = []
    for f in sorted((HERE / "solved").glob("*.json")):
        d = json.loads(f.read_text())
        if families is not None and d["family"] not in families:
            continue
        for s in d["seeds"]:
            out.append({"id": f"{d['family']}@{s['seed']}", "family": d["family"], "node": d["node"],
                        "params": s.get("params") or {}, "givens": s["givens"], "traces": s["traces"],
                        **{k: s[k] for k in ("names", "own") if k in s}})
    return out

# ---------------------------------------------------------------- the instrument (rule 6; TRANSLATE.md §1)
CANVAS = {"width": 1280, "height": 720, "unit": "CSS px", "pointer": "mouse", "figure_region": [640, 640]}
TARGET = 44                     # minimum hit target, CSS px (WCAG 2.2 SC 2.5.5)
REGION = 640                    # the figure's square region, CSS px
STATE_CAP = 10 ** 6             # a bound on the subsets counted for a statement (m is at least this when larger)

TOOLS = ["join", "produce", "circle"]   # the tool tray (TRANSLATE.md §1): one tool-card per gesture of two points

# The published reading of the ordered `ports` pick (note 104 §1; TRANSLATE.md §1): every ordered tuple of
# visible carriers of the ports' sorts, a carrier repeatable anywhere (tools/bindings.py LAWS; decision
# 2026-12-01 "Book I's ports pick is ordered, read as TRANSLATE.md §1's every ordered tuple").
PORTS_LAW = "H*"

# The supposition tray (TRANSLATE.md §1, "The supposition"): one relation-chip per relation a supposition
# of the stored worked solutions makes, read from their `supposed` (main() refuses a tray that differs from
# them, either way), each with the ports its fact's terms are carried on (in productions.py's port tokens)
# and the fact it makes of the carriers picked on them, in order (`supposed_by`). The tray is the step
# type's vocabulary, as a decision's chips are its options.
RELATIONS = {
    ">": {"words": "is greater than", "ports": ["obj:seg", "obj:seg"],
          "makes": "the first straight line is greater than the second"},
    ">R": {"words": "is greater than a right angle", "ports": ["pt", "pt", "pt"],
           "makes": "the angle at the second point, between the first and third, is greater than a right angle"},
    "<R": {"words": "is less than a right angle", "ports": ["pt", "pt", "pt"],
           "makes": "the angle at the second point, between the first and third, is less than a right angle"},
    "=": {"words": "is equal to", "ports": ["obj:seg", "obj:seg"],
          "makes": "the first straight line is equal to the second"},
    "not": {"words": "are not in one straight line", "ports": ["pt", "pt", "pt"],
            "makes": "the three points are not in one straight line"},
    "line": {"words": "are in one straight line", "ports": ["pt", "pt", "pt"],
             "makes": "the three points are in one straight line, the second between the others"},
    "on": {"words": "lies on", "ports": ["pt", "obj:circle"], "makes": "the point lies on the circle"},
    "similar": {"words": "are similar", "ports": ["fact:segment", "fact:segment"],
                "makes": "the two segments of circles are similar"},
}

CONVENTIONS = {
    "carriers": ["point", "line", "circle", "angle-mark", "fact-card", "proposition-card", "tool-card", "option-chip",
                 "relation-chip", "goal-card"],
    "readers": [],
    "media": [],
    "drag_templates": {
        "tool": {"pick": "one tool-card of the tray: join, produce or circle",
                 "drops": "the operand group the player has selected (two points, in order)",
                 "snap": "the group under the pointer at release",
                 "effects": "the tool's gesture on the two points: join them; produce the first through the second; "
                            "describe a circle with the first as centre through the second"},
        "place-on": {"pick": "a point-maker from the tray", "drops": "a place on a drawn line or circle, or a crossing of two",
                     "snap": "the nearest place at the hit target's spacing along the drawn object, a crossing taking precedence",
                     "effects": "a new point at the place, named by the step"},
        "cite": {"pick": "one proposition-card of the palette",
                 "drops": "the operand group the player has selected on the figure and the cards, in the order selected",
                 "snap": "the group under the pointer at release",
                 "effects": "the card's production on the group: its product, or a refusal when the group gives none"},
        "option-drop": {"pick": "the operand group the player has selected", "drops": "one option-chip of the step",
                        "snap": "the chip under the pointer at release", "effects": "the chip's option is the outcome"},
        "state": {"pick": "the fact-cards the player has selected", "drops": "the goal-card",
                  "snap": "the goal-card under the pointer at release", "effects": "the selected facts are stated as the conclusion"},
        "suppose": {"pick": "the operand group the player has selected: the carriers the supposition is about, in order",
                    "drops": "one relation-chip of the supposition tray",
                    "snap": "the chip under the pointer at release",
                    "effects": "the relation's fact of the group (conventions.relations) is supposed, on a fact-card, and the "
                               "argument from it begins in its own figure; a group that does not fit the relation's ports "
                               "supposes nothing"},
    },
    # no field template: every commit is a drag (§7.18 rule 8, amended 2026-12-01)
    "field_templates": {},
    "relations": RELATIONS,
    # each template's pick and drop law as data (note 69 §4 rule 1, §5)
    "law_grammar": {
        "pick.binds": {"ports": "one visible carrier per input port of the step type, of the port's declared sort "
                                "(productions.py ports, construct.fits; a supposition's ports are its relation's, "
                                "conventions.relations), picked as one group",
                       "one": "one visible carrier"},
        "pick.order": {"ordered": "the group is a sequence: a click appends a carrier, a carrier may be in it more than "
                                  "once, and every ordered tuple of visible carriers of the ports' sorts is legal "
                                  "(TRANSLATE.md §1; the reading tools/bindings.py LAWS[PORTS_LAW])"},
        "pick.state": {"any": "any visible carrier", "tray": "the point-maker of the tray (never used up)",
                       "palette": "a proposition-card of the family's palette", "tools": "a tool-card of the tool tray"},
        "drop.on": "the carrier template every drop target is",
        "drop.among": {"vocabulary": "the option-chips of the step (the trace's options)",
                       "places": "the places of the drawn objects at the hit target's spacing, and their crossings",
                       "operands": "the operand group the player selected",
                       "goal": "the goal-card",
                       "relations": "the relation-chips of the supposition tray (conventions.relations)"},
    },
    "laws": {
        "tool": {"pick": {"binds": "one", "state": "tools"}, "drop": {"on": "operands", "among": "operands"}},
        "place-on": {"pick": {"binds": "one", "state": "tray"}, "drop": {"on": "line", "among": "places"}},
        "cite": {"pick": {"binds": "one", "state": "palette"}, "drop": {"on": "operands", "among": "operands"}},
        "option-drop": {"pick": {"binds": "ports", "order": "ordered", "state": "any"}, "drop": {"on": "option-chip", "among": "vocabulary"}},
        "state": {"pick": {"binds": "ports", "order": "ordered", "state": "any"}, "drop": {"on": "goal-card", "among": "goal"}},
        "suppose": {"pick": {"binds": "ports", "order": "ordered", "state": "any"}, "drop": {"on": "relation-chip", "among": "relations"}},
    },
    "canvas": {**CANVAS, "min_target": TARGET},
    "error_model": "any legal response of the template: any tool on any two points, any place, any card on any operand group, "
                   "any option, any set of fact-cards, any relation-chip on any operand group",
    "able_law": "always a legal correct response",
    "blind_law": "uniform on the distinct responses the template can produce at the commit over every legal binding of the "
                 "visible carriers (note 69 §4 rules 1, 4), one target per response",
    "right_acts": "every act equal to an enabled step of an alive method (note 69 §4 rule 2), counted with every ordering of "
                  "its inputs within their sorts that the production treats alike (an upper bound, so e is not overstated)",
    "residual": "the item compiler binds each commit to its trace step's inputs for now: e at that binding is each cite type's "
                "e_at_binding (note 69 §5); a supposition's e_at_binding is at the carriers of its fact's terms",
    "bounds": {},
    "faces": json.loads((HERE / "faces.json").read_text())["cards"],
}

GESTURE_TEMPLATE = {"join": "tool", "produce": "tool", "circle": "tool",
                    "point": "place-on", "mark": "place-on", "state": "state"}


# ---------------------------------------------------------------- the commits of the posed problems
def drawn(v):
    """A drawn object's ends as point names: (kind, names) for a segment, ray or circle."""
    if not isinstance(v, dict) or v.get("facts") is not None:
        return None
    for k in ("seg", "ray", "circle"):
        if k in v:
            names = v[k]
            return (k, list(names) if isinstance(names, str) else list(names))
    return None


def sig_of(st, vals):
    """A step as an act: its type, its inputs' values and its result (note 69 §4 rule 2 compares acts so)."""
    rule = "suppose" if st.get("kind") == "suppose" else st["rule"]
    return (rule, json.dumps(vals, sort_keys=True), json.dumps(st["result"], sort_keys=True))


def scopes_of(flat):
    """Each scope's steps in order, with each step's act and the indices of the steps it waits on (its step
    inputs and its `after`), within its scope."""
    out = collections.defaultdict(list)
    for st, vals, scope in flat:
        out[scope].append((st, vals))
    rows = {}
    for scope, xs in out.items():
        idx = {st["id"]: k for k, (st, _) in enumerate(xs)}
        rows[scope] = []
        for st, vals in xs:
            deps = {idx[r.split(":", 1)[1].split("#")[0]] for r in list(st["inputs"]) + list(st.get("after") or [])
                    if str(r).startswith("step:") and r.split(":", 1)[1].split("#")[0] in idx}
            rows[scope].append((st, vals, sig_of(st, vals), deps))
    return rows


def enabled_acts(methods, done):
    """The acts enabled after the acts `done` (a set), over every method still alive: a method is alive when
    every done act is one of its steps; a step is enabled when it is not done and every step it waits on is."""
    out = {}
    for rows in methods:
        sigs = {r[2] for r in rows}
        if not done <= sigs:
            continue
        for st, vals, sg, deps in rows:
            if sg not in done and all(rows[d][2] in done for d in deps):
                out[sg] = (st, vals)
    return out


PAD = 0.25                     # the frame's margin, a fraction of the visible points' larger extent (TRANSLATE.md §1)


def frame_of(pts):
    """The frame at a commit (tool review 2, R2-1): the box of the points visible at the commit, widened on
    each side by PAD of its larger extent. It reads only what the player sees, never a trace's later points;
    no point visible, or all at one spot: the unit square about them."""
    if not pts:
        return (-0.5, -0.5, 0.5, 0.5)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    w = max(max(xs) - min(xs), max(ys) - min(ys))
    if w < 1e-9:
        return (xs[0] - 0.5, ys[0] - 0.5, xs[0] + 0.5, ys[0] + 0.5)
    return (min(xs) - PAD * w, min(ys) - PAD * w, max(xs) + PAD * w, max(ys) + PAD * w)


def in_frame(p, frame, tol=1e-9):
    x0, y0, x1, y1 = frame
    return x0 - tol <= p[0] <= x1 + tol and y0 - tol <= p[1] <= y1 + tol


def contexts(problems, fams):
    """Every commit of every stored trace: (step, ctx). ctx has the step's input values, the points,
    drawn objects and facts visible before it in its scope, the family's palette, the figure's frame and
    the other acts enabled at the commit (note 69 §4 rule 2)."""
    occ = collections.defaultdict(list)
    for q in problems:
        fam = fams[q["family"]]
        if q.get("names"):      # a stored problem posed with its points renamed (tools/relabel.py)
            fam = RL.rename_family(fam, q["names"])
        if q.get("own"):        # a written anchor's other problem, with its own goal (tools/instances.py anchor)
            fam = {**fam, **q["own"]}
        palette = M.palette_of(fam)
        flats = [list(M.walk(t["steps"], q["givens"])) for t in q["traces"]]
        shown = BI.displays(q)
        top = [scopes_of(f).get(0, []) for f in flats]
        for ti, flat in enumerate(flats):
            sc = scopes_of(flat)
            pos = {(scope, st["id"]): k for scope, rows in sc.items() for k, (st, _, _, _) in enumerate(rows)}
            acc = {}
            old = dict(P.READING)
            try:
                P.READING.update(scale=P.figure_scale(q["givens"]), log=None, known=None,
                                 relations=P.relations_at(q["givens"], fam))
                m = {k: tuple(v["at"]) for k, v in q["givens"].items() if P.is_point(v)}
                lines = P.given_lines(q["givens"])
                pars = [x for v in q["givens"].values() for x in P.pars_of(v)]
                for n, (st, vals, scope) in enumerate(flat):
                    a = acc.get(scope)
                    if a is None:
                        a = acc[scope] = {"pt": {}, "obj": [], "fact": []}
                        src = q["givens"].items() if scope == 0 else list(M.CTX[scope][0].items()) + [(None, v) for v in M.CTX[scope][1]]
                        for _, v in src:
                            add(a, v)
                    k = pos[(scope, st["id"])]
                    rows = sc[scope]
                    done = {r[2] for r in rows[:k]}
                    # at the top, every method of the problem is a candidate; in a supposition's scope, its argument
                    en = enabled_acts(top if scope == 0 else [rows], done)
                    en.pop(rows[k][2], None)
                    ctx = {"problem": q["id"], "trace": ti, "scope": scope, "at": M.PATH[id(st)], "vals": vals, "palette": palette,
                           "pts": dict(a["pt"]), "objs": list(a["obj"]), "facts": list(a["fact"]),
                           "carriers": [BI.sorted_(v) for _, v in shown[ti][n][2]],
                           "shown": [v for _, v in shown[ti][n][2]],
                           "frame": frame_of([tuple(p["at"]) for p in a["pt"].values()]),
                           "known": (dict(m), copy.deepcopy(lines)) if scope == 0 else None, "pars": list(pars),
                           "enabled": list(en.values())}
                    rule = "suppose" if st.get("kind") == "suppose" else st["rule"]
                    occ[rule].append((st, ctx))
                    r = st["result"]
                    if scope == 0 and st.get("kind") != "suppose":
                        if P.is_point(r):
                            m[r["pt"]] = tuple(r["at"])
                        if isinstance(r, dict) and isinstance(r.get("points"), dict):
                            m.update({k: tuple(at) for k, at in r["points"].items()})
                        pars += P.pars_of(r)
                        for L in P.step_lines(st["rule"], [x for x in (vals or []) if x is not None], r):
                            P.add_line(lines, L)
                    add(a, r)
            finally:
                P.READING.update(old)
    return occ


def add(a, v):
    t = M.value_type(v)
    if t == "pt":
        a["pt"][v["pt"]] = {k: v[k] for k in ("pt", "at")}
    # a construction that makes several points (I.42, I.44-I.46: {"points": {name: at}, "facts": ...})
    if isinstance(v, dict) and isinstance(v.get("points"), dict):
        for k, at in v["points"].items():
            a["pt"][k] = {"pt": k, "at": list(at)}
    if drawn(v) and v not in a["obj"]:
        a["obj"].append(v)
    a["fact"].extend(f for f in P.facts_of(v) if f not in a["fact"])


# ---------------------------------------------------------------- m and a per template
def same(x, y):
    return json.dumps(x, sort_keys=True) == json.dumps(y, sort_keys=True)


PERM_CAP = 50_000               # orderings of a step's inputs run for a (beyond it, counted without running: an upper bound)


def classes(vals):
    """The input positions grouped by carrier sort: a binding fills a port only with its sort, so only
    orderings within a sort can fit."""
    g = collections.defaultdict(list)
    for i, v in enumerate(vals):
        g[M.value_type(v) or "other"].append(i)
    return list(g.values())


def count_orderings(vals):
    """The distinct orderings of the inputs within their sorts."""
    n = 1
    for idx in classes(vals):
        reps = collections.Counter(json.dumps(vals[i], sort_keys=True) for i in idx)
        k = math.factorial(len(idx))
        for c in reps.values():
            k //= math.factorial(c)
        n *= k
    return n


def orderings(vals):
    """Every distinct ordering of the inputs within their sorts, or None past PERM_CAP."""
    if count_orderings(vals) > PERM_CAP:
        return None
    cls = classes(vals)
    out = set()
    for perms in itertools.product(*(set(itertools.permutations(idx)) for idx in cls)):
        pos = list(range(len(vals)))
        for idx, pm in zip(cls, perms):
            for i, j in zip(idx, pm):
                pos[i] = j
        out.add(tuple(json.dumps(vals[j], sort_keys=True) for j in pos))
    return out


def legal_bindings(rule, ctx):
    """The legal bindings of the display's carriers to the ports of `rule` (note 69 §4 rules 1 and 4):
    the published reading's legal groups (PORTS_LAW; TRANSLATE.md §1, every ordered tuple of visible
    carriers of the ports' sorts, a carrier appended any number of times), each counted once, over the
    display the compiler lays at the commit (tools/bindings.py displays, count)."""
    return BI.count(rule, ctx["carriers"], law=PORTS_LAW)


def gives(rs, result):
    """Does one of a production's results equal the step's result? A constructed point is the same point
    when it is at the same place with the same facts read off its name."""
    for r in rs:
        if same(r, result):
            return True
        if P.is_point(r) and P.is_point(result):
            if all(abs(x - y) < 1e-6 for x, y in zip(r["at"], result["at"])):
                return True
    return False


def run_card(card, vals, ctx):
    old = dict(P.READING)
    try:
        P.READING.update(known=ctx["known"], pars=list(ctx["pars"]), log=None)
        return M.try_rule(card, copy.deepcopy(vals), ctx["pts"])
    except (AssertionError, M.Unsearchable):
        return []
    except Exception:
        return []
    finally:
        P.READING.update(old)


def cite_counts(st, ctx):
    """cite (note 69 §4 rules 1, 2, 4). m: every card of the palette on every legal binding of the visible
    carriers to its ports. a: the acts that make the trace's step, its card on its inputs, counted with
    every ordering of the same inputs and every card that gives the same result on them (an upper bound
    on rule 2's correct acts, so e is not overstated). Also the counts at the step's own binding (the
    compiler's present, trace-restricted offers): the cards whose ports the inputs fit, and those that
    give the result."""
    vals = ctx["vals"]
    cards = sorted(set(ctx["palette"]) | {st["rule"]})
    m = sum(legal_bindings(c, ctx) for c in cards)
    orders = orderings(vals)
    a = 0
    m0 = a0 = 0
    own = tuple(json.dumps(v, sort_keys=True) for v in vals)
    # each ordering decoded once, not once per card
    decoded = [(o, [json.loads(x) for x in o]) for o in orders] if orders is not None else None
    # construct.fits reads each input only through its sorts and refinements (construct.sorts_of), so
    # its verdict is a function of the card and the inputs' sort profiles: decided once per profile
    prof = {}
    for v in vals:
        prof.setdefault(json.dumps(v, sort_keys=True), json.dumps(C.sorts_of(P, v)))
    fit = {}

    def fits(c, o, vs):
        k = (c, tuple(prof[x] for x in o))
        if k not in fit:
            fit[k] = C.fits(P, c, vs)
        return fit[k]

    groups = {}                  # the orderings by their sort profile
    for o, vs in decoded or ():
        groups.setdefault(tuple(prof[x] for x in o), []).append((o, vs))
    for c in cards:
        if fits(c, own, vals):
            m0 += 1
            if c == st["rule"] or gives(run_card(c, vals, ctx), st["result"]):
                a0 += 1
        if decoded is None:
            a += count_orderings(vals) if fits(c, own, vals) else 0
            continue
        for g in groups.values():
            if not fits(c, g[0][0], g[0][1]):
                continue
            for o, vs in g:
                if (c == st["rule"] and o == own) or gives(run_card(c, vs, ctx), st["result"]):
                    a += 1
    return max(m, 1), max(a, 1), (m0, a0)


def bindings(st, ctx):
    """The legal bindings of the visible carriers to the step type's own ports, recorded beside m."""
    if st.get("rule") not in P.PRODUCTIONS:
        return None
    return legal_bindings(st["rule"], ctx)


def scale_of(ctx):
    """CSS px per unit: the commit's frame (its margin included) fitted into the square region."""
    x0, y0, x1, y1 = ctx["frame"]
    return REGION / max(x1 - x0, y1 - y0, 1e-9)


def objects(ctx):
    pts = {k: tuple(p["at"]) for k, p in ctx["pts"].items()}
    out = []
    for o in ctx["objs"]:
        kind, names = drawn(o)
        if all(n in pts for n in names):
            out.append((kind, pts[names[0]], pts[names[-1]]))
    return out


def places(ctx):
    """The places of place-on (TRANSLATE.md §1): along every drawn object at the hit target's spacing, a ray
    to the edge of the commit's frame, and every crossing of two drawn objects (straight or circular); only
    places inside the frame (tool review 2, R2-1). Each place is (x, y) in the figure's units."""
    s = scale_of(ctx)
    x0, y0, x1, y1 = ctx["frame"]
    pad = 0.0
    step = TARGET / s
    out = []
    for kind, p0, p1 in objects(ctx):
        if kind == "circle":
            r = math.dist(p0, p1)
            k = max(3, int(2 * math.pi * r / step))
            out += [(p0[0] + r * math.cos(2 * math.pi * i / k), p0[1] + r * math.sin(2 * math.pi * i / k)) for i in range(k)]
            continue
        L = math.dist(p0, p1)
        if L == 0:
            continue
        ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
        reach = L
        if kind == "ray":            # to the edge of the frame
            ts = []
            for c, u, lo, hi in ((p0[0], ux, x0 - pad, x1 + pad), (p0[1], uy, y0 - pad, y1 + pad)):
                if abs(u) > 1e-12:
                    ts.append(max((lo - c) / u, (hi - c) / u))
            reach = max(L, min(ts) if ts else L)
        n = int(reach / step)
        out += [(p0[0] + ux * i * step, p0[1] + uy * i * step) for i in range(n + 1)]
    # one response per place: a crossing that falls on a sampled place is that place
    seen, uniq = set(), []
    for p in out + crossings(ctx):
        k = (round(p[0], 9), round(p[1], 9))
        if k not in seen and in_frame(p, ctx["frame"]):
            seen.add(k)
            uniq.append(p)
    return uniq


def on_object(p, kind, a, b, tol=1e-7):
    if kind == "circle":
        return abs(math.dist(p, a) - math.dist(a, b)) <= tol * max(1.0, math.dist(a, b))
    L = math.dist(a, b)
    if L == 0:
        return False
    t = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / L ** 2
    off = abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) / L
    return off <= tol and t >= -tol and (kind != "seg" or t <= 1 + tol)


def _line_circle(a, b, c, r):
    dx, dy = b[0] - a[0], b[1] - a[1]
    fx, fy = a[0] - c[0], a[1] - c[1]
    A, B, Cc = dx * dx + dy * dy, 2 * (fx * dx + fy * dy), fx * fx + fy * fy - r * r
    disc = B * B - 4 * A * Cc
    if A == 0 or disc < 0:
        return []
    return [(a[0] + t * dx, a[1] + t * dy) for t in {(-B - math.sqrt(disc)) / (2 * A), (-B + math.sqrt(disc)) / (2 * A)}]


def _circle_circle(c1, r1, c2, r2):
    d = math.dist(c1, c2)
    if d == 0 or d > r1 + r2 or d < abs(r1 - r2):
        return []
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(0.0, r1 * r1 - a * a))
    mx, my = c1[0] + a * (c2[0] - c1[0]) / d, c1[1] + a * (c2[1] - c1[1]) / d
    return [(mx + h * (c2[1] - c1[1]) / d, my - h * (c2[0] - c1[0]) / d), (mx - h * (c2[1] - c1[1]) / d, my + h * (c2[0] - c1[0]) / d)]


def crossings(ctx):
    """Every crossing of two drawn objects within their extents: two straight ones, a straight one and a
    circle, two circles (tool review 1, F3)."""
    out = []
    for (k1, a, b), (k2, c, d) in itertools.combinations(objects(ctx), 2):
        if k1 == "circle" and k2 == "circle":
            cand = _circle_circle(a, math.dist(a, b), c, math.dist(c, d))
        elif k1 == "circle" or k2 == "circle":
            (kc, cc, cp), (kl, la, lb) = ((k1, a, b), (k2, c, d)) if k1 == "circle" else ((k2, c, d), (k1, a, b))
            cand = _line_circle(la, lb, cc, math.dist(cc, cp))
        else:
            den = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
            if abs(den) < 1e-12:
                continue
            t = ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0])) / den
            cand = [(a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))]
        out += [p for p in cand if on_object(p, k1, a, b, 1e-6) and on_object(p, k2, c, d, 1e-6)]
    return out


def object_of(o, pts):
    kind, names = drawn(o)
    return (kind, pts[names[0]], pts[names[-1]]) if all(n in pts for n in names) else None


def right_places(st, ctx, ps):
    """The places that make the step, by its production's check: a point on every object the result is
    on (a crossing, or a point taken on an object); a point taken anywhere (no object): every place."""
    r = st["result"]
    if not P.is_point(r):
        return []
    pts = {k: tuple(p["at"]) for k, p in ctx["pts"].items()}
    on = [object_of(o, pts) for o in r.get("on") or []]
    if None in on:
        return []
    if not on:
        # a point placed by its inputs off every object: the place within half the hit target of the
        # trace's (a point taken anywhere is ineligible, counts(): theory review 2 of note 91, R2-1)
        s = scale_of(ctx)
        return [p for p in ps if math.dist(p, tuple(r["at"])) * s <= TARGET / 2]
    return [p for p in ps if all(on_object(p, *o, tol=1e-6) for o in on)]


def place_counts(st, ctx):
    """place-on: m the places, a the places that make the step or another enabled point (note 69 §4 rule 2);
    None where no place makes the step (rule 9's coverage)."""
    ps = places(ctx)
    own = right_places(st, ctx, ps)
    if not ps or not own:
        return None
    right = {(round(x, 9), round(y, 9)) for x, y in own}
    for o, _ in ctx["enabled"]:
        if template_of(o) == "place-on":
            right |= {(round(x, 9), round(y, 9)) for x, y in right_places(o, ctx, ps)}
    return len(ps), len(right)


def template_of(st):
    if st.get("kind") == "decision":
        return "option-drop"
    if st.get("kind") == "suppose":
        return "suppose"
    g = P.PRODUCTIONS[st["rule"]].get("gesture")
    return GESTURE_TEMPLATE[g] if g else "cite"


def others(ctx, tpl, acts):
    """The right acts of the other enabled steps that use the template `tpl`: acts(step, vals) each."""
    return sum(acts(o, v) for o, v in ctx["enabled"] if template_of(o) == tpl)


def chip_of(sup):
    """The relation-chip that supposes the fact `sup` (RELATIONS): its relation, except that an angle compared
    with a right angle has a chip of its own each way."""
    if sup[0] == ">" and ["R"] in (sup[1], sup[2]):
        return ">R" if sup[2] == ["R"] else "<R"
    return sup[0]


def supposed_by(rel, vals):
    """The fact the relation-chip `rel` makes of the carriers picked on its ports, in order (conventions.relations),
    in the form the productions write it; None where the group does not fit the relation's ports (the drop
    supposes nothing: a wrong act, never a refused one)."""
    toks = [C.parse_token(t) for t in RELATIONS[rel]["ports"]]
    if len(vals) != len(toks) or not all(BI._fits(tk, BI.sorted_(v)) for tk, v in zip(toks, vals)):
        return None
    if rel == ">":
        return P.gt(["s:" + "".join(sorted(vals[0]["seg"]))], ["s:" + "".join(sorted(vals[1]["seg"]))])
    if rel in (">R", "<R"):
        if len({v["pt"] for v in vals}) < 3:
            return None
        a = P.ang(*(v["pt"] for v in vals))
        return P.gt([a], ["R"]) if rel == ">R" else P.gt(["R"], [a])
    if rel == "=":
        return P.eq(["s:" + "".join(sorted(vals[0]["seg"]))], ["s:" + "".join(sorted(vals[1]["seg"]))])
    if rel == "line":
        return P.norm(["line", "".join(v["pt"] for v in vals)])
    if rel == "not":
        return ["not", P.norm(["line", "".join(v["pt"] for v in vals)])]
    if rel == "on":
        return ["on", vals[0]["pt"], P.circ(vals[1])]
    if rel == "similar":
        return ["similar", *sorted([P.one_fact(v)[1:] for v in vals])]
    raise SystemExit(f"translate: the supposition tray has no reading for the relation {rel!r} (TRANSLATE.md §1)")


def suppose_acts(ctx):
    """Every act of the suppose template at the commit (note 69 §4 rules 1, 4): each relation-chip of the tray
    with every legal ordered binding of the display's carriers to its ports (the reading PORTS_LAW: every
    ordered tuple of carriers of the ports' sorts, a carrier repeatable), and the fact each supposes."""
    vals, sorts = ctx["shown"], ctx["carriers"]
    for rel, spec in RELATIONS.items():
        toks = [C.parse_token(t) for t in spec["ports"]]
        fit = [[i for i, x in enumerate(sorts) if BI._fits(tk, x)] for tk in toks]
        for idx in itertools.product(*fit):
            yield rel, idx, supposed_by(rel, [vals[i] for i in idx])


def suppose_counts(st, ctx):
    """suppose: m every act (every relation-chip on every legal binding), a the acts whose supposed fact is the
    step's or another enabled supposition's (note 69 §4 rule 2); ineligible where no act supposes the step's
    fact (rule 9's coverage). Also, at the step's own binding (the carriers of its fact's terms), the chips
    that fit it and those that make the fact, as e_at_binding."""
    key = lambda f: json.dumps(f, sort_keys=True)
    own = key(P.norm(st["supposed"]))
    right = {own} | {key(P.norm(o["supposed"])) for o, _ in ctx["enabled"] if template_of(o) == "suppose"}
    m = a = 0
    hit = None
    for rel, idx, f in suppose_acts(ctx):
        m += 1
        if f is not None and key(f) in right:
            a += 1
            if key(f) == own and hit is None:
                hit = idx
    if hit is None:
        return ("suppose", "drag", None, "no relation-chip on any group of the display's carriers makes what is "
                                         "supposed (rule 9's coverage)")
    vals = [ctx["shown"][i] for i in hit]
    made = [supposed_by(r, vals) for r in RELATIONS]
    ctx["at_binding"] = (sum(1 for f in made if f is not None), sum(1 for f in made if f is not None and key(f) == own))
    return ("suppose", "drag", m, a)


def counts(rule, st, ctx):
    """(template, mode, m, a) candidates at one commit, or (template, mode, None, reason) where ineligible."""
    one = lambda o, v: 1
    if st.get("kind") == "decision":
        # every legal binding of the visible carriers to the decision's ports, with each option; another
        # enabled decision of the same type is a right act in that space (its binding, its outcome)
        n = len(st.get("options") or [])
        b = max(1, legal_bindings(rule, ctx))
        a = 1 + sum(1 for o, _ in ctx["enabled"] if o.get("kind") == "decision" and o["rule"] == rule)
        if b == 1 and a >= n:
            # one binding, every option enters an alive method: a free commit, not a required one (note 91 §5)
            return [("option-drop", "drag", "free", None)]
        return [("option-drop", "drag", n * b, a)]
    if rule == "suppose":
        # what is supposed is not the contrary of a card (one card can be supposed two different ways,
        # tool review 1, F4): the player picks the carriers the supposition is about and drops them on a
        # relation-chip (TRANSLATE.md §1, "The supposition")
        return [suppose_counts(st, ctx)]
    prod = P.PRODUCTIONS[rule]
    g = prod.get("gesture")
    if g:
        t = GESTURE_TEMPLATE[g]
        n = len(ctx["pts"])
        if t == "tool":
            pair = lambda o, v: 2 if o["rule"] == "g.join" else 1
            return [(t, "drag", len(TOOLS) * n * (n - 1), pair(st, None) + others(ctx, t, pair))]
        if t == "state":
            k = len(ctx["facts"])
            return [(t, "drag", min(STATE_CAP, 2 ** k - 1), 1 + others(ctx, t, one))]
        r = st["result"]
        if t == "place-on" and P.is_point(r) and not r.get("on") and not st["inputs"]:
            return [(t, "drag", None, "a point taken anywhere: its production accepts every place, but only the "
                                      "trace's place continues a stored method, so acceptance and the production "
                                      "disagree (rule 7(b)); an obstruction under note 69 §5 until the production "
                                      "evaluator exists (theory review 2 of note 91, R2-1)")]
        pc = place_counts(st, ctx)
        return [(t, "drag", pc[0], pc[1]) if pc else (t, "drag", None, "no place the template offers makes the step, "
                                                                      "within the commit's frame (rule 9's coverage; tool "
                                                                      "review 1, F3; tool review 2, R2-1)")]
    m, a, at = cite_counts(st, ctx)
    ctx["at_binding"] = at
    a += others(ctx, "cite", lambda o, v: count_orderings(v))
    return [("cite", "drag", m, a)]


def evidence(ms):
    return min((1 - a / m) if m else 0.0 for m, a in ms) if ms else 1.0


def main():
    occ = contexts(posed(), all_families())
    tray(occ)
    global OCC
    OCC = occ
    # the step types are independent: counted in parallel (an automated run under about 15 minutes)
    import multiprocessing
    with multiprocessing.get_context("fork").Pool() as pool:
        types = dict(zip(sorted(occ), pool.map(type_of, sorted(occ), chunksize=1)))
    write(types, occ)


OCC = {}


def tray(occ):
    """The supposition tray is exactly the relations the posed problems' worked solutions suppose (RELATIONS):
    refuses a supposition of a relation the tray has no chip for; a chip no posed problem supposes yet is
    reported, since the skills' problems are written a skill at a time."""
    used = {chip_of(st["supposed"]) for st, _ in occ.get("suppose", [])}
    if used - set(RELATIONS):
        raise SystemExit(f"translate: the supposition tray {sorted(RELATIONS)} has no chip for the relations "
                         f"{sorted(used - set(RELATIONS))} the posed problems suppose (TRANSLATE.md §1, \"The supposition\")")
    if set(RELATIONS) - used:
        print(f"translate: no posed problem supposes {sorted(set(RELATIONS) - used)} yet")


def type_of(rule):
    """One step type's candidate rows over every commit of it in the posed problems."""
    occ = OCC
    rows = collections.OrderedDict()
    binds = []
    for st, ctx in occ[rule]:
        for tpl, mode, m, a in counts(rule, st, ctx):
            row = rows.setdefault(tpl, {"mode": mode, "template": tpl, "ms": [], "ineligible": None, "at": []})
            if m == "free":
                row.setdefault("free_at", []).append(f"{ctx['problem']}:{ctx['trace']}:{ctx['at']}")
                continue
            if m is None:
                row["ineligible"] = a
                row.setdefault("inel_at", []).append(f"{ctx['problem']}:{ctx['trace']}:{ctx['at']}")
            else:
                row["ms"].append((m, a))
                if tpl in ("cite", "suppose"):
                    row.setdefault("ms0", []).append(ctx["at_binding"])
                row["at"].append(f"{ctx['problem']}:{ctx['trace']}:{ctx['at']}")
        b = bindings(st, ctx)
        if b is not None:
            binds.append(b)
    out = []
    for row in rows.values():
        if row["ineligible"]:
            out.append({"mode": row["mode"], "template": row["template"], "e": 0, "ineligible": row["ineligible"],
                        "carrier": carrier(rule, row["template"]),
                        # every site where the template is ineligible, and how many commits the type has
                        # (rule 14; theory review 3 of note 91)
                        "ineligible_at": row["inel_at"], "contexts": len(occ[rule])})
            continue
        e = evidence(row["ms"])
        r = {"mode": row["mode"], "template": row["template"], "e": round(e, 6), "carrier": carrier(rule, row["template"]),
             "contexts": len(row["ms"])}
        if row["ms"]:
            r.update(least_m=min(m for m, _ in row["ms"]), most_a=max(a for _, a in row["ms"]))
        if row.get("free_at"):
            # free commits (note 91 §5 rule 1): recorded beside e, which is taken over the required ones;
            # with none required, e is null (construct.select, check.py). Free at the posed problems here;
            # the record stage certifies freeness over Θ (rule 5)
            r["free_commits"] = row["free_at"]
            if not row["ms"]:
                r["e"] = None
        if binds:
            r["bindings"] = [min(binds), max(binds)]
        if row.get("ms0"):
            # the residual (note 69 §5): e where every commit is bound to its trace step's inputs
            r["e_at_binding"] = round(evidence(row["ms0"]), 6)
        if e <= 0:
            r["zero_at"] = [row["at"][i] for i, (m, a) in enumerate(row["ms"]) if not m or 1 - a / m <= 0]
        out.append(r)
    return out


def write(types, occ):
    rec = {"about": "Book I's step types: candidate templates and their evidence e = 1 - a/m at every commit of the posed problems "
                    "(note 15 §7.18 rules 6-9; content/euclid-book1/TRANSLATE.md). Written by tools/translate.py; the "
                    "selection (rule 11) is made by procedure/check.py on these candidates.",
           "conventions": CONVENTIONS, "types": types}
    out = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else HERE / "translation_types.json"
    out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    zero = [r for r, cs in types.items() if not any((c.get("e") or 0) > 0 or (c.get("e") is None and c.get("free_commits"))
                                                    for c in cs)]
    print(f"translate: {len(types)} step types, {sum(len(v) for v in occ.values())} commits; "
          f"{len(zero)} with no candidate of e > 0{': ' + ', '.join(zero) if zero else ''}")


# ---------------------------------------------------------------- one family's record, for a look (preview)
LAYOUT = {"id": "figure",
          "layout": "the figure in the square region at its declared scale, its named points labelled and its drawn lines and "
                    "circles drawn; each given fact on a fact-card; the family's palette as proposition-cards by name; the goal "
                    "as one goal-card; an empty, unlabelled place for each product"}


def carrier(rule, tpl):
    """The response carrier a candidate adds (note 81 rule 7; construct._carriers): the palette is one shelf
    every cite shares; a decision's chips are its own option set; a drop on the figure's own points and
    places, or on the goal-card, adds none."""
    return {"cite": "palette", "option-drop": f"options:{rule}", "tool": "tools", "suppose": "relations"}.get(tpl)


def type_rows(occ):
    """Each step type's candidate rows (as written to translation_types.json) and, per commit, the
    template's responses: {rule: rows}, {(problem, trace, step id, template): (listed, size, right)}."""
    types, commits = {}, {}
    for rule in sorted(occ):
        rows = collections.OrderedDict()
        for st, ctx in occ[rule]:
            for tpl, mode, m, a in counts(rule, st, ctx):
                row = rows.setdefault(tpl, {"mode": mode, "template": tpl, "ms": [], "ineligible": None})
                if m == "free":
                    # still offered and committed, unscored (note 91 §5 rule 2)
                    row.setdefault("free_at", []).append(f"{ctx['problem']}:{ctx['trace']}:{ctx['at']}")
                    commits[(ctx["problem"], ctx["trace"], ctx["at"], tpl)] = responses(tpl, rule, st, ctx, len(st.get("options") or []))
                    continue
                if m is None:
                    row["ineligible"] = a
                    continue
                row["ms"].append((m, a))
                commits[(ctx["problem"], ctx["trace"], ctx["at"], tpl)] = responses(tpl, rule, st, ctx, m)
        types[rule] = [{"mode": r["mode"], "template": r["template"], "e": 0, "ineligible": r["ineligible"], "carrier": carrier(rule, r["template"])}
                       if r["ineligible"] else {"mode": r["mode"], "template": r["template"], "e": round(evidence(r["ms"]), 6),
                                                "carrier": carrier(rule, r["template"]),
                                                **({"free_commits": r["free_at"]} if r.get("free_at") else {})}
                       for r in rows.values()]
        for c in types[rule]:
            if c.get("free_commits") and not any(1 for r in rows.values() if r["template"] == c["template"] and r["ms"]):
                c["e"] = None
    return types, commits


def book_order(card):
    """The shelf in Book I's order: the propositions by number, then the constructions cited as tools, the
    common notions, the definitions, the readings of the figure and the lemmas (the look of 2026-11-29: a
    shelf sorted by name put I.4 after I.39)."""
    import re
    groups = ["I.", "c.", "ax.", "def.", "fig.", "lem."]
    g = next((i for i, x in enumerate(groups) if card.startswith(x)), len(groups))
    nums = [int(n) for n in re.findall(r"\d+", card)]
    return (g, nums, card)


def responses(tpl, rule, st, ctx, m):
    """The responses an item lists at a commit (TRANSLATE.md §5): (listed, size, right). `right` is the
    listed response whose product is the step's result."""
    j = lambda v: json.dumps(v, ensure_ascii=False)
    if tpl == "option-drop":
        return [j(o) for o in st["options"]], m, j(st["result"])
    if tpl == "cite":
        # the item's response is a card dropped on the operands the player grouped: the palette is the
        # whole language (m, over every binding, is the types stage's evidence count, not the item's)
        cards = sorted(set(ctx["palette"]) | {rule}, key=book_order)
        return cards, len(cards), rule
    if tpl == "tool":
        names = sorted(ctx["pts"])
        ins = [v["pt"] for v in ctx["vals"] if P.is_point(v)]
        tool = P.PRODUCTIONS[rule]["gesture"]
        listed = [f"{g}:{x}>{y}" for g in TOOLS for x in names for y in names if x != y]
        return listed, m, f"{tool}:{ins[0]}>{ins[1]}"
    if tpl == "place-on":
        ps = places(ctx)
        own = right_places(st, ctx, ps)
        k = min(range(len(own)), key=lambda i: math.dist(own[i], tuple(st["result"]["at"])))
        fmt = lambda p: j([round(p[0], 4), round(p[1], 4)])
        return [fmt(p) for p in ps], m, fmt(own[k])
    if tpl == "state":
        right = P.facts_of(st["result"])
        other = next(([f] for f in ctx["facts"] if [f] != right), None)
        return [j(right)] + ([j(other)] if other else []), m, j(right)
    if tpl == "suppose":
        # the item's response is a relation-chip dropped on the group the player picked: the tray is the whole
        # language (m, over every binding, is the types stage's evidence count, as for cite)
        return list(RELATIONS), len(RELATIONS), chip_of(st["supposed"])
    raise SystemExit(f"translate: no responses for template {tpl}")


def preview(fid, out):
    """One family's record from the current inputs (decision "A family's items can be previewed without a
    pipeline run"), written to OUT/translation.json; run by `pipeline.py preview` in a scratch copy, so
    nothing reaches the repository or the ledger. Its support is the family's posed problems: no
    certificate is made (TRANSLATE.md §4)."""
    fams = all_families()
    if fid not in fams:
        raise SystemExit(f"preview: no family {fid}")
    problems = posed({fid})
    occ = contexts(problems, fams)
    rows, commits = type_rows(occ)
    rules = sorted(occ)
    best = C.joint_best(rows, {fid: [{"id": "figure"}]}, rules, [fid])
    if not best or best == "too many":
        raise SystemExit(f"preview: no feasible build for {fid} ({best}): {json.dumps(rows)[:400]}")
    _, tys, _ = best
    rec = {"conventions": CONVENTIONS, "media": [],
           "types": {r: {"mode": c["mode"], "template": c["template"], "min_evidence": c["e"]} for r, c in sorted(tys.items())},
           "families": {fid: {**LAYOUT, "layout_id": LAYOUT["id"], "success": "every step of one stored method committed",
                              "support": {"status": "preview", "covers": "the family's posed problems only; no certificate"}}},
           "candidates": {"types": rows, "layouts": {fid: [{"id": "figure"}]}},
           "columns": {},
           "commits": {}}
    for (q, t, sid, tpl), (listed, size, right) in sorted(commits.items(), key=lambda kv: [str(x) for x in kv[0]]):
        rule = next(r for r in rules for st, c in occ[r] if c["problem"] == q and c["trace"] == t and c["at"] == sid)
        if tys[rule]["template"] != tpl:
            continue
        rec["commits"].setdefault(q, {}).setdefault(str(t), {})[sid] = {"listed": listed, "size": size, "right": right}
    o = pathlib.Path(out)
    o.mkdir(parents=True, exist_ok=True)
    (o / "translation.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print(f"preview {fid}: {len(problems)} problems, {len(rec['types'])} step types, "
          f"{sum(len(s) for q in rec['commits'].values() for s in q.values())} commits -> {o / 'translation.json'}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        i = sys.argv.index("--preview")
        preview(sys.argv[i + 1], sys.argv[i + 2])
    else:
        main()
