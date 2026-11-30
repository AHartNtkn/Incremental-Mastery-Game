"""P step 4, Translate (note 15 §7.18; resolution of problem 38): part 1, the step types.

Publishes the instrument conventions (§7.18 rule 6) and, for every step type in the traces, the
candidate templates with their evidence e = 1 − s − g at every required commit context of the bank
(rules 7–9), under the default laws: the able responder always gives a legal correct response
(s = 0); the blind responder is uniform on the distinct semantic responses the template can
produce, one physical target per response (g = a/m). The selection itself (rule 11) is made by
`procedure/check.py`'s joint rule on the recorded candidates; this file never declares which types
are typed. See content/grade4/TRANSLATE.md for the conventions' sources and each template's law.

Run from content/grade4/procedure: python3 tools/translate.py  (writes translation_types.json)
"""
import collections, glob, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import productions as P  # noqa: E402
sys.path.insert(0, str(HERE / "tools"))
import chart as CH  # noqa: E402
from teacher import PLACE as _PLACE  # noqa: E402

# ---------------------------------------------------------------- the instrument (rule 6)
CANVAS = {"width": 1280, "height": 720, "unit": "CSS px", "pointer": "mouse"}
TARGET = 44                     # minimum hit target, CSS px (TRANSLATE.md §1)
COLS, ROWS = CANVAS["width"] // TARGET, CANVAS["height"] // TARGET
BOARD = COLS * (ROWS - 1)       # cells of the canvas less one row kept for the operands (the types stage's bound)
CHARTS = (COLS + 1) // 11       # hundred charts side by side with a one-column gap (note 78 §7.3): 0..199
DIGITS = 7                      # longest numeral a number field accepts (the bank's largest is 1,000,000)

CONVENTIONS = {
    "carriers": ["number-card", "digit-cell", "fraction-card", "decimal-card", "word-card", "phrase-card",
                 "figure", "option-chip", "board-detent", "row-gap", "answer-slot", "chart-cell", "tray-tile"],
    "readers": [],
    "drag_templates": {
        "option-drop": {"pick": "the step's input carriers, as one group", "drops": "one option-chip of the type's vocabulary",
                        "snap": "the chip under the pointer at release", "effects": "the chip's word is written as the product"},
        "number-board": {"pick": "the step's input carriers, as one group",
                         "drops": "one board-detent of the step type's board: one detent per value of R_T, the type's certified "
                                  "results, each showing its number at its place-value position in hundred charts side by side "
                                  "(hundreds, tens and ones digit as chart, row and column); a cell outside R_T is not drawn "
                                  "(note 78 rule 5)",
                         "snap": "the detent under the pointer at release",
                         "effects": "the detent's number is written as the product, in the product's place (its chart cell where it has one)"},
        "tile-to-cell": {"pick": "one tray-tile of the item's tray", "drops": "the empty chart-cell reserved for the step's product",
                         "snap": "the cell under the pointer at release",
                         "effects": "the cell holds the tile's number; the tile stays in the tray, so a number can be used again "
                                    "(note 79 §2.1)"},
        "card-drop": {"pick": "one of the cards still unplaced", "drops": "the place the step fills",
                      "snap": "the place under the pointer", "effects": "the card sits in the place"},
        "gap-drop": {"pick": "the item (or the divider) the step places", "drops": "one row-gap of the row it goes into",
                     "snap": "the gap under the pointer", "effects": "the item sits in the gap"},
        "place-drop": {"pick": "the digit the step locates", "drops": "one place label of the number's chart",
                       "snap": "the label under the pointer", "effects": "the place is marked"},
        "slot-fill": {"pick": "one visible value", "drops": "the slot the step fills", "snap": "the slot under the pointer",
                      "effects": "the value sits in the slot"},
    },
    "field_templates": {
        "number-field": {"language": f"whole numbers written with at most {DIGITS} digits", "editor": "keypad 0-9, backspace, enter", "parse": "integer"},
        # the place labels are part of the declared chart (note 79 §3), lowest place first, in the words the
        # stored reasons use (tools/teacher.py PLACE)
        "chart-field": {"language": "one digit 0-9 in each place of the chart", "editor": "keypad per cell, enter", "parse": "digits, lowest place first",
                        "places": list(_PLACE)},
        "fraction-field": {"language": f"numerator over denominator, each at most {DIGITS} digits", "editor": "keypad per box, enter", "parse": "[n, d]"},
        "decimal-field": {"language": "0 or more digits, a point, one or two digits", "editor": "keypad with point, enter", "parse": "decimal string"},
        "count-unit-field": {"language": f"a count of at most {DIGITS} digits and the unit word tenths or hundredths", "editor": "keypad and two unit keys", "parse": "[n, unit]"},
        "pair-field": {"language": f"two whole numbers of at most {DIGITS} digits", "editor": "keypad per box, enter", "parse": "[a, b]"},
        "equation-field": {"language": "numbers, one letter and the signs + − × ÷ =", "editor": "keypad with signs and letters, enter", "parse": "equation string"},
        "relation-field": {"language": "one relation word of the relation vocabulary and its quantities in role boxes", "editor": "relation keys and keypad", "parse": "the role list"},
        "answer-field": {"language": f"one box per part of the answer, each holding a number of at most {DIGITS} digits, a fraction, a decimal, a word of the item's vocabulary or an equation", "editor": "the editors of those fields, one per box, enter", "parse": "the list of parts"},
        "word-field": {"language": "one word or phrase of the type's vocabulary", "editor": "keys for the vocabulary's words", "parse": "string"},
    },
    # The pick and drop law of each template as data (note 69 §4 rule 1, §5): a binding (the carriers a
    # commit picks, and where it drops) is legal exactly when it satisfies the template's law.
    "law_grammar": {
        "pick.binds": {"ports": "one visible carrier per input port of the step type, each holding a value of the port's "
                                "declared sort (productions.py PORTS, construct.fits on the values), picked as one group",
                       "one": "one visible carrier whose value is of the sort of the step type's first port"},
        "pick.state": {"any": "any visible carrier", "unplaced": "a carrier not yet dropped into a place of the item",
                       "tray": "a tile of the item's tray (it is never used up)"},
        "drop.on": "the carrier template every drop target is",
        "drop.among": {"vocabulary": "the option-chips of the step type's vocabulary (its options)",
                       "board": "the detents of the step type's number board",
                       "cell-of-product": "the empty chart-cell of a product, which names the step (tools/chart.py place_of)",
                       "empty-product": "an empty product place of the item",
                       "gaps-of-row": "the row-gaps of the row the step's other ports are bound to",
                       "places-of-chart": "the place labels of the chart holding the picked digit's number"},
        "field": "a field template has no drop: its pick binds the step type's ports; the response is typed",
    },
    "laws": {
        "option-drop": {"pick": {"binds": "ports", "state": "any"}, "drop": {"on": "option-chip", "among": "vocabulary"}},
        "number-board": {"pick": {"binds": "ports", "state": "any"}, "drop": {"on": "board-detent", "among": "board"}},
        "card-drop": {"pick": {"binds": "one", "state": "unplaced"}, "drop": {"on": "answer-slot", "among": "empty-product"}},
        "gap-drop": {"pick": {"binds": "one", "state": "unplaced"}, "drop": {"on": "row-gap", "among": "gaps-of-row"}},
        "place-drop": {"pick": {"binds": "one", "state": "any"}, "drop": {"on": "digit-cell", "among": "places-of-chart"}},
        "slot-fill": {"pick": {"binds": "one", "state": "any"}, "drop": {"on": "answer-slot", "among": "empty-product"}},
        "tile-to-cell": {"pick": {"binds": "one", "state": "tray"}, "drop": {"on": "chart-cell", "among": "cell-of-product"}},
        **{f: {"pick": {"binds": "ports", "state": "any"}, "drop": None}
           for f in ("number-field", "chart-field", "fraction-field", "decimal-field", "count-unit-field", "pair-field",
                     "equation-field", "relation-field", "answer-field", "word-field")},
    },
    "canvas": {**CANVAS, "min_target": TARGET, "board_positions": [0, CHARTS * 100 - 1]},
    "error_model": "any legal response of the template: any chip, detent, card, gap, place or slot assignment the drag can reach, any string of the field's language",
    "able_law": "always a legal correct response",
    "blind_law": "uniform on the distinct semantic responses the template can produce at the context, one physical target per response; a field: uniform on its bounded language",
    # note 78 rule 4: for ranking (rule 11), a type with two or more certified whole-number results is
    # ranked under the blind law uniform on the template's responses in R_T; rule 8's feasibility uses blind_law
    "ranking_law": "where |R_T| >= 2: uniform on the template's responses that are in R_T, the type's certified whole-number "
                   "results; otherwise blind_law",
    "bounds": {},
}

