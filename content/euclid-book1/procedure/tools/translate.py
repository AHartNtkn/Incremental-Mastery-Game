"""P step 4, Translate (note 15 §7.18; resolution of problem 38; note 69): part 1, the step types.

Publishes Book I's instrument conventions (§7.18 rule 6, content/euclid-book1/TRANSLATE.md §1) as data
and, for every step type in the bank, the candidate templates with their evidence e = 1 − s − g at
every commit of every stored trace (rules 7–9), under the published laws: the able responder always
gives a legal correct response (s = 0); the blind responder is uniform on the distinct responses the
template can produce at that commit (g = a/m). The selection (rule 11) is made by
`procedure/check.py`'s joint rule on the recorded candidates: this file never declares which types are
dragged or typed.

The commit's binding. Note 69 §4 rule 4 counts every legal binding of visible carriers to a type's
ports in m. The item compiler binds each commit to its trace step's inputs for now
(interfaces/src/engine/compile.ts, "theory/69 §4 not yet compiled"), so m here counts the template's
responses at the step's own binding; the number of legal bindings of the visible carriers is recorded
beside it ("bindings") and enters m when the compiler offers them. This is the residual (W9): m at the
step's binding is never larger than m over all bindings when, as here, one binding is right, so e is
not overstated.

Run from content/euclid-book1/procedure: python3 tools/translate.py  (writes translation_types.json; the
pipeline's types stage runs it). `--out PATH` writes elsewhere, for a look before a run.
`--preview FAMILY DIR` writes one family's record to DIR/translation.json (TRANSLATE.md §5), for
`pipeline.py preview`; it makes no certificate.
"""
import collections
import copy
import glob
import itertools
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tools"))
from trace import P  # noqa: E402
import menus as M  # noqa: E402
sys.path.insert(0, str(HERE.parent.parent.parent / "procedure"))
import construct as C  # noqa: E402

# ---------------------------------------------------------------- the instrument (rule 6; TRANSLATE.md §1)
CANVAS = {"width": 1280, "height": 720, "unit": "CSS px", "pointer": "mouse", "figure_region": [640, 640]}
TARGET = 44                     # minimum hit target, CSS px (WCAG 2.2 SC 2.5.5)
REGION = 640                    # the figure's square region, CSS px
STATE_CAP = 10 ** 6             # a bound on the subsets counted for a statement (m is at least this when larger)

CONVENTIONS = {
    "carriers": ["point", "line", "circle", "angle-mark", "fact-card", "proposition-card", "option-chip",
                 "goal-card", "suppose-place"],
    "readers": [],
    "media": [],
    "drag_templates": {
        "point-to-point": {"pick": "a point of the figure", "drops": "a point other than the pick",
                           "snap": "the point whose hit target holds the release point",
                           "effects": "the gesture the step type names on the two points (join; produce the first through the second; "
                                      "a circle with the first as centre through the second)"},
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
        "suppose": {"pick": "one fact-card or the goal-card", "drops": "the suppose-place",
                    "snap": "the suppose-place under the pointer at release",
                    "effects": "its contrary is supposed, and the argument from it begins in its own figure"},
    },
    "field_templates": {
        "fact-field": {"language": "a relation in Book I's words, its terms named by the figure's points",
                       "editor": "relation keys and the figure's point letters, enter", "parse": "a fact"},
    },
    # each template's pick and drop law as data (note 69 §4 rule 1, §5)
    "law_grammar": {
        "pick.binds": {"ports": "one visible carrier per input port of the step type, of the port's declared sort "
                                "(productions.py ports, construct.fits), picked as one group",
                       "one": "one visible carrier"},
        "pick.state": {"any": "any visible carrier", "tray": "the point-maker of the tray (never used up)",
                       "palette": "a proposition-card of the family's palette"},
        "drop.on": "the carrier template every drop target is",
        "drop.among": {"vocabulary": "the option-chips of the step (the trace's options)",
                       "points": "the figure's visible points other than the pick",
                       "places": "the places of the drawn objects at the hit target's spacing, and their crossings",
                       "operands": "the operand group the player selected",
                       "goal": "the goal-card", "suppose": "the suppose-place"},
        "field": "a field template has no drop: its pick binds the step type's ports; the response is typed",
    },
    "laws": {
        "point-to-point": {"pick": {"binds": "one", "state": "any"}, "drop": {"on": "point", "among": "points"}},
        "place-on": {"pick": {"binds": "one", "state": "tray"}, "drop": {"on": "line", "among": "places"}},
        "cite": {"pick": {"binds": "one", "state": "palette"}, "drop": {"on": "operands", "among": "operands"}},
        "option-drop": {"pick": {"binds": "ports", "state": "any"}, "drop": {"on": "option-chip", "among": "vocabulary"}},
        "state": {"pick": {"binds": "ports", "state": "any"}, "drop": {"on": "goal-card", "among": "goal"}},
        "suppose": {"pick": {"binds": "one", "state": "any"}, "drop": {"on": "suppose-place", "among": "suppose"}},
        "fact-field": {"pick": {"binds": "ports", "state": "any"}, "drop": None},
    },
    "canvas": {**CANVAS, "min_target": TARGET},
    "error_model": "any legal response of the template: any pair of points, any place, any card on the operand group, any option, "
                   "any set of fact-cards, any fact or goal supposed, any string of the field's language",
    "able_law": "always a legal correct response",
    "blind_law": "uniform on the distinct responses the template can produce at the commit, one target per response "
                 "(at the step's own binding until the item compiler offers every legal binding: see `bindings`)",
    "bounds": {},
}

