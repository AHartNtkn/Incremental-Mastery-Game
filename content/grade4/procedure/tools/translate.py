"""P step 4, Translate (note 15 §7.18; resolution of problem 38): part 1, the step types.

Publishes the instrument conventions (§7.18 rule 6) and, for every step type in the traces, the
candidate templates with their evidence e = 1 − s − g at every required commit context of the bank
(rules 7–9), under the default laws: the able responder always gives a legal correct response
(s = 0); the blind responder is uniform on the distinct semantic responses the template can
produce, one physical target per response (g = a/m). The selection itself (rule 11) is made by
`procedure/check.py`'s joint rule on the recorded candidates; every candidate is a drag (§7.18
rule 8). See content/grade4/TRANSLATE.md for the conventions' sources and each template's law.

Run from content/grade4/procedure: python3 tools/translate.py  (writes translation_types.json)
"""
import collections, glob, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import productions as P  # noqa: E402
sys.path.insert(0, str(HERE / "tools"))
import chart as CH  # noqa: E402
import bindings as BI  # noqa: E402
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
        "option-drop": {"pick": "the step's input carriers, as one ordered group", "drops": "one option-chip of the type's vocabulary",
                        "snap": "the chip under the pointer at release", "effects": "the chip's word is written as the product"},
        "number-board": {"pick": "the step's input carriers, as one ordered group",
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
        "number-field": {"language": f"whole numbers written with at most {DIGITS} digits", "editor": "digit tiles placed in the box, the last one taken back, enter", "parse": "integer"},
        # the place labels are part of the declared chart (note 79 §3), lowest place first, in the words the
        # stored reasons use (tools/teacher.py PLACE)
        "chart-field": {"language": "one digit 0-9 in each place of the chart", "editor": "digit tiles placed in each cell, enter", "parse": "digits, lowest place first",
                        "places": list(_PLACE)},
        "fraction-field": {"language": f"numerator over denominator, each at most {DIGITS} digits", "editor": "digit tiles placed in each box, enter", "parse": "[n, d]"},
        "decimal-field": {"language": "0 or more digits, a point, one or two digits", "editor": "digit tiles and a point tile placed in the box, enter", "parse": "decimal string"},
        "count-unit-field": {"language": f"a count of at most {DIGITS} digits and the unit word tenths or hundredths", "editor": "digit tiles in the count box and one of two unit tiles, enter", "parse": "[n, unit]"},
        "pair-field": {"language": f"two whole numbers of at most {DIGITS} digits", "editor": "digit tiles placed in each box, enter", "parse": "[a, b]"},
        "equation-field": {"language": "numbers, one letter and the signs + − × ÷ =", "editor": "number, sign and letter tiles placed in the box, enter", "parse": "equation string"},
        "relation-field": {"language": "one relation word of the relation vocabulary and its quantities in role boxes", "editor": "one relation-word tile and digit tiles in the role boxes, enter", "parse": "the role list"},
        "answer-field": {"language": f"one box per part of the answer, each holding a number of at most {DIGITS} digits, a fraction, a decimal, a word of the item's vocabulary or an equation", "editor": "the tiles of those fields, one box per part, enter", "parse": "the list of parts"},
        "word-field": {"language": "one word or phrase of the type's vocabulary", "editor": "one tile per word of the vocabulary, placed in the box, enter", "parse": "string"},
    },
    # The pick and drop law of each template as data (note 69 §4 rule 1, §5): a binding (the carriers a
    # commit picks, and where it drops) is legal exactly when it satisfies the template's law.
    "law_grammar": {
        # note 104 (H), decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures"
        "pick.binds": {"ports": "an ordered group of visible carriers, one per input port of the step type in its signature's "
                                "order, each holding a value of the port's declared sort (productions.py PORTS, "
                                "construct.fits on the values). At single-input and bounded ports every sort-respecting "
                                "assignment is legal, so one carrier may fill several ports ((H), note 104 §4). At a `*` "
                                "port the carriers are pairwise distinct, at most the display's carriers of its sort (an "
                                "undecided interim; its size bound is research, note 104 §5). On a mixed signature (two "
                                "ports of one sort, one of them taking a list) no law is stated, and no candidate binding "
                                "its ports is eligible (note 104 §1)",
                       "one": "one visible carrier whose value is of the sort of the step type's first port"},
        "pick.order": {"ordered": "the group is a sequence: a click appends a carrier, a carrier may be in it twice, and "
                                  "the commit is the step whose input occurrences are the group in port order"},
        "pick.state": {"any": "any visible carrier", "unplaced": "a carrier not yet dropped into a place of the item",
                       "tray": "a tile of the item's tray (it is never used up)"},
        "drop.on": "the carrier template every drop target is",
        "drop.among": {"vocabulary": "the option-chips of the step type's vocabulary (its options)",
                       "board": "the detents of the step type's number board",
                       "cell-of-product": "the empty chart-cell of a product, which names the step (tools/chart.py place_of)",
                       "empty-product": "an empty product place of the item",
                       "gaps-of-row": "the row-gaps of the row the step's other ports are bound to",
                       "places-of-chart": "the place labels of the chart holding the picked digit's number"},
        "field": "a field template has no drop: its pick binds the step type's ports; the response is built from tiles placed in its boxes",
    },
    "laws": {
        "option-drop": {"pick": {"binds": "ports", "order": "ordered", "state": "any"}, "drop": {"on": "option-chip", "among": "vocabulary"}},
        "number-board": {"pick": {"binds": "ports", "order": "ordered", "state": "any"}, "drop": {"on": "board-detent", "among": "board"}},
        "card-drop": {"pick": {"binds": "one", "state": "unplaced"}, "drop": {"on": "answer-slot", "among": "empty-product"}},
        "gap-drop": {"pick": {"binds": "one", "state": "unplaced"}, "drop": {"on": "row-gap", "among": "gaps-of-row"}},
        "place-drop": {"pick": {"binds": "one", "state": "any"}, "drop": {"on": "digit-cell", "among": "places-of-chart"}},
        "slot-fill": {"pick": {"binds": "one", "state": "any"}, "drop": {"on": "answer-slot", "among": "empty-product"}},
        "tile-to-cell": {"pick": {"binds": "one", "state": "tray"}, "drop": {"on": "chart-cell", "among": "cell-of-product"}},
        **{f: {"pick": {"binds": "ports", "order": "ordered", "state": "any"}, "drop": None}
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
FIGURE_NAMES = ["point", "line", "line segment", "ray", "angle"]          # the named figures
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
# is eligible. Each is a written form the subject uses: numerals and expanded form, the chart,
# fractions, decimals, equations.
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


# the skill side's handoff (procedure/definitions.py, procedure/tasks.md §3): each step posed alone, with the
# family of the trace it was written from and its key there; the problem side never reads that trace
DEFS = json.loads((HERE.parent / "skills.json").read_text())


def source_key(rule, kind="trace"):
    """A step posed alone whose step has a chart cell in the trace it was written from: its layout is that
    chart cut to the step's column (note 79 §2.1). The step's key there under `kind` (note 101 Rule K), or
    None (skills.json, written by grade 4's tools/definitions_hook.py)."""
    k = ((DEFS["steps"].get(rule) or {}).get("source_key") or {}).get(kind)
    return tuple(k) if k else None


def source_family(rule):
    return (DEFS["steps"].get(rule) or {}).get("source_family")


def anchor_source_key(q):
    """The trace key of a posed problem that is one step alone (its `written_anchor`), or None."""
    return source_key(q["written_anchor"]) if q.get("written_anchor") else None


def contexts_of(problems):
    """Every occurrence of every step type in the given problems ({id, givens, traces}), with its
    resolved inputs and what the trace has shown before it (the givens and every earlier product)."""
    occ = collections.defaultdict(list)
    for q in problems:
        g = q.get("givens", {})
        walked = []
        for t in q.get("traces") or []:
            steps = []
            walk(t["steps"], steps, q)
            walked.append(steps)
        bind = BI.annotate(q, [[s for s, _ in steps] for steps in walked])
        for ti, t in enumerate(q.get("traces") or []):
            steps = walked[ti]
            results, placed, row, taken, written = {}, [], 0, 0, []
            # the chart (note 79 §2): a trace that writes numbers into it and reads its answer off it
            chart = any(s["rule"] == "pv.split" for s, _ in steps) and any(s["rule"] == "pv.compose" for s, _ in steps)
            keys = CH.place_of([[s for s, _ in steps]])[0] if chart else {}
            sk = anchor_source_key(q)
            if sk:                       # a written anchor of a chart step: one column, the step's own cell
                chart, keys = True, {steps[0][0]["id"]: (0, sk[1], 0)}
            shown = set()
            flat_ints(g, shown)
            for s, _ in steps:
                ins = [resolve(r, g, results) for r in s["inputs"]]
                ctx = {"problem": q["id"], "trace": ti, "id": s["id"], "givens": g, "inputs": ins, "placed": list(placed), "row": row, "taken": taken, "written": list(written), "shown": set(shown),
                       "family": q.get("family"), "chart": chart, "key": keys.get(s["id"]), "bind": bind[(ti, s["id"])]}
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
    """Every step occurrence in the problems the game poses: every skill's problems (tools/problems.py)."""
    import problems as PR
    return contexts_of(PR.posed())


def _ints(x):
    return isinstance(x, int) and not isinstance(x, bool)


# The published `ports` pick law (decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on
# unmixed signatures"; note 104 §§3-5): the reading tools/bindings.py counts and decodes it by.
PORTS_LAW = "H"
# The reasons a `ports` candidate is ineligible at one context, which the certify stage records over Θ
BINDING_REFUSALS = ("rule 7(a):", "note 104 §1:")


def candidates(rule, occ):
    """Each candidate: (mode, template, m-and-a per context, or a reason it is not eligible). Under a `ports`
    law (note 104's (H), PORTS_LAW) the counts take in the binding alternatives (note 69 §4 rule 4, note
    100 §3): m is the legal groups times the responses, and a sums, over the bindings of the type's enabled
    steps on the alive methods, the responses each accepts. A `ports` candidate is ineligible where no law
    is stated (a mixed signature, note 104 §1) and where a context's own binding is not a legal ordered
    group, so the pick does not decode to the step's input occurrences (rule 7(a))."""
    out = []
    mixed = BI.mixed(rule)
    for c in _candidates(rule, occ):
        if len(c) != 3 or not c[2] or CONVENTIONS["laws"][c[1]]["pick"]["binds"] != "ports":
            out.append(c)
            continue
        if mixed:
            out.append((c[0], c[1], None, "note 104 §1: no ports law is stated on a mixed signature (two ports of one sort, "
                                          f"one of them taking a list): {[[t[0] for t in toks] for toks in mixed]}"))
            continue
        bad = next(((s, ctx) for s, ctx in occ
                    if not BI.decodes(rule, ctx["bind"]["own"], ctx["inputs"], PORTS_LAW)), None)
        if bad is not None:
            out.append((c[0], c[1], None, f"rule 7(a): step {bad[0]['id']}'s binding {bad[1]['bind']['own']} is not a legal "
                                          f"ordered group under ({PORTS_LAW}), so the pick does not decode to its inputs"))
            continue
        ms = []
        for (m, a), (s, ctx) in zip(c[2], occ):
            b = BI.count(rule, ctx["bind"]["sorts"], None, PORTS_LAW)
            acc = 0
            for o, ins in ctx["bind"]["accept"]:
                if o is s:
                    acc += a
                else:
                    oc = dict(ctx, inputs=ins, id=o["id"])
                    got = [x for x in _candidates(rule, [(o, oc)]) if x[1] == c[1] and len(x) == 3 and x[2]]
                    acc += got[0][2][0][1] if got else 1
            ms.append((m * max(b, 1), acc))
        out.append((c[0], c[1], ms))
    return out


def _candidates(rule, occ):
    pr = P.PRODUCTIONS[rule]
    res = [s["result"] for s, _ in occ]
    out = []

    def const(m, a=1):
        return [(m, a)] * len(occ)

    # A field (number-field, word-field, relation-field, ...) is built from tiles the player drags into its
    # box: digits, and the signs and words the subject's results for that template use (no text input,
    # The project lead 2026-12-01; interfaces ItemView). Its count is its language.
    # decisions: the trace's options, picked by dropping the operands on the option's chip
    if pr.get("role") == "choose":
        m = len(occ[0][0].get("options") or [])
        out.append(("drag", "option-drop", const(m)))
        out.append(("drag", "word-field", const(m)))
        return out
    if rule in VOCAB:
        m = len(VOCAB[rule])
        out.append(("drag", "option-drop", const(m)))
        out.append(("drag", "word-field", const(m)))
        return out
    if rule in WRITTEN:
        tpl = WRITTEN[rule]
        out.append(("drag", tpl, [field_m(tpl, s) for s, _ in occ]))
        out.append(("drag", "number-board", None, "the assessed act is writing the form; a board of finished values gives a recognition response (resolution §3 (c)–(d))"))
        return out
    if rule == "copy":                     # base: drag a value to a place; any value shown can be dragged there
        out.append(("drag", "slot-fill", [(len(c["shown"]), 1) for _, c in occ]))
        return out
    if rule == "ans.state":                # base: the answer's parts written in the answer boxes, committed once
        out.append(("drag", "answer-field", const(10 ** DIGITS)))
        out.append(("drag", "slot-fill", None, "some answers have two or more parts, and one drop places one; one template serves every occurrence (rule 7d)"))
        return out
    if rule == "card.put":                 # drag one of the cards not yet placed onto this place
        # the cards not yet placed are among its inputs (P._card_left), so a written anchor shows them too
        # (a card equal to the one placed is an equally right response)
        out.append(("drag", "card-drop", [(len(P._card_left(c["inputs"])), P._card_left(c["inputs"]).count(c["inputs"][0])) for _, c in occ]))
        out.append(("drag", "number-field", const(10 ** DIGITS)))
        return out
    if rule in ("card.largest_left", "card.smallest_left"):   # drag the card from those not yet tried
        out.append(("drag", "card-drop", [(len(set(c["inputs"])), 1) for _, c in occ]))
        out.append(("drag", "number-field", const(10 ** DIGITS)))
        return out
    if rule == "pv.place_of":              # drop the digit on one of its number's place labels
        out.append(("drag", "place-drop", [(len(c["inputs"][0]), 1) for _, c in occ]))
        out.append(("drag", "word-field", const(7)))
        return out
    if rule == "name.periods":             # drop the divider in one of the gaps between the name's words
        words = lambda c: len(str(c["inputs"][0]).replace(",", " ").replace("-", " ").split())
        out.append(("drag", "gap-drop", [(words(c) - 1, 1) for _, c in occ]))
        # the field's language is the name's own words: type the word the thousands period ends on (the
        # last word means no split); no other response is in the field's vocabulary (review 23 L-1)
        out.append(("drag", "word-field", [(words(c), 1) for _, c in occ]))
        return out
    if rule == "ord.next":                 # drag the number that comes next from those not yet written
        def n_items(c):
            g = c["givens"]
            return len([k for k, v in g.items() if _ints(v)]) if any(_ints(v) for v in g.values()) else len(g.get("in", []))
        out.append(("drag", "card-drop", [(n_items(c) - c["taken"], 1) for _, c in occ]))
        out.append(("drag", "number-field", const(10 ** DIGITS)))
        return out
    if rule == "ord.place":                # drop the item in a gap of the row built so far
        # the row is among the step's inputs (P._place_gap): a row of L has L + 1 gaps
        out.append(("drag", "gap-drop", [(P._place_gap(c["inputs"])[1] + 1, 1) for _, c in occ]))
        out.append(("drag", "number-field", const(10 ** DIGITS)))      # the gap's number
        return out
    if all(_ints(r) for r in res) and all(c["chart"] and c["key"] is not None for _, c in occ):
        # every occurrence's product has a chart cell (rule 7(d); note 79 §2.1): drop a tile of the tray on it.
        # Here m is the type's own results on the bank; the record sets the family's tray from R_T.
        tray = len({r for r in res})
        out.append(("drag", "tile-to-cell", [(max(tray, 2), sum(1 for v in set(res) if pr["check"](c["inputs"], v)) if "check" in pr else 1)
                                              for _, c in occ]))
    if "check" in pr and all(_ints(r) for r in res):     # any of several responses is right: count them
        ms = [(BOARD, accepted_in(rule, c["inputs"], 0, BOARD)) for _, c in occ]
        if max(res) < BOARD:
            out.append(("drag", "number-board", ms))
        # the field's language is every numeral of up to DIGITS digits: its accepted count is taken over all of it
        out.append(("drag", "number-field", [(10 ** DIGITS, max(1, accepted_in(rule, c["inputs"], 0, 10 ** DIGITS))) for _, c in occ]))
        return out
    if all(_ints(r) for r in res):
        hi = max(res)
        if hi < BOARD:
            out.append(("drag", "number-board", const(BOARD)))
        else:
            out.append(("drag", "number-board", None, f"a required output, {hi:,}, is beyond the board's {BOARD} detents"))
        out.append(("drag", "number-field", const(10 ** DIGITS)))
        return out
    if rule in ("dec.read", "dec.read_model"):
        out.append(("drag", "count-unit-field", const(2 * 10 ** DIGITS)))
        out.append(("drag", "number-board", None, "the response has two parts, a count and a unit; one drop gives one"))
        return out
    if rule in ("fac.one", "fac.recall_pair"):
        out.append(("drag", "pair-field", const(10 ** (2 * DIGITS))))
        out.append(("drag", "number-board", None, "the response is a pair; one drop gives one value"))
        return out
    if rule.startswith("rel.") or rule == "geo.rect_sides":
        out.append(("drag", "relation-field", const(len(RELS) * 10 ** DIGITS)))
        out.append(("drag", "slot-fill", None, "the quantities must be put in roles and the relation named; one drag places one value"))
        return out
    if rule in ("ord.by_digit", "ord.by_places"):
        k = [len(s["result"]) for s, _ in occ]
        out.append(("drag", "number-field", [(10 ** n, 1) for n in k]))      # a rank digit per item
        out.append(("drag", "gap-drop", None, "each item is ranked; one drop ranks one item"))
        return out
    raise SystemExit(f"translate: no template class for {rule} (results {res[:3]})")


def accepted_in(rule, ins, lo, hi):
    """How many whole numbers in [lo, hi) a check type accepts at the inputs ins, from the production's
    accepted_runs, which are reproduced against its check on the board and at each run's ends; a check type
    with whole-number responses and no accepted_runs is refused (a field's count must cover its language)."""
    pr = P.PRODUCTIONS[rule]
    if "accepted_runs" not in pr:
        raise SystemExit(f"translate: {rule} is a check type with whole-number responses but states no accepted_runs (productions.py)")
    runs = pr["accepted_runs"](ins)
    inside = lambda v: any(a <= v and (b is None or v <= b) for a, b in runs)
    probe = set(range(BOARD + 1)) | {x for a, b in runs for x in (a - 1, a, a + 1) + ((b - 1, b, b + 1) if b is not None else (10 ** DIGITS - 1,)) if x >= 0}
    for v in sorted(probe):
        if bool(pr["check"](ins, v)) != inside(v):
            raise SystemExit(f"translate: {rule}'s accepted_runs {runs} disagree with its check at {v} (inputs {ins})")
    return sum(max(0, min(hi, (b + 1) if b is not None else hi) - max(lo, a)) for a, b in runs)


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
            print(f"{r:28} NO DRAG TEMPLATE  ({why})")
    print(dict(sel), "board", BOARD)


if __name__ == "__main__":
    main()

def _accepted(rule, ins, vals):
    """How many of vals the type accepts at the inputs ins: one (its run) or, for a check type, those its check takes."""
    pr = P.PRODUCTIONS[rule]
    if "check" in pr:
        return sum(1 for v in vals if pr["check"](ins, v))
    return 1