# ---------------------------------------------------------------- vocabularies of option types
SIGNS = ["<", "=", ">"]
YESNO = [True, False]
FIGURE_NAMES = ["point", "line", "line segment", "ray", "angle"]          # 4.G.1's named figures
VOCAB = {
    **{r: SIGNS for r in ("cmp.digits", "cmp.whole", "frac.cmp_like", "frac.via_benchmark", "frac.via_gap",
                          "frac.via_numerators", "unit.compare")},
    **{r: YESNO for r in P.PRODUCTIONS if r.startswith(("test.", "logic.")) or r in ("fac.is_prime", "ang.is_straight")},
    "geo.is_square": ["square", "not a square"],
    "geo.name_angle": FIGURE_NAMES,
    "unit.area": ["the length unit", "the square of the length unit"],
    "unit.perimeter": ["the length unit", "the square of the length unit"],
}

# Steps whose assessed act is writing a form (§7.18 rule 8, resolution §3 (c)–(d)): a menu of
# completed answers would supply a recognition response instead, so no drag of a finished value
# is eligible. Each is a standard's written form: numerals and expanded form (4.NBT.2), the chart
# (4.NBT.1), fractions (4.NF), decimals (4.NF.6), equations (4.OA.2–3).
WRITTEN = {"pv.split": "chart-field", "pv.compose": "number-field", "pv.combine": "number-field",
           "pv.term_tens": "number-field", "pv.term_hundreds": "number-field", "pv.term_thousands": "number-field",
           "pv.term_ten_thousands": "number-field", "pv.term_hundred_thousands": "number-field",
           "frac.of_parts": "fraction-field", "dec.write": "decimal-field", "name.read": "number-field",
           **{r: "equation-field" for r in P.PRODUCTIONS if r.startswith("eq.write")}}


def walk(steps, out, ctx):
    for s in steps:
        if s.get("kind") == "call":
            walk(s.get("expansion") or [], out, ctx)
        elif s.get("rule"):
            out.append((s, ctx))


def resolve(ref, givens, results):
    """A step input's value: given:name, given:name#k, step:sN, step:sN#k."""
    m = re.fullmatch(r"(given|step):([^#]+)(?:#(\d+))?", ref)
    base = givens.get(m.group(2)) if m.group(1) == "given" else results.get(m.group(2))
    return base[int(m.group(3))] if m.group(3) is not None and isinstance(base, (list, tuple)) else base


def flat_ints(v, out):
    if isinstance(v, bool):
        return
    if isinstance(v, (int, str)):
        out.add(v)
    elif isinstance(v, (list, tuple)):
        for x in v:
            flat_ints(x, out)
    elif isinstance(v, dict):
        for x in v.values():
            flat_ints(x, out)


_SOURCE_KEY = {}


def anchor_source_key(q):
    """A written anchor isolates one step of a sampled trace (tools/split_anchor.py, "the inputs of <problem>
    step <id>"). When that step has a chart cell there, its layout is that trace's chart cut to the step's
    column (note 79 §2.1): the source's key, or None."""
    if not q.get("written_anchor"):
        return None
    if q["id"] in _SOURCE_KEY:
        return _SOURCE_KEY[q["id"]]
    m = re.search(r"the inputs of (\S+) step (\S+?)\)?$", q.get("numbers", ""))
    key = None
    if m:
        src = HERE / "bank" / f"{m.group(1)}.json"
        if src.exists():
            sq = json.loads(src.read_text())
            rule = q["traces"][0]["steps"][0]["rule"]
            for t in sq.get("traces") or []:
                steps = []
                walk(t["steps"], steps, sq)
                st = [x for x, _ in steps]
                if any(x["id"] == m.group(2) and x["rule"] == rule for x in st) and any(x["rule"] == "pv.compose" for x in st):
                    key = CH.place_of(st).get(m.group(2))
                    if key:
                        break
    _SOURCE_KEY[q["id"]] = key
    return key