GESTURE_TEMPLATE = {"join": "point-to-point", "produce": "point-to-point", "circle": "point-to-point",
                    "point": "place-on", "mark": "place-on", "state": "state"}


# ---------------------------------------------------------------- the commits of the bank
def drawn(v):
    """A drawn object's ends as point names: (kind, names) for a segment, ray or circle."""
    if not isinstance(v, dict) or v.get("facts") is not None:
        return None
    for k in ("seg", "ray", "circle"):
        if k in v:
            names = v[k]
            return (k, list(names) if isinstance(names, str) else list(names))
    return None


def contexts(problems, fams):
    """Every commit of every stored trace: (step, ctx). ctx has the step's input values, the points,
    drawn objects and facts visible before it in its scope, the family's palette and the figure."""
    occ = collections.defaultdict(list)
    for q in problems:
        fam = fams[q["family"]]
        palette = M.palette_of(fam)
        for ti, t in enumerate(q["traces"]):
            flat = list(M.walk(t["steps"], q["givens"]))
            acc = {}
            old = dict(P.READING)
            try:
                P.READING.update(scale=P.figure_scale(q["givens"]), log=None, known=None,
                                 relations=P.relations_at(q["givens"], fam))
                m = {k: tuple(v["at"]) for k, v in q["givens"].items() if P.is_point(v)}
                lines = P.given_lines(q["givens"])
                pars = [x for v in q["givens"].values() for x in P.pars_of(v)]
                for st, vals, scope in flat:
                    a = acc.get(scope)
                    if a is None:
                        a = acc[scope] = {"pt": {}, "obj": [], "fact": []}
                        src = q["givens"].items() if scope == 0 else list(M.CTX[scope][0].items()) + [(None, v) for v in M.CTX[scope][1]]
                        for _, v in src:
                            add(a, v)
                    ctx = {"problem": q["id"], "trace": ti, "scope": scope, "vals": vals, "palette": palette,
                           "pts": dict(a["pt"]), "objs": list(a["obj"]), "facts": list(a["fact"]),
                           "known": (dict(m), copy.deepcopy(lines)) if scope == 0 else None, "pars": list(pars)}
                    rule = "suppose" if st.get("kind") == "suppose" else st["rule"]
                    occ[rule].append((st, ctx))
                    r = st["result"]
                    if scope == 0 and st.get("kind") != "suppose":
                        if P.is_point(r):
                            m[r["pt"]] = tuple(r["at"])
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
    """The legal bindings of the visible carriers to the ports of `rule` (note 69 §4 rule 1): ordered tuples
    of visible carriers of the ports' sorts. A selection may hold a carrier twice (TRANSLATE.md §1), so a
    point port takes any visible point; a fact port any visible fact of its kind; a drawn-object port any
    drawn object of its kind; a `fact*` port takes every visible fact at once."""
    pts, facts, objs = len(ctx["pts"]), ctx["facts"], ctx["objs"]
    total = 0
    for sig in M.signatures(rule, pts):
        n = 1
        for tok in sig:
            base = tok.split("{")[0]
            if base == "fact*":
                n *= 1 if facts else 0
            elif base == "pt":
                n *= pts
            elif base.startswith("fact"):
                n *= sum(1 for f in facts if P.port_ok(base, f))
            elif base.startswith("obj"):
                kinds = base.split(":")[1].split("|") if ":" in base else None
                n *= sum(1 for o in objs if kinds is None or P.REFINE["obj"](o) in kinds)
        total += n
    return total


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
    for c in cards:
        if C.fits(P, c, vals):
            m0 += 1
            if c == st["rule"] or gives(run_card(c, vals, ctx), st["result"]):
                a0 += 1
        if orders is None:
            a += count_orderings(vals) if C.fits(P, c, vals) else 0
            continue
        for o in orders:
            vs = [json.loads(x) for x in o]
            if not C.fits(P, c, vs):
                continue
            if (c == st["rule"] and o == tuple(json.dumps(v, sort_keys=True) for v in vals)) or gives(run_card(c, vs, ctx), st["result"]):
                a += 1
    return max(m, 1), max(a, 1), (m0, a0)


