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

# ---------------------------------------------------------------- the instrument (rule 6)
CANVAS = {"width": 1280, "height": 720, "unit": "CSS px", "pointer": "mouse"}
TARGET = 44                     # minimum hit target, CSS px (TRANSLATE.md §1)
COLS, ROWS = CANVAS["width"] // TARGET, CANVAS["height"] // TARGET
BOARD = COLS * (ROWS - 1)       # detents on the number board: the canvas less one row kept for the operands
DIGITS = 7                      # longest numeral a number field accepts (the bank's largest is 1,000,000)

CONVENTIONS = {
    "carriers": ["number-card", "digit-cell", "fraction-card", "decimal-card", "word-card", "phrase-card",
                 "figure", "option-chip", "board-detent", "row-gap", "answer-slot"],
    "readers": [],
    "drag_templates": {
        "option-drop": {"pick": "the step's input carriers, as one group", "drops": "one option-chip of the type's vocabulary",
                        "snap": "the chip under the pointer at release", "effects": "the chip's word is written as the product"},
        "number-board": {"pick": "the step's input carriers, as one group", "drops": f"one board-detent of the number board 0..{BOARD - 1}",
                         "snap": "the detent under the pointer at release", "effects": "the detent's number is written as the product"},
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
        "chart-field": {"language": "one digit 0-9 in each place of the chart", "editor": "keypad per cell, enter", "parse": "digits, lowest place first"},
        "fraction-field": {"language": f"numerator over denominator, each at most {DIGITS} digits", "editor": "keypad per box, enter", "parse": "[n, d]"},
        "decimal-field": {"language": "0 or more digits, a point, one or two digits", "editor": "keypad with point, enter", "parse": "decimal string"},
        "count-unit-field": {"language": f"a count of at most {DIGITS} digits and the unit word tenths or hundredths", "editor": "keypad and two unit keys", "parse": "[n, unit]"},
        "pair-field": {"language": f"two whole numbers of at most {DIGITS} digits", "editor": "keypad per box, enter", "parse": "[a, b]"},
        "equation-field": {"language": "numbers, one letter and the signs + − × ÷ =", "editor": "keypad with signs and letters, enter", "parse": "equation string"},
        "relation-field": {"language": "one relation word of the relation vocabulary and its quantities in role boxes", "editor": "relation keys and keypad", "parse": "the role list"},
        "answer-field": {"language": f"one box per part of the answer, each holding a number of at most {DIGITS} digits, a fraction, a decimal, a word of the item's vocabulary or an equation", "editor": "the editors of those fields, one per box, enter", "parse": "the list of parts"},
        "word-field": {"language": "one word or phrase of the type's vocabulary", "editor": "keys for the vocabulary's words", "parse": "string"},
    },
    "canvas": {**CANVAS, "min_target": TARGET, "board_detents": BOARD},
    "error_model": "any legal response of the template: any chip, detent, card, gap, place or slot assignment the drag can reach, any string of the field's language",
    "able_law": "always a legal correct response",
    "blind_law": "uniform on the distinct semantic responses the template can produce at the context, one physical target per response; a field: uniform on its bounded language",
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


def contexts_of(problems):
    """Every occurrence of every step type in the given problems ({id, givens, traces}), with its
    resolved inputs and what the trace has shown before it (the givens and every earlier product)."""
    occ = collections.defaultdict(list)
    for q in problems:
        g = q.get("givens", {})
        for t in q.get("traces") or []:
            steps = []
            walk(t["steps"], steps, q)
            results, placed, row, taken = {}, [], 0, 0
            shown = set()
            flat_ints(g, shown)
            for s, _ in steps:
                ins = [resolve(r, g, results) for r in s["inputs"]]
                ctx = {"problem": q["id"], "givens": g, "inputs": ins, "placed": list(placed), "row": row, "taken": taken, "shown": set(shown)}
                occ[s["rule"]].append((s, ctx))
                results[s["id"]] = s["result"]
                flat_ints(s["result"], shown)
                if s["rule"] == "card.put":
                    placed.append(s["result"])
                if s["rule"] == "ord.place":
                    row += 1
                if s["rule"] == "ord.next":
                    taken += 1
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
        # the cards shown and not yet placed; a written single-step anchor shows only its inputs, so
        # only its one card (review 23 L-1: counted from the display, not from the reason's words)
        def left(c):
            g = c["givens"]
            return len(g["cards"]) - len(c["placed"]) if "cards" in g else sum(1 for v in g.values() if _ints(v))
        out.append(("drag", "card-drop", [(left(c), 1) for _, c in occ]))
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


if __name__ == "__main__" and "--record" not in sys.argv:
    main()


# ---------------------------------------------------------------- the record (rule 14)
def record():
    """translation.json: the conventions, every type's candidates with their evidence over the whole
    of every family's Θ (the certificates), the selection by procedure/check.py's own joint rule,
    the family layouts and their certificates."""
    import csv, importlib.util
    spec = importlib.util.spec_from_file_location("check", HERE.parent.parent.parent / "procedure" / "check.py")
    chk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(chk)
    sys.path.insert(0, str(HERE / "tools"))
    import catalog as C

    with open(HERE / "domain" / "items.csv", newline="") as f:
        fams = sorted({r["family"] for r in csv.DictReader(f) if r["in_scope"] == "yes"})
    certs = {}
    for fid in fams:
        p = HERE / "certificates" / f"{fid}.json"
        if p.exists():
            certs[fid] = json.loads(p.read_text())
    occ = contexts()
    ct = {}
    for rule in sorted(occ):
        rows = []
        for c in candidates(rule, occ[rule]):
            if len(c) == 4 or c[2] is None:
                rows.append({"mode": c[0], "template": c[1], "e": 0, "ineligible": c[3] if len(c) == 4 else "none"})
                continue
            e = evidence(c[2])
            for cert in certs.values():                      # the least over every family's Θ
                e = min(e, cert["least_evidence"].get(f"{rule}|{c[1]}", e))
            if c[1] == "number-board":
                top = max([cert["largest_result"].get(rule, -1) for cert in certs.values()] + [-1])
                if top >= BOARD:
                    rows.append({"mode": c[0], "template": c[1], "e": 0, "ineligible": f"a result in Θ, {top:,}, is beyond the board"})
                    continue
            rows.append({"mode": c[0], "template": c[1], "e": math.floor(e * 1e6) / 1e6})   # never rounded up (G14)
        ct[rule] = rows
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
        sc = (cert or {}).get("scope") or {}
        if sc.get("restricted"):
            # the item support Θ′: instances whose worked solutions use only sampled step types
            # (resolution §6, "Restriction of Θ"; certify.run_instance)
            support["item_support"] = {k: v for k, v in sc.items() if k != "restricted"}
            support["restricted"] = True
            support.setdefault("lost", sc["lost"])
            support.setdefault("lost_mass", sc["lost_mass"])
        status = "certified" if ok else "outstanding"
        layouts[fid] = [
            {"id": "rack", "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": (cert or {}).get("instances", 0), "auxiliary_families": 0},
            {"id": "statement-with-fields", "feasible": False, "why": "its givens are tokens of text and every commit a result field (§7.18 rule 13)"},
        ]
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
            "support": {"status": status, "covers": "rule 12: totality, correctness, evidence and largest results over Θ′; "
                        "route conformance is gates G10 and G16 (P step 6)", **support},
        }
    rules = sorted(occ)
    best = chk.joint_best(ct, layouts, rules, fams)
    types = {}
    if best and best != "too many":
        _, bt, _ = best
        types = {r: {"mode": bt[r]["mode"], "template": bt[r]["template"], "min_evidence": bt[r]["e"]} for r in rules}
    rec = {"conventions": CONVENTIONS, "media": [], "types": types, "families": families,
           "candidates": {"types": ct, "layouts": layouts}, "columns": {}}
    (HERE / "translation.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=str) + "\n")
    entry = sorted(r for r, t in types.items() if t["mode"] == "entry")
    print(f"{len(types)} types: {len(types) - len(entry)} drag, {len(entry)} entry; "
          f"{sum(1 for f in families.values() if f['support']['status'] == 'certified')} of {len(families)} families certified")
    return rec


if __name__ == "__main__" and "--record" in sys.argv:
    record()