def contexts_of(problems):
    """Every occurrence of every step type in the given problems ({id, givens, traces}), with its
    resolved inputs and what the trace has shown before it (the givens and every earlier product)."""
    occ = collections.defaultdict(list)
    for q in problems:
        g = q.get("givens", {})
        for ti, t in enumerate(q.get("traces") or []):
            steps = []
            walk(t["steps"], steps, q)
            results, placed, row, taken, written = {}, [], 0, 0, []
            # the chart (note 79 §2): a trace that writes numbers into it and reads its answer off it
            chart = any(s["rule"] == "pv.split" for s, _ in steps) and any(s["rule"] == "pv.compose" for s, _ in steps)
            keys = CH.place_of([s for s, _ in steps]) if chart else {}
            sk = anchor_source_key(q)
            if sk:                       # a written anchor of a chart step: one column, the step's own cell
                chart, keys = True, {steps[0][0]["id"]: (0, sk[1], 0)}
            shown = set()
            flat_ints(g, shown)
            for s, _ in steps:
                ins = [resolve(r, g, results) for r in s["inputs"]]
                ctx = {"problem": q["id"], "trace": ti, "id": s["id"], "givens": g, "inputs": ins, "placed": list(placed), "row": row, "taken": taken, "written": list(written), "shown": set(shown),
                       "family": q.get("family"), "chart": chart, "key": keys.get(s["id"])}
                occ[s["rule"]].append((s, ctx))
                results[s["id"]] = s["result"]
                flat_ints(s["result"], shown)
                if s["rule"] == "card.put":
                    placed.append(s["result"])
                if s["rule"] == "ord.place":
                    row += 1
                if s["rule"] == "ord.next":
                    taken += 1
                    written.append(s["result"])
    return occ


def contexts():
    return contexts_of(json.load(open(f)) for f in sorted(glob.glob(str(HERE / "bank" / "*.json"))))


def _ints(x):
    return isinstance(x, int) and not isinstance(x, bool)


def candidates(rule, occ):
    """Each candidate: (mode, template, m-and-a per context, or a reason it is not eligible)."""
    pr = P.PRODUCTIONS[rule]
    res = [s["result"] for s, _ in occ]
    out = []

    def const(m, a=1):
        return [(m, a)] * len(occ)

    # decisions: the trace's options, picked by dropping the operands on the option's chip
    if pr.get("role") == "choose":
        m = len(occ[0][0].get("options") or [])
        out.append(("drag", "option-drop", const(m)))
        out.append(("entry", "word-field", const(m)))
        return out
    if rule in VOCAB:
        m = len(VOCAB[rule])
        out.append(("drag", "option-drop", const(m)))
        out.append(("entry", "word-field", const(m)))
        return out
    if rule in WRITTEN:
        tpl = WRITTEN[rule]
        out.append(("entry", tpl, [field_m(tpl, s) for s, _ in occ]))
        out.append(("drag", "number-board", None, "the assessed act is writing the form; a board of finished values gives a recognition response (resolution §3 (c)–(d))"))
        return out
    if rule == "copy":                     # base: drag a value to a place; any value shown can be dragged there
        out.append(("drag", "slot-fill", [(len(c["shown"]), 1) for _, c in occ]))
        return out
    if rule == "ans.state":                # base: the answer's parts written in the answer boxes, committed once
        out.append(("entry", "answer-field", const(10 ** DIGITS)))
        out.append(("drag", "slot-fill", None, "some answers have two or more parts, and one drop places one; one template serves every occurrence (rule 7d)"))
        return out
    if rule == "card.put":                 # drag one of the cards not yet placed onto this place
        # the cards not yet placed are among its inputs (P._card_left), so a written anchor shows them too
        # (a card equal to the one placed is an equally right response)
        out.append(("drag", "card-drop", [(len(P._card_left(c["inputs"])), P._card_left(c["inputs"]).count(c["inputs"][0])) for _, c in occ]))
        out.append(("entry", "number-field", const(10 ** DIGITS)))
        return out
    if rule in ("card.largest_left", "card.smallest_left"):   # drag the card from those not yet tried
        out.append(("drag", "card-drop", [(len(set(c["inputs"])), 1) for _, c in occ]))
        out.append(("entry", "number-field", const(10 ** DIGITS)))
        return out
    if rule == "pv.place_of":              # drop the digit on one of its number's place labels
        out.append(("drag", "place-drop", [(len(c["inputs"][0]), 1) for _, c in occ]))
        out.append(("entry", "word-field", const(7)))
        return out
    if rule == "name.periods":             # drop the divider in one of the gaps between the name's words
        words = lambda c: len(str(c["inputs"][0]).replace(",", " ").replace("-", " ").split())
        out.append(("drag", "gap-drop", [(words(c) - 1, 1) for _, c in occ]))
        # the field's language is the name's own words: type the word the thousands period ends on (the
        # last word means no split); no other response is in the field's vocabulary (review 23 L-1)
        out.append(("entry", "word-field", [(words(c), 1) for _, c in occ]))
        return out
    if rule == "ord.next":                 # drag the number that comes next from those not yet written
        def n_items(c):
            g = c["givens"]
            return len([k for k, v in g.items() if _ints(v)]) if any(_ints(v) for v in g.values()) else len(g.get("in", []))
        out.append(("drag", "card-drop", [(n_items(c) - c["taken"], 1) for _, c in occ]))
        out.append(("entry", "number-field", const(10 ** DIGITS)))
        return out
    if rule == "ord.place":                # drop the item in a gap of the row built so far
        # the row is among the step's inputs (P._place_gap): a row of L has L + 1 gaps
        out.append(("drag", "gap-drop", [(P._place_gap(c["inputs"])[1] + 1, 1) for _, c in occ]))
        out.append(("entry", "number-field", const(10 ** DIGITS)))      # the gap's number
        return out
    if all(_ints(r) for r in res) and all(c["chart"] and c["key"] is not None for _, c in occ):
        # every occurrence's product has a chart cell (rule 7(d); note 79 §2.1): drop a tile of the tray on it.
        # Here m is the type's own results on the bank; the record sets the family's tray from R_T.
        tray = len({r for r in res})
        out.append(("drag", "tile-to-cell", [(max(tray, 2), sum(1 for v in set(res) if pr["check"](c["inputs"], v)) if "check" in pr else 1)
                                              for _, c in occ]))
    if "check" in pr and all(_ints(r) for r in res):     # any of several responses is right: count them on the board
        ms = [(BOARD, sum(1 for v in range(BOARD) if pr["check"](c["inputs"], v))) for _, c in occ]
        if max(res) < BOARD:
            out.append(("drag", "number-board", ms))
        out.append(("entry", "number-field", [(10 ** DIGITS, max(1, a)) for _, a in ms]))
        return out
    if all(_ints(r) for r in res):
        hi = max(res)
        if hi < BOARD:
            out.append(("drag", "number-board", const(BOARD)))
        else:
            out.append(("drag", "number-board", None, f"a required output, {hi:,}, is beyond the board's {BOARD} detents"))
        out.append(("entry", "number-field", const(10 ** DIGITS)))
        return out
    if rule in ("dec.read", "dec.read_model"):
        out.append(("entry", "count-unit-field", const(2 * 10 ** DIGITS)))
        out.append(("drag", "number-board", None, "the response has two parts, a count and a unit; one drop gives one"))
        return out
    if rule in ("fac.one", "fac.recall_pair"):
        out.append(("entry", "pair-field", const(10 ** (2 * DIGITS))))
        out.append(("drag", "number-board", None, "the response is a pair; one drop gives one value"))
        return out
    if rule.startswith("rel.") or rule == "geo.rect_sides":
        out.append(("entry", "relation-field", const(len(RELS) * 10 ** DIGITS)))
        out.append(("drag", "slot-fill", None, "the quantities must be put in roles and the relation named; one drag places one value"))
        return out
    if rule in ("ord.by_digit", "ord.by_places"):
        k = [len(s["result"]) for s, _ in occ]
        out.append(("entry", "number-field", [(10 ** n, 1) for n in k]))      # a rank digit per item
        out.append(("drag", "gap-drop", None, "each item is ranked; one drop ranks one item"))
        return out
    raise SystemExit(f"translate: no template class for {rule} (results {res[:3]})")