def bindings(st, ctx):
    """The legal bindings of the visible carriers to the step type's own ports, recorded beside m."""
    if st.get("rule") not in P.PRODUCTIONS:
        return None
    return legal_bindings(st["rule"], ctx)


def at_px(ctx):
    """The figure's points in CSS px: the visible points' box scaled into the square region."""
    xs = [p["at"][0] for p in ctx["pts"].values()] or [0]
    ys = [p["at"][1] for p in ctx["pts"].values()] or [0]
    span = max(max(xs) - min(xs), max(ys) - min(ys), 1e-9)
    s = REGION * 0.8 / span
    return {k: ((p["at"][0] - min(xs)) * s, (p["at"][1] - min(ys)) * s) for k, p in ctx["pts"].items()}, s, (min(xs), min(ys))


def places(ctx):
    """The places of place-on: along every drawn object at the hit target's spacing (a ray to the
    region's edge), with every crossing of two drawn objects. Each place is (x, y) in unit coordinates."""
    px, s, (x0, y0) = at_px(ctx)
    pts = {k: tuple(p["at"]) for k, p in ctx["pts"].items()}
    out = []
    step = TARGET / s
    for o in ctx["objs"]:
        kind, names = drawn(o)
        if any(n not in pts for n in names):
            continue
        if kind == "circle":
            c, r = pts[names[0]], math.dist(pts[names[0]], pts[names[1]])
            k = max(3, int(2 * math.pi * r / step))
            out += [(c[0] + r * math.cos(2 * math.pi * i / k), c[1] + r * math.sin(2 * math.pi * i / k)) for i in range(k)]
        else:
            p0, p1 = pts[names[0]], pts[names[-1]]
            L = math.dist(p0, p1)
            if L == 0:
                continue
            reach = L if kind == "seg" else L + REGION * 0.5 / s
            k = int(reach / step)
            out += [(p0[0] + (p1[0] - p0[0]) * i * step / L, p0[1] + (p1[1] - p0[1]) * i * step / L) for i in range(k + 1)]
    out += crossings(ctx, pts)
    return out


def crossings(ctx, pts):
    segs = []
    for o in ctx["objs"]:
        kind, names = drawn(o)
        if kind != "circle" and all(n in pts for n in names):
            segs.append((kind, pts[names[0]], pts[names[-1]]))
    out = []
    for (k1, a, b), (k2, c, d) in itertools.combinations(segs, 2):
        den = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
        if abs(den) < 1e-12:
            continue
        t = ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0])) / den
        u = ((c[0] - a[0]) * (b[1] - a[1]) - (c[1] - a[1]) * (b[0] - a[0])) / den
        if (t >= 0 and (k1 == "ray" or t <= 1)) and (u >= 0 and (k2 == "ray" or u <= 1)):
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out


def place_counts(st, ctx):
    """place-on: m is the number of places; a the places within one hit target of the step's point
    (the snap takes the release to the nearest place, so a place nearer than that is the same response)."""
    ps = places(ctx)
    _, s, _ = at_px(ctx)
    r = st["result"]
    if not P.is_point(r) or not ps:
        return None
    on = r.get("on") or []
    if not on and st["rule"] == "g.point" and not st["inputs"]:
        # a free point: every place is a right response
        return len(ps), len(ps)
    target = tuple(r["at"])
    a = sum(1 for p in ps if math.dist(p, target) * s <= TARGET / 2)
    return len(ps), max(1, a)