def response_values(rule, tpl, c):
    """The whole-number responses a drag template offers at one context, for templates whose responses are
    the context's own objects (note 78 rule 4: the ranking law is uniform over the responses in R_T), or
    None where the template's responses are not whole numbers drawn from the context."""
    if tpl == "card-drop" and rule in ("card.largest_left", "card.smallest_left"):
        return {x for x in c["inputs"] if _ints(x)}
    if tpl == "card-drop" and rule == "ord.next":
        g = c["givens"]
        items = [v for v in g.values() if _ints(v)] if any(_ints(v) for v in g.values()) else list(g.get("in", []))
        left = list(items)
        for w in c["written"]:
            if w in left:
                left.remove(w)
        return {x for x in left if _ints(x)}
    if tpl == "slot-fill" and rule == "copy":
        return {x for x in c["shown"] if _ints(x)}
    if tpl == "gap-drop" and rule == "ord.place":
        return set(range(P._place_gap(c["inputs"])[1] + 1))
    if tpl == "place-drop" and rule == "pv.place_of":
        return set(range(len(c["inputs"][0])))
    return None


RELS = sorted(r for r in P.PRODUCTIONS if r.startswith("rel.")) + ["geo.rect_sides"]


def field_m(tpl, s):
    """Distinct responses of a field's bounded language (blind law: uniform on it)."""
    if tpl == "chart-field":
        return (10 ** len(s["result"]), 1)
    if tpl in ("number-field", "fraction-field", "pair-field"):
        return (10 ** DIGITS, 1)
    if tpl == "decimal-field":
        return (10 ** DIGITS, 1)
    return (10 ** DIGITS, 1)                     # equations: at least as many strings as numbers


def evidence(ms):
    return min((1 - a / m) if m else 0.0 for m, a in ms) if ms else 1.0


def main():
    occ = contexts()
    rules = sorted(occ)
    types = {}
    for r in rules:
        cands = candidates(r, occ[r])
        types[r] = []
        for c in cands:
            if len(c) == 4 or c[2] is None:
                types[r].append({"mode": c[0], "template": c[1], "e": 0, "ineligible": c[3] if len(c) == 4 else "none"})
                continue
            e = evidence(c[2])
            row = {"mode": c[0], "template": c[1], "e": round(e, 6), "contexts": len(c[2]),
                   "least_m": min(m for m, _ in c[2])}
            if e <= 0:
                worst = [occ[r][i][1]["problem"] + ":" + occ[r][i][0]["id"] for i, (m, a) in enumerate(c[2]) if not m or 1 - a / m <= 0]
                row["zero_at"] = worst[:5]
            types[r].append(row)
    (HERE / "translation_types.json").write_text(json.dumps({"conventions": CONVENTIONS, "types": types}, indent=1) + "\n")
    sel = collections.Counter()
    for r, cs in types.items():
        ok = [c for c in cs if c["e"] > 0]
        drag = [c for c in ok if c["mode"] == "drag"]
        pick = max(drag or ok, key=lambda c: c["e"]) if ok else None
        sel[(pick or {}).get("mode", "NONE")] += 1
        if not drag:
            why = "; ".join(f"{c['template']}: " + (c.get("ineligible") or f"e=0 at {c.get('zero_at')}") for c in cs if c["mode"] == "drag") or "no drag template for this sort"
            print(f"{r:28} entry  ({why})")
    print(dict(sel), "board", BOARD)


if __name__ == "__main__" and "--record" not in sys.argv and "--preview" not in sys.argv:
    main()


# ---------------------------------------------------------------- the record (rule 14)
def _js(v):
    """A value as the item compiler keys it: JSON.stringify (no spaces, unicode kept)."""
    return json.dumps(v, separators=(",", ":"), ensure_ascii=False)


def _nudge(v):
    """Values near v of the same shape: a whole number moved by one, a numeral in text moved by one,
    a list with one part moved."""
    if isinstance(v, bool):
        return [not v]
    if _ints(v):
        return [v + 1, v - 1, v + 2, 0, 10 * v + 1]
    if isinstance(v, str):
        m = re.search(r"\d+", v)
        if m:
            return [v[:m.start()] + str(int(m.group()) + d) + v[m.end():] for d in (1, 2)]
        return []
    if isinstance(v, list):
        out = [[*v[:i], w, *v[i + 1:]] for i, x in enumerate(v) for w in _nudge(x)]
        return out + ([[v[1], v[0], *v[2:]]] if len(v) > 1 else [])      # two parts in the wrong order
    return []


def _right(rule, s, ins, v):
    pr = P.PRODUCTIONS[rule]
    if "check" in pr:
        try:
            return bool(pr["check"](ins, v))
        except Exception:
            return False
    return _js(v) == _js(s["result"])


def listed(rule, tpl, s, c, offer=None):
    """The responses an item offers at this commit: every option of a choice or a vocabulary, else the
    right response and wrong ones a player can make with the template (other cards, gaps, places or shown
    values for a drag; a neighbouring value for a field). Each wrong one is refused by the production."""
    ins = c["inputs"]
    if s.get("options"):
        return [_js(o) for o in s["options"]]
    if rule in VOCAB:
        return [_js(w) for w in VOCAB[rule]]
    pool = []
    if tpl == "card-drop":
        cards = P._card_left(ins) if rule == "card.put" else [x for x in ins if _ints(x)]
        pool = [[x, *s["result"][1:]] if rule == "card.put" else x for x in cards]
    elif tpl in ("gap-drop", "place-drop") and _ints(s["result"]):
        pool = list(range(max(2, s["result"] + 2)))
    elif tpl == "gap-drop" and rule == "name.periods":
        words = str(ins[0]).replace(",", " ").split()
        pool = [[" ".join(words[:k]), " ".join(words[k:])] for k in range(1, len(words))]
    elif tpl == "slot-fill":
        pool = sorted((x for x in c["shown"] if _ints(x)), key=lambda x: (x != s["result"], x))
    if offer is not None:                 # a board's detents or a tray's tiles: a wrong response is one of them
        pool = sorted(offer, key=lambda x: (abs(x - s["result"]), x))
    else:
        pool += _nudge(s["result"])
    out = [_js(s["result"])]
    for w in pool:
        if _js(w) not in out and not _right(rule, s, ins, w):
            out.append(_js(w))
            break
    return out


def commits(occ, types, R=None, families=None):
    """[problem][trace][step id] -> {size, listed}: the template's number of distinct responses at that
    commit, as the evidence counts it (candidates), and the responses an item lists (§7.18 rules 8, 9)."""
    out = {}
    for rule, rows in occ.items():
        t = types.get(rule)
        if not t:
            continue
        for s, c in rows:
            got = [x for x in candidates(rule, [(s, c)]) if x[1] == t["template"] and len(x) == 3 and x[2]]
            if not got:
                raise SystemExit(f"translate: {c['problem']} {s['id']}: template {t['template']} has no count at {rule}")
            m, _a = got[0][2][0]
            offer = None
            if t["template"] == "number-board" and R is not None:
                offer = R[rule]                               # the detents are R_T (note 78 rule 5)
            elif t["template"] == "tile-to-cell" and families is not None:
                offer = families[c["family"]]["tray"]         # the family's tray (note 79 §2.1)
            if offer is not None:
                m = len(offer)
            ls = listed(rule, t["template"], s, c, offer)
            if len(ls) < 2 or len(ls) > m:
                raise SystemExit(f"translate: {c['problem']} {s['id']} ({rule}, {t['template']}): no wrong response to list, or more listed than m")
            out.setdefault(c["problem"], {}).setdefault(str(c["trace"]), {})[s["id"]] = {"size": m, "listed": ls}
    return out


def _runs(vals):
    out = []
    for v in sorted(vals):
        if out and v == out[-1][1] + 1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return out


def _accepted(rule, ins, vals):
    """How many of vals the type accepts at the inputs ins: one (its run) or, for a check type, those its check takes."""
    pr = P.PRODUCTIONS[rule]
    if "check" in pr:
        return sum(1 for v in vals if pr["check"](ins, v))
    return 1


TRAY = list(range(10))      # a chart cell's declared language, one digit (note 80 §3; TRANSLATE.md §1)


def _trays(occ, R):
    """Each chart family's tray: the chart cell's language, 0 to 9, in every family where some type can
    take tile-to-cell (note 80 §3, decision "A chart cell's tray offers its digits, ...")."""
    trays = {}
    for r in occ:
        if any(c[1] == "tile-to-cell" for c in candidates(r, occ[r]) if len(c) == 3):
            for _, c in occ[r]:
                trays[c["family"]] = set(TRAY)
    return trays


def _rows(rule, os_, certs, Rt, resp, ins, trays, ranks):
    """The type's candidates with their evidence over every family's Θ. "e" ranks (note 78 rule 4: uniform
    on the template's responses in R_T where |R_T| >= 2); "e_declared" is rule 8's, which decides
    feasibility (a candidate with e_declared <= 0 is ineligible)."""
    rows = []
    many = Rt is not None and len(Rt) >= 2
    for c in candidates(rule, os_):
        tpl = c[1]
        if len(c) == 4 or c[2] is None:
            rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": c[3] if len(c) == 4 else "none"})
            continue
        if tpl == "number-board":
            # note 78 rule 5: one detent per value of R_T at its place-value position in two hundred charts
            if Rt is None:
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": "the type has no certified whole-number results"})
                continue
            out_ = sorted(v for v in Rt if not 0 <= v < CHARTS * 100)
            if out_:
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": f"a result in Θ, {out_[-1]:,}, is outside the board's charts 0 to {CHARTS * 100 - 1}"})
                continue
            if len(Rt) == 1:
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": "R_T has one value: one detent (rule 8: e = 0)"})
                continue
            a = max(_accepted(rule, json.loads(x), Rt) for x in ins) if ins else 1
            e8 = rank = 1 - a / len(Rt)                 # the detents are R_T: both laws are uniform on them
        elif tpl == "tile-to-cell":
            fams_ = {cx["family"] for _, cx in os_}
            if Rt is not None and not Rt <= set(TRAY):
                # rule 7(b): where the product is not a tile, no tile is correct; rule 7(d) then refuses the type
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": f"a result in Θ, {max(Rt - set(TRAY))}, is not a tile of the tray 0 to 9"})
                continue
            e8 = min(1 - max(_accepted(rule, json.loads(x), trays[f]) for x in ins) / len(trays[f]) for f in fams_)
            rank = (1 - max(_accepted(rule, json.loads(x), Rt) for x in ins) / len(Rt)) if many else e8
        else:
            e8 = evidence(c[2])
            for cert in certs.values():                  # the least over every family's Θ
                e8 = min(e8, cert["least_evidence"].get(f"{rule}|{tpl}", e8))
            rank = e8
            if many and tpl in ("number-field", "answer-field"):
                rank = 1 - max(_accepted(rule, json.loads(x), Rt) for x in ins) / len(Rt)
            elif many and f"{rule}|{tpl}" in resp:
                # responses drawn from the context (note 78 rule 4): in a family whose responses all lie in
                # R_T the declared law is rule 4's law and its least evidence stands; in one with a response
                # outside R_T the rank stage computed the least under the law uniform over the responses in
                # R_T, context by context (tools/rank.py)
                key, rank = f"{rule}|{tpl}", 2
                for fid, cert in certs.items():
                    if key not in (cert.get("responses") or {}):
                        continue
                    if set(cert["responses"][key]) - Rt:
                        if key not in ranks.get(fid, {}):
                            raise SystemExit(f"translate: {fid} {key} offers {sorted(set(cert['responses'][key]) - Rt)[:5]}, "
                                             "outside R_T, and ranks/ has no least for it: run the rank stage")
                        rank = min(rank, ranks[fid][key])
                    else:
                        rank = min(rank, cert["least_evidence"].get(key, 2))
                rank = min(rank, 1.0)
        e8, rank = math.floor(e8 * 1e6) / 1e6, math.floor(rank * 1e6) / 1e6    # never rounded up (G14)
        if e8 <= 0:
            rows.append({"mode": c[0], "template": tpl, "e": 0, "e_declared": e8, "ineligible": "e = 0 under rule 8's declared law"})
            continue
        rows.append({"mode": c[0], "template": tpl, "e": rank, "e_declared": e8, "carrier": _carrier(rule, tpl, os_)})
    return rows


def _carrier(rule, tpl, os_):
    """The response carrier a candidate shows, for note 81 rule 7's C (decision "Template selection breaks
    remaining ties by the fewest response carriers in the build"): each board, tray, option set and field
    counted once in the whole build. A board is its type's; the tray is shared; an option set is its
    options; a field is its template; a drag onto the context's own objects (cards, gaps, places, slots)
    shows no response carrier of its own."""
    if tpl == "number-board":
        return f"board:{rule}"
    if tpl == "tile-to-cell":
        return "tray"
    if tpl == "option-drop":
        opts = VOCAB.get(rule) or next((s.get("options") for s, _ in os_ if s.get("options")), [])
        return "options:" + json.dumps(sorted(map(str, opts)))
    if tpl in CONVENTIONS["field_templates"]:
        return f"field:{tpl}"
    return None