def counts(rule, st, ctx):
    """(template, mode, m, a) candidates at one commit, or (template, mode, None, reason) where ineligible."""
    if st.get("kind") == "decision":
        n = len(st.get("options") or [])
        return [("option-drop", "drag", n, 1)]
    if rule == "suppose":
        return [("suppose", "drag", len(ctx["facts"]) + 1, 1)]
    prod = P.PRODUCTIONS[rule]
    g = prod.get("gesture")
    if g:
        t = GESTURE_TEMPLATE[g]
        n = len(ctx["pts"])
        if g == "join":
            return [(t, "drag", n * (n - 1) // 2, 1)]
        if g in ("produce", "circle"):
            return [(t, "drag", n * (n - 1), 1)]
        if g == "state":
            k = len(ctx["facts"])
            return [(t, "drag", min(STATE_CAP, 2 ** k - 1), 1)]
        pc = place_counts(st, ctx)
        return [(t, "drag", pc[0], pc[1]) if pc else (t, "drag", None, "no place of the figure holds the step's point")]
    m, a, at = cite_counts(st, ctx)
    ctx["at_binding"] = at
    return [("cite", "drag", m, a),
            ("fact-field", "entry", None, "the step's assessed act is the citation: the trace's pick is between cards (note 54), "
                                          "and a typed fact gives no response to it")]


def evidence(ms):
    return min((1 - a / m) if m else 0.0 for m, a in ms) if ms else 1.0


def main():
    fams = {f["id"]: f for f in json.loads((HERE / "domain" / "families.json").read_text())}
    # a written anchor's family (split-anchor) declares no palette: its shelf is the whole palette
    fams.update({f["id"]: {**f, "palette": {"full": True, "mask": []}}
                 for f in json.loads((HERE / "anchor_families.json").read_text())})
    problems = [json.loads(pathlib.Path(f).read_text()) for f in sorted(glob.glob(str(HERE / "bank" / "*.json")))]
    occ = contexts(problems, fams)
    types = {}
    for rule in sorted(occ):
        rows = collections.OrderedDict()
        binds = []
        for st, ctx in occ[rule]:
            for tpl, mode, m, a in counts(rule, st, ctx):
                row = rows.setdefault(tpl, {"mode": mode, "template": tpl, "ms": [], "ineligible": None, "at": []})
                if m is None:
                    row["ineligible"] = a
                else:
                    row["ms"].append((m, a))
                    if tpl == "cite":
                        row.setdefault("ms0", []).append(ctx["at_binding"])
                    row["at"].append(f"{ctx['problem']}:{ctx['trace']}:{st['id']}")
            b = bindings(st, ctx)
            if b is not None:
                binds.append(b)
        out = []
        for row in rows.values():
            if row["ineligible"]:
                out.append({"mode": row["mode"], "template": row["template"], "e": 0, "ineligible": row["ineligible"],
                            "carrier": carrier(rule, row["template"])})
                continue
            e = evidence(row["ms"])
            r = {"mode": row["mode"], "template": row["template"], "e": round(e, 6), "carrier": carrier(rule, row["template"]),
                 "contexts": len(row["ms"]),
                 "least_m": min(m for m, _ in row["ms"]), "most_a": max(a for _, a in row["ms"])}
            if binds:
                r["bindings"] = [min(binds), max(binds)]
            if row.get("ms0"):
                # the residual (note 69 §5): e where every commit is bound to its trace step's inputs
                r["e_at_binding"] = round(evidence(row["ms0"]), 6)
            if e <= 0:
                r["zero_at"] = [row["at"][i] for i, (m, a) in enumerate(row["ms"]) if not m or 1 - a / m <= 0][:5]
            out.append(r)
        types[rule] = out
    rec = {"about": "Book I's step types: candidate templates and their evidence e = 1 - a/m at every commit of the bank "
                    "(note 15 §7.18 rules 6-9; content/euclid-book1/TRANSLATE.md). Written by tools/translate.py; the "
                    "selection (rule 11) is made by procedure/check.py on these candidates.",
           "conventions": CONVENTIONS, "types": types}
    out = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else HERE / "translation_types.json"
    out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    zero = [r for r, cs in types.items() if not any(c.get("e", 0) > 0 for c in cs)]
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
    return {"cite": "palette", "option-drop": f"options:{rule}", "suppose": "suppose-place", "fact-field": "fact-field"}.get(tpl)


def type_rows(occ):
    """Each step type's candidate rows (as written to translation_types.json) and, per commit, the
    template's responses: {rule: rows}, {(problem, trace, step id, template): (listed, size, right)}."""
    types, commits = {}, {}
    for rule in sorted(occ):
        rows = collections.OrderedDict()
        for st, ctx in occ[rule]:
            for tpl, mode, m, a in counts(rule, st, ctx):
                row = rows.setdefault(tpl, {"mode": mode, "template": tpl, "ms": [], "ineligible": None})
                if m is None:
                    row["ineligible"] = a
                    continue
                row["ms"].append((m, a))
                commits[(ctx["problem"], ctx["trace"], st["id"], tpl)] = responses(tpl, rule, st, ctx, m)
        types[rule] = [{"mode": r["mode"], "template": r["template"], "e": 0, "ineligible": r["ineligible"], "carrier": carrier(rule, r["template"])}
                       if r["ineligible"] else {"mode": r["mode"], "template": r["template"], "e": round(evidence(r["ms"]), 6),
                                                "carrier": carrier(rule, r["template"])} for r in rows.values()]
    return types, commits


def responses(tpl, rule, st, ctx, m):
    """The responses an item lists at a commit (TRANSLATE.md §5): (listed, size, right). `right` is the
    listed response whose product is the step's result."""
    j = lambda v: json.dumps(v, ensure_ascii=False)
    if tpl == "option-drop":
        return [j(o) for o in st["options"]], m, j(st["result"])
    if tpl == "cite":
        return sorted(set(ctx["palette"]) | {rule}), m, rule
    if tpl == "point-to-point":
        names = sorted(ctx["pts"])
        ins = [v["pt"] for v in ctx["vals"] if P.is_point(v)]
        pairs = [f"{x}>{y}" for x in names for y in names if x != y and (rule != "g.join" or x < y)]
        right = f"{ins[0]}>{ins[1]}" if rule != "g.join" else ">".join(sorted(ins[:2]))
        return pairs, m, right
    if tpl == "place-on":
        ps = places(ctx)
        k = min(range(len(ps)), key=lambda i: math.dist(ps[i], tuple(st["result"]["at"])))
        return [j([round(x, 4), round(y, 4)]) for x, y in ps], m, j([round(ps[k][0], 4), round(ps[k][1], 4)])
    if tpl == "state":
        right = j(P.facts_of(st["result"]))
        return [right, j([])], m, right
    if tpl == "suppose":
        cards = [j(f) for f in ctx["facts"]] + [j("goal")]
        return cards, m, j(st["result"])
    raise SystemExit(f"translate: no responses for template {tpl}")


def preview(fid, out):
    """One family's record from the current inputs (decision "A family's items can be previewed without a
    pipeline run"), written to OUT/translation.json; run by `pipeline.py preview` in a scratch copy, so
    nothing reaches the repository or the ledger. Its support is the bank's problems only: no
    certificate is made (TRANSLATE.md §4)."""
    fams = {f["id"]: f for f in json.loads((HERE / "domain" / "families.json").read_text())}
    if fid not in fams:
        raise SystemExit(f"preview: no family {fid}")
    problems = [q for q in (json.loads(pathlib.Path(f).read_text()) for f in sorted(glob.glob(str(HERE / "bank" / "*.json"))))
                if q["family"] == fid]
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
                              "support": {"status": "preview", "covers": "the bank's problems of the family only; no certificate"}}},
           "candidates": {"types": rows, "layouts": {fid: [{"id": "figure"}]}},
           "columns": {},
           "commits": {}}
    for (q, t, sid, tpl), (listed, size, right) in sorted(commits.items(), key=lambda kv: [str(x) for x in kv[0]]):
        rule = next(r for r in rules for st, c in occ[r] if c["problem"] == q and c["trace"] == t and st["id"] == sid)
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