def _chart_fams():
    """The families whose traces write numbers into the chart and read the answer off it (note 79 §2)."""
    out = set()
    for f in sorted(glob.glob(str(HERE / "bank" / "*.json"))):
        q = json.load(open(f))
        for t in q.get("traces") or []:
            rules = {s.get("rule") for s in t["steps"]}
            if "pv.split" in rules and "pv.compose" in rules:
                out.add(q["family"])
    return out


CHART_FAMS = _chart_fams()
ANCHOR_CHARTS = {}            # a written anchor's one-column chart (filled by record)


def _chart_record(chart):
    """families[f].chart and .rows from the certificate's chart (note 79 §2.2): every cell drawn at every
    parameter, the given rows first, then per column its working, carry, regroup and answer cells. A
    cell's index is its product's rank in its column and row, in trace order."""
    cells = []
    for c in range(chart["columns"]):
        for i in range(chart["given_rows"]):
            cells.append({"id": f"c{c}-given-{i}", "column": c, "row": "given", "index": i})
        for row in ("working", "carry", "regroup", "answer"):
            for i in range(chart["cells"].get(f"{c}|{row}", 0)):
                cells.append({"id": f"c{c}-{row}-{i}", "column": c, "row": row, "index": i})
    return {"columns": chart["columns"], "given_rows": chart["given_rows"], "cells": cells}, chart["rows"]


def _bounds(q, fam_types, trays, R, types):
    """The bounds table of one item (note 79 §2.2, review 9 EE1): the drag-carried values the item can
    show (its givens' whole numbers, its tray's tiles, its boards' detents) and, per production of a drag
    type the item's traces use, every tuple of those values within the production's bounds with its run.
    A tuple over the pool that is not listed is outside the bounds."""
    import itertools
    pool = set()
    flat_ints(q.get("givens", {}), pool)
    pool = {v for v in pool if _ints(v)}
    pool |= trays.get(q["family"], set())
    for r in fam_types:
        if types.get(r, {}).get("template") == "number-board":
            pool |= R.get(r, set())
    pool = sorted(pool)
    out, skipped = {}, []
    for r in sorted(fam_types):
        t = types.get(r) or {}
        pr = P.PRODUCTIONS[r]
        if t.get("mode") != "drag" or pr.get("role") == "choose" or "in_bounds" not in pr:
            continue
        k = pr.get("arity")
        if not k or len(pool) ** k > 200_000:
            skipped.append(r)
            continue
        rows = []
        for ins in itertools.product(pool, repeat=k):
            v = list(ins)
            try:
                ok = bool(pr["in_bounds"](v))
            except Exception:
                ok = False
            if ok:
                rows.append([v, pr["run"](v) if "run" in pr else None])
        out[r] = rows
    return {"pool": pool, "productions": out, "not_tabulated": skipped}


def _rule6(ct, occ, R, layouts, chk, fams, families):
    """Note 80 rule 6 (decision "A chart cell's tray offers its digits, and a faster drag of equal evidence
    dominates"), for the one pair of drags whose worst-case inspected items the note derives: a type's
    number board against the tray. Both are one drag per commit. In family f the board build's bound
    exceeds the tray build's by n_t + r - 11, with n_t the types the tray serves in f (this type included)
    and r = |R_T|. Where the difference is positive in every family of the type (so at every commit), the
    board is infeasible; where it is negative in every family, the tray is; a tie in any family leaves both.
    n_t depends on what the other types select, so the selection is repeated until nothing changes. Every
    other pair of drags is left to rule 11 (no worst-case count is derived for it)."""
    while True:
        best = chk.joint_best(ct, layouts, sorted(occ), list(fams) + sorted(f for f in families if f.startswith("step:")))
        if not best or best == "too many":
            return
        _, bt, _ = best
        tile_in = {}
        for r, os_ in occ.items():
            if bt[r]["template"] == "tile-to-cell":
                for _, c in os_:
                    tile_in.setdefault(c["family"], set()).add(r)
        changed = False
        for r in sorted(occ):
            rows = {c["template"]: c for c in ct[r]}
            b, t = rows.get("number-board"), rows.get("tile-to-cell")
            if not b or not t or "ineligible" in b or "ineligible" in t:
                continue
            fams_ = {c["family"] for _, c in occ[r]}
            diff = [len(tile_in.get(f, set()) | {r}) + len(R[r]) - 11 for f in fams_]
            if all(d > 0 for d in diff) and t["e"] >= b["e"]:
                b.update(e=0, ineligible=f"note 80 rule 6: the tray inspects fewer items at every commit (board minus tray {min(diff)} or more)")
                changed = True
            elif all(d < 0 for d in diff) and b["e"] >= t["e"]:
                t.update(e=0, ineligible=f"note 80 rule 6: the board inspects fewer items at every commit (board minus tray {max(diff)} or less)")
                changed = True
        if not changed:
            return


def record(only=None, out=None):
    """translation.json: the conventions, every type's candidates with their evidence over the whole
    of every family's Θ (the certificates), the selection by procedure/check.py's own joint rule,
    the family layouts and their certificates.

    only: one family, for a preview (decision "A family's items can be previewed without a pipeline
    run"): the record of that family alone, its own types selected jointly over it, written to out."""
    import csv, importlib.util
    spec = importlib.util.spec_from_file_location("check", HERE.parent.parent.parent / "procedure" / "check.py")
    chk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(chk)
    sys.path.insert(0, str(HERE / "tools"))
    import catalog as C

    with open(HERE / "domain" / "items.csv", newline="") as f:
        fams = sorted({r["family"] for r in csv.DictReader(f) if r["in_scope"] == "yes"})
    if only:
        fams = [only]
    certs = {}
    for fid in fams:
        p = HERE / "certificates" / f"{fid}.json"
        if p.exists():
            certs[fid] = json.loads(p.read_text())
    occ = contexts() if not only else contexts_of(
        q for q in (json.load(open(f)) for f in sorted(glob.glob(str(HERE / "bank" / "*.json")))) if q["family"] == only)
    # R_T: each type's certified whole-number results, the union over the certificates (note 78 §7.1)
    R = {}
    for cert in certs.values():
        for rule, v in (cert.get("results") or {}).items():
            R.setdefault(rule, set()).update(x for lo, hi in v for x in range(lo, hi + 1))   # stored as runs
    # the rank stage's least ranking e where a family's responses leave R_T (note 78 rule 4; tools/rank.py)
    ranks = {}
    for p in sorted((HERE / "ranks").glob("*.json")):
        rk = json.loads(p.read_text())
        if rk.get("failures"):
            raise SystemExit(f"translate: the rank stage refused {p.stem}: {rk['failures'][:3]}")
        ranks[p.stem] = rk["rank"]
    resp = {}
    for cert in certs.values():
        for k, v in (cert.get("responses") or {}).items():
            resp.setdefault(k, set()).update(v)
    chk_in = {}
    for rule, os_ in occ.items():
        for _, c in os_:
            chk_in.setdefault(rule, set()).add(json.dumps(c["inputs"], sort_keys=True, default=str))
    for cert in certs.values():
        for rule, ins in (cert.get("check_inputs") or {}).items():
            chk_in.setdefault(rule, set()).update(json.dumps(x, sort_keys=True, default=str) for x in ins)
    trays = _trays(occ, R)
    ct = {}
    for rule in sorted(occ):
        ct[rule] = _rows(rule, occ[rule], certs, R.get(rule), resp, chk_in.get(rule, set()), trays, ranks)
    layouts, families = {}, {}
    DOMAIN_FAMS = {f["id"]: f for f in json.loads((HERE / "domain" / "families.json").read_text())}
    for fid in fams:
        cls = C.FAMILIES[fid]
        story = "story" in cls.givens
        cert = certs.get(fid)
        ok = bool(cert) and cert["failures"] == 0
        if cert and cert.get("method") == "proof":
            # proofs/<family>.md over its cells (the draw's argument combinations); tools/prove.py replays
            # each cell and checks the tables the proof cites
            # The cells are construct.cells_from_cuts with a cut at every inner value of every declared
            # parameter (note 56 §5 item 6): one box per argument combination, covering and disjoint by
            # construction. Each box's proof and replays are the proof certificate's for that combination.
            sys.path.insert(0, str(HERE.parent.parent.parent / "procedure"))
            import construct  # noqa: E402
            fam = {**DOMAIN_FAMS[fid], "id": fid}
            dom = construct.param_domain(fam)
            cuts = {k: sorted(v)[1:] for k, v in dom.items()}
            by_box = {json.dumps(c["box"], sort_keys=True): c for c in cert["cells"]}
            cells = []
            for b in construct.cells_from_cuts(fam, cuts):
                pc = by_box.get(json.dumps(b["representative"], sort_keys=True))
                if pc is None:
                    raise SystemExit(f"{fid}: the proof has no cell for {b['representative']}")
                cells.append({**b, "instance": pc["representative"], "proof": cert["proof"], "replays": pc["replays"]})
            if len(cells) != len(cert["cells"]):
                raise SystemExit(f"{fid}: the proof's cells are not the declared argument combinations")
            support = {"method": "cells", "cuts": cuts, "cells": cells}
        else:
            # the whole support at every parameter value enumerated (tools/certify.py)
            import certify as CE
            support = {"method": "enumerated", "thetas": CE.grid(cls), "certificate": f"procedure/certificates/{fid}.json",
                       "instances": (cert or {}).get("instances")}
        if cert:
            support["bank"] = cert.get("bank")
        if getattr(cls, "restricted", None):
            # a draw that corrects the source family and so loses part of its support (LOG item 82)
            support.update(restricted=True, **cls.restricted)

        status = "certified" if ok else "outstanding"
        charted = fid in CHART_FAMS
        layouts[fid] = [
            ({"id": "rack", "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": (cert or {}).get("instances", 0), "auxiliary_families": 0}
             if not charted else
             {"id": "rack", "feasible": False, "why": "the traces write the numbers into the place-value chart and read the answer off it; "
                                                      "an unlabelled place per product drops the chart the method carries forward (rule 10; note 79 §2)"}),
            {"id": "statement-with-fields", "feasible": False, "why": "its givens are tokens of text and every commit a result field (§7.18 rule 13)"},
        ]
        if charted:
            if not (cert or {}).get("chart"):
                raise SystemExit(f"translate: {fid} writes a chart but its certificate records none (run the certify stage)")
            layouts[fid].append({"id": "chart", "requires": {}, "medium_commits": 0, "sentences": 1,
                                 "cert_cost": (cert or {}).get("instances", 0), "auxiliary_families": 0})
        families[fid] = {
            "layout": ("the givens in their public order on a neutral rack: numbers as number-cards, pictures as figures"
                       + (", each clause of the story as a phrase-card holding its numbers as number-cards" if story else "")
                       + "; the goal as one sentence; an empty, unlabelled place for each product"),
            "layout_id": "rack",
            # ✓_G (rule 1): the final response decoded and checked, including the required scored work. The
            # player commits every step (decision 2026-11-24), so the scored work is every step of one
            # stored method; a route succeeds when it completes one, and is irredundant when it contains no
            # other method (LOG item 86).
            "success": f"the final answer accepted by the checker {cls.checker!r}, and every step of one stored method committed",
            # status "certified" is the parameter certificate of rule 12 (§6 items 1-3 and 5); that the
            # admitted routes conform to the stored methods (§6 item 4) is gates G10 and G16, at step 6
            "support": {"status": status, "covers": "rule 12: totality, correctness, evidence and largest results over Θ; "
                        "route conformance is gates G10 and G16 (P step 6)", **support},
        }
    # The written anchors (§7.3 step 4; tools/split_anchor.py): family step:<production>, one problem
    # each, the single step with the inputs it had on a sampled trace. Θ is that one instance, so the
    # support is enumerated by the bank's own step-checked trace, and its (type, template) evidence is
    # already in the source family's certificate, which counts the same step on the same inputs.
    for p in ([] if only else sorted((HERE / "bank").glob("anchor-*.json"))):
        q = json.loads(p.read_text())
        fid = q["family"]
        sk = anchor_source_key(q)
        layouts[fid] = [
            ({"id": "rack", "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": 1, "auxiliary_families": 0} if not sk else
             {"id": "rack", "feasible": False, "why": "the step's product has a chart cell in the trace it was written from; its layout is "
                                                      "that chart cut to the step's column (rule 10; note 79 §2.1)"}),
            {"id": "statement-with-fields", "feasible": False, "why": "its givens are tokens of text and every commit a result field (§7.18 rule 13)"},
        ]
        if sk:
            src = q["numbers"].split("the inputs of ", 1)[1].split(" step ", 1)[0]
            scert = certs.get(json.loads((HERE / "bank" / f"{src}.json").read_text())["family"]) or {}
            row = (scert.get("chart") or {}).get("rows", {}).get(CH.key_str(sk)) or CH.FIXED_ROW.get(sk[1], "working")
            ANCHOR_CHARTS[fid] = ({"given_rows": 1, "columns": 1, "cells": {f"0|{row}": 1}, "rows": {CH.key_str((0, sk[1], 0)): row}},
                                  {CH.key_str((0, sk[1], 0)): row})
            layouts[fid].append({"id": "chart", "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": 1, "auxiliary_families": 0})
        families[fid] = {
            "layout": "the givens in their public order on a neutral rack: numbers as number-cards; the goal as one sentence; "
                      "an empty, unlabelled place for the product",
            "layout_id": "rack",
            "success": "the one step committed and accepted by its production",
            "support": {"status": "certified", "method": "enumerated", "instances": 1, "anchor": q["id"],
                        "certificate": f"procedure/bank/{p.name} (its one instance, step-checked when written)",
                        "covers": "rule 12 over a one-instance Θ: the stored trace is step-checked (totality, correctness); "
                                  "its evidence and result occur at the same step of the sampled problem it was written from"},
        }
    # Registry equivalences (note 35 L1: aliases only under declared equivalences), read by procedure/dag.py
    for fid, (canon, why) in ({} if only else getattr(P, "SAME_TASK", {})).items():     # declared in productions.py (kernel)
        families[fid]["same_task"] = canon
        families[fid]["why"] = why
    rules = sorted(occ)
    _rule6(ct, occ, R, layouts, chk, fams, families)
    best = chk.joint_best(ct, layouts, rules, list(fams) + sorted(f for f in families if f.startswith("step:")))
    types, bounds = {}, {}
    if best and best != "too many":
        _, bt, bl = best
        types = {r: {"mode": bt[r]["mode"], "template": bt[r]["template"], "min_evidence": bt[r]["e"]} for r in rules}
        # the selected layout; a chart family's cells, rows and tray (note 79 §§2.1-2.2)
        fam_types = {}
        for r, os_ in occ.items():
            for _, c in os_:
                fam_types.setdefault(c["family"], set()).add(r)
        for f, l in bl.items():
            families[f]["layout_id"] = l["id"]
            if l["id"] == "chart" and f in ANCHOR_CHARTS:
                ch, rows_ = ANCHOR_CHARTS[f]
                families[f]["layout"] = "one column of the place-value chart: the step's input written in, and the cell of its product; the family's tray"
                families[f]["chart"], families[f]["rows"] = _chart_record(ch)[0], rows_
                families[f]["tray"] = TRAY if any(types[r]["template"] == "tile-to-cell" for r in fam_types.get(f, ())) else []
            elif l["id"] == "chart":
                families[f]["layout"] = ("the place-value chart: a column per place, the givens written in as rows, a working, carry, "
                                         "regroup and answer cell per column as many as Θ needs, all drawn from the start; the "
                                         "family's tray of tiles; the goal as one sentence")
                families[f]["chart"], families[f]["rows"] = _chart_record(certs[f]["chart"])
                families[f]["tray"] = TRAY if any(types[r]["template"] == "tile-to-cell" for r in fam_types.get(f, ())) else []
        # what each family's selected build puts on the canvas, in 44-px cells (review 10 FF3): each board's
        # detents, the chart's cells, the tray's tiles and the option chips of its option-drop types. The
        # givens are not counted (no drawing convention for cards and figures), so this is a lower bound.
        for f in families:
            ts = fam_types.get(f, set())
            boards = {r: len(R.get(r, ())) for r in ts if types[r]["template"] == "number-board"}
            chips = {r: len(VOCAB.get(r) or next((x.get("options") or [] for x, _ in occ[r]), [])) for r in ts
                     if types[r]["template"] == "option-drop"}
            cells = len(families[f].get("chart", {}).get("cells", []))
            need = sum(boards.values()) + cells + len(families[f].get("tray", [])) + sum(chips.values())
            families[f]["canvas"] = {"board_detents": dict(sorted(boards.items())), "chart_cells": cells,
                                     "tray_tiles": len(families[f].get("tray", [])), "option_chips": sum(chips.values()),
                                     "cells_needed_lower_bound": need, "canvas_cells": BOARD,
                                     "uncounted": "the givens' cards and figures (no drawing convention declared)"}
        over = sorted(f for f, v in families.items() if v["canvas"]["cells_needed_lower_bound"] > BOARD)
        if over:
            # fitting the declared canvas is part of rule 11's feasibility (rule 10; review 10 FF3): the selected
            # build is infeasible in these families, so the selection must search builds with the fit as a constraint
            raise SystemExit(f"translate: the selected build does not fit the canvas in {over} "
                             f"({[families[f]['canvas']['cells_needed_lower_bound'] for f in over]} cells of {BOARD})")
        trays_sel = {f: set(v.get("tray", [])) for f, v in families.items()}
        for p in sorted((HERE / "bank").glob("*.json")):
            q = json.loads(p.read_text())
            if only and q["family"] != only:
                continue
            bounds[q["id"]] = _bounds(q, fam_types.get(q["family"], set()), trays_sel, R, types)
    rec = {"conventions": CONVENTIONS, "media": [], "types": types, "families": families,
           "candidates": {"types": ct, "layouts": layouts}, "columns": {}, "commits": commits(occ, types, R, families),
           # R_T per type, as runs [[lo, hi], ...] (note 78 §7.1)
           "results": {r: _runs(v) for r, v in sorted(R.items())}}
    dest = pathlib.Path(out) if out else HERE
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "translation.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=str) + "\n")
    # the bounds table, per item, beside the record (note 79 §2.2; read by the item compiler and the session)
    (dest / "bounds.json").write_text(json.dumps(bounds, separators=(",", ":")) + "\n")
    entry = sorted(r for r, t in types.items() if t["mode"] == "entry")
    print(f"{len(types)} types: {len(types) - len(entry)} drag, {len(entry)} entry; "
          f"{sum(1 for f in families.values() if f['support']['status'] == 'certified')} of {len(families)} families certified")
    return rec


if __name__ == "__main__" and "--record" in sys.argv:
    record()


def preview(fid, out):
    """One family's record from the current inputs (decision "A family's items can be previewed without a
    pipeline run"): its certificate is made first (tools/certify.py, or tools/prove.py for a family with a
    written proof), then its record alone is written to out/translation.json and out/bounds.json. Run only
    by `pipeline.py preview`, in a scratch copy, so nothing reaches the repository or the ledger."""
    sys.path.insert(0, str(HERE / "tools"))
    import prove as PR
    import certify as CE
    rec = PR.prove(fid) if fid in PR.PROOFS else CE.certify(fid)
    if rec["failures"]:
        raise SystemExit(f"preview: {fid}'s certificate fails: {rec['failed'][:3]}")
    record(only=fid, out=out)


if __name__ == "__main__" and "--preview" in sys.argv:
    i = sys.argv.index("--preview")
    preview(sys.argv[i + 1], sys.argv[i + 2])
