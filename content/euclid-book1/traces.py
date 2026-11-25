"""Typed traces for Book I problems, batch 1 (v2, 2026-11-24).

Follows note 15 §7.10 item 3: a published signature (REGISTRY) gives every
production a stable id and a typed local template; traces list production
ids only, so keys never depend on captions. Captions are for people.

Template fields:
  role     execute | infer | recognize | choose | scope
  inputs   typed premise slots (multiset)
  output   typed output (for choose: the id of the selected production;
           for recognize: the answer kind)
  goal, feature   for choose only (feature = the declared cue, or
           "grounds unrecorded")
  pattern  for recognize only (the production whose premises are sought)

Nothing here encodes Euclid's order or citations.
"""

REGISTRY = {
  # postulate operations
  "op.circle":   dict(role="execute", inputs=("pt", "pt"), output="circle", caption="circle with centre through point"),
  "op.join":     dict(role="execute", inputs=("pt", "pt"), output="seg", caption="join two points"),
  "op.extend":   dict(role="execute", inputs=("seg",), output="line", caption="extend a segment"),
  "infer.equilateral": dict(role="infer", inputs=("tri",), output="seg_eq", caption="state the sides of a constructed equilateral triangle (owned by the equilateral tool)"),
  "op.mark":     dict(role="execute", inputs=("curve", "curve"), output="pt", caption="mark where two curves cross"),
  # tools (derived moves; unlock rule per §7.10 item 4, not yet set)
  "tool.equilateral": dict(role="execute", inputs=("seg",), output="tri", caption="equilateral triangle on a segment"),
  "tool.cut":         dict(role="execute", inputs=("seg", "seg"), output="pt", caption="cut off from the greater a part equal to the less"),
  "tool.bisect_angle": dict(role="execute", inputs=("ang",), output="line", caption="bisect an angle"),
  # inferences
  "inf.radii":     dict(role="infer", inputs=("circle", "on_circle", "on_circle"), output="seg_eq", caption="radii of one circle are equal"),
  "inf.common":    dict(role="infer", inputs=("segment",), output="seg_eq", caption="a side shared by two triangles is common to both"),
  "inf.trans_seg": dict(role="infer", inputs=("seg_eq", "seg_eq"), output="seg_eq", caption="equal to the same are equal (segments)"),
  "inf.sub_seg":   dict(role="infer", inputs=("seg_eq", "seg_eq", "between", "between"), output="seg_eq", caption="equals from equals (segments)"),
  "inf.sub_ang":   dict(role="infer", inputs=("ang_eq", "ang_eq", "inside", "inside"), output="ang_eq", caption="equals from equals (angles)"),
  "inf.sub_sum":   dict(role="infer", inputs=("ang_sum_2R", "ang_sum_2R"), output="ang_eq", caption="equals from equals (angle sums)"),
  "inf.sas_side":  dict(role="infer", inputs=("seg_eq", "seg_eq", "ang_eq"), output="seg_eq", caption="SAS: third sides equal"),
  "inf.sas_ang":   dict(role="infer", inputs=("seg_eq", "seg_eq", "ang_eq"), output="ang_eq", caption="SAS: remaining angles equal"),
  "inf.sss_ang":   dict(role="infer", inputs=("seg_eq", "seg_eq", "seg_eq"), output="ang_eq", caption="SSS: corresponding angles equal"),
  "inf.straight":  dict(role="infer", inputs=("straight",), output="ang_sum_2R", caption="angles on a straight line make two right angles"),
  "inf.right_eq":  dict(role="infer", inputs=("right", "right"), output="ang_eq", caption="right angles are equal"),
  "inf.equal_supp_right": dict(role="infer", inputs=("ang_eq", "ang_sum_2R"), output="right", caption="equal adjacent angles on a line are right"),
  # recognitions
  "rec.mark":  dict(role="recognize", inputs=("figure",), output="given", pattern="marks", caption="read marked equalities"),
  "rec.sas":   dict(role="recognize", inputs=("figure",), output="tri_pair", pattern="inf.sas_side|inf.sas_ang", caption="find two triangles matching SAS data"),
  "rec.sss":   dict(role="recognize", inputs=("figure",), output="tri_pair", pattern="inf.sss_ang", caption="find two triangles matching SSS data"),
  "rec.self":  dict(role="recognize", inputs=("figure",), output="tri_self_pair", pattern="inf.sas_ang", caption="match a triangle with itself in another vertex order"),
  # choices: output is the selected production
  "ch.circle_locus": dict(role="choose", goal="pt", feature="distance from given point", output="op.circle", inputs=(), caption="use a circle as locus"),
  "ch.sas":   dict(role="choose", goal="ang_eq|seg_eq", feature="two sides and included angle known", output="inf.sas_*", inputs=("seg_eq", "seg_eq", "ang_eq"), caption="equal parts of triangles: SAS"),
  "ch.sss":   dict(role="choose", goal="ang_eq", feature="three sides known", output="inf.sss_ang", inputs=("seg_eq", "seg_eq", "seg_eq"), caption="equal angles: SSS"),
  "ch.transfer_len": dict(role="choose", goal="seg", feature="grounds unrecorded", output="plan.transfer_length", inputs=(), caption="transfer a length via triangle and circles"),
  "ch.bisect_angle": dict(role="choose", goal="line", feature="grounds unrecorded", output="plan.cutoffs_then_apex", inputs=(), caption="equal cut-offs then apex"),
  "ch.bisect_seg":   dict(role="choose", goal="pt", feature="grounds unrecorded", output="plan.triangle_then_bisect", inputs=(), caption="triangle on segment then bisect apex"),
  "ch.extend_pairs": dict(role="choose", goal="ang_eq", feature="grounds unrecorded", output="plan.extend_and_pair", inputs=(), caption="extend equal sides, build congruent pairs"),
  # batch 2: parallels, angle sums, areas
  "tool.parallel":  dict(role="execute", inputs=("pt", "line"), output="line", caption="draw a parallel through a point"),
  "inf.par_alt":    dict(role="infer", inputs=("parallel", "transversal"), output="ang_eq", caption="parallels make alternate angles equal"),
  "inf.alt_par":    dict(role="infer", inputs=("ang_eq", "transversal"), output="parallel", caption="equal alternate angles make lines parallel"),
  "inf.asa_side":   dict(role="infer", inputs=("ang_eq", "ang_eq", "seg_eq"), output="seg_eq", caption="ASA: remaining sides equal"),
  "inf.sum_ang":    dict(role="infer", inputs=("ang_eq", "ang_eq", "ang_sum_2R"), output="ang_sum_2R", caption="substitute equal angles into a sum"),
  "inf.par_area":   dict(role="infer", inputs=("parallel", "seg_eq"), output="area_eq", caption="parallelograms on equal bases between the same parallels are equal"),
  "inf.sub_area":   dict(role="infer", inputs=("area_eq", "area_eq", "part"), output="area_eq", caption="equals from equals (areas)"),
  "inf.cong_area":  dict(role="infer", inputs=("seg_eq", "seg_eq", "ang_eq"), output="area_eq", caption="SAS: triangles equal in area"),
  "rec.asa":   dict(role="recognize", inputs=("figure",), output="tri_pair", pattern="inf.asa_side", caption="find two triangles matching ASA data"),
  "rec.alt":   dict(role="recognize", inputs=("figure",), output="ang_pair", pattern="inf.par_alt|inf.alt_par", caption="find alternate angles on a transversal"),
  "ch.asa":    dict(role="choose", goal="seg_eq", feature="two angles and included side known", output="inf.asa_side", inputs=("ang_eq", "ang_eq", "seg_eq"), caption="equal sides of triangles: ASA"),
  "ch.par_through_vertex": dict(role="choose", goal="ang_sum_2R", feature="grounds unrecorded", output="plan.parallel_through_vertex", inputs=(), caption="draw a parallel through a vertex"),
  "ch.decompose": dict(role="choose", goal="area_eq", feature="figures share a part", output="plan.add_subtract_common", inputs=(), caption="decompose into a common part plus equal pieces"),
  # batch 3: inequalities and indirect proof
  "inf.ext_gt":     dict(role="infer", inputs=("ext_ang",), output="ang_gt", caption="exterior angle exceeds each interior opposite angle"),
  "inf.side_ang_gt": dict(role="infer", inputs=("seg_gt",), output="ang_gt", caption="greater side subtends greater angle"),
  "inf.ang_side_gt": dict(role="infer", inputs=("ang_gt",), output="seg_gt", caption="greater angle is subtended by greater side"),
  "inf.whole_gt":   dict(role="infer", inputs=("part",), output="gt", caption="the whole is greater than the part"),
  "inf.gt_trans":   dict(role="infer", inputs=("gt", "gt"), output="gt", caption="greater than a greater is greater"),
  "inf.eq_gt":      dict(role="infer", inputs=("seg_eq", "gt"), output="gt", caption="substitute equals in an inequality"),
  "rec.ext":   dict(role="recognize", inputs=("figure",), output="ang_pair", pattern="inf.ext_gt", caption="find an exterior angle and its interior opposites"),
  "scope.assume_not": dict(role="scope", inputs=("goal",), output="hyp", caption="assume the negation"),
  "scope.close_contra": dict(role="scope", inputs=("hyp", "contradiction"), output="goal", caption="discharge: the assumption is impossible"),
  "inf.contra":     dict(role="infer", inputs=("area_eq", "gt"), output="contradiction", caption="a part cannot equal the whole"),
  "ch.indirect":    dict(role="choose", goal="seg_eq", feature="converse of a known equality result", output="plan.indirect", inputs=(), caption="prove by contradiction"),
  # review 2026-11-25: cut-off, copying, parallels as their own construction skills (P5, P6)
  "tool.copy":       dict(role="execute", inputs=("pt", "seg"), output="seg", caption="place at a point a segment equal to a given one"),
  "tool.copy_angle": dict(role="execute", inputs=("pt", "line", "ang"), output="ang", caption="construct at a point an angle equal to a given one"),
  "ch.cut_off":      dict(role="choose", goal="pt", feature="grounds unrecorded", output="plan.copy_then_circle", inputs=(), caption="copy the less to an endpoint, then a circle"),
  "ch.copy_angle":   dict(role="choose", goal="ang", feature="grounds unrecorded", output="plan.triangle_from_sides", inputs=(), caption="copy an angle via a triangle with equal sides"),
  "ch.parallel_by_alt": dict(role="choose", goal="line", feature="grounds unrecorded", output="plan.parallel_by_alternate", inputs=(), caption="parallel by copying an alternate angle"),
  # negative applicability judgments (P8): Boolean answer kind, so a separate key from "find the matching parts"
  "jdg.sas": dict(role="recognize", inputs=("figure",), output="bool", pattern="inf.sas_side|inf.sas_ang", caption="judge whether SAS data are present"),
  "jdg.sss": dict(role="recognize", inputs=("figure",), output="bool", pattern="inf.sss_ang", caption="judge whether SSS data are present"),
  "jdg.asa": dict(role="recognize", inputs=("figure",), output="bool", pattern="inf.asa_side", caption="judge whether ASA data are present"),
  "ch.extend_isosceles": dict(role="choose", goal="seg_gt", feature="grounds unrecorded", output="plan.extend_to_isosceles", inputs=(), caption="extend a side to make an isosceles triangle"),
}
# Base (review 2026-11-25, P9-P10): reading marks, and the postulate operations and marking an
# intersection, which the player performs directly with the drag interface's gestures (performed by
# the player, never automated; not taught by the DAG). Where to apply them is a separate choice step.
BASE = {"rec.mark", "op.join", "op.circle", "op.extend", "op.mark"}

# Declared menus (§7.12 item 3, P8): the menu class enters the choice's key.
MENUS = {"congruence": ["ch.sas", "ch.sss", "ch.asa"]}
JUDGE = {"ch.sas": "jdg.sas", "ch.sss": "jdg.sss", "ch.asa": "jdg.asa"}   # unused since §7.15 item 5 was revised

def with_menu_checks(route):
    """Revised 2026-11-25 (note 15 §7.15 item 5): a correct pick from a menu grades the choice (keyed with
    its menu class), not a negative judgment of each other option, since those can be rejected by
    complement. Negative judgments are graded only by an explicit judgment commit. No events are added."""
    return list(route)

PROBLEMS = {
  "equilateral-on-segment": {"kind": "construct", "routes": {
      "circles": ["op.circle", "op.circle", "op.mark", "op.join", "op.join",
                  "inf.radii", "inf.radii", "inf.trans_seg"]}},
  "copy-segment-to-point": {"kind": "construct", "routes": {
      "with-tool": ["ch.transfer_len", "op.join", "tool.equilateral", "op.extend", "op.extend",
                    "op.circle", "op.circle", "inf.radii", "inf.radii", "inf.sub_seg", "inf.trans_seg"],
      # The stretch that builds the equilateral triangle inline is written as an explicit inline call: the
      # author knows its wiring, and hand traces carry no wiring for the contract matcher (§7.15 item 4).
      "inline": ["ch.transfer_len", "op.join", "call:equilateral-on-segment", "op.extend", "op.extend", "op.circle", "op.circle",
                 "inf.radii", "inf.radii", "inf.sub_seg", "inf.trans_seg"]}},
  "bisect-angle": {"kind": "construct", "routes": {
      "with-tools": ["ch.bisect_angle", "tool.cut", "op.join", "tool.equilateral", "op.join", "inf.common", "rec.sss", "inf.sss_ang"]}},
  "bisect-segment": {"kind": "construct", "routes": {
      "with-tools": ["ch.bisect_seg", "tool.equilateral", "tool.bisect_angle", "rec.sas", "inf.sas_side"]}},
  "sas-third-side": {"kind": "use", "routes": {"direct": ["rec.mark", "inf.sas_side"]}},
  "sas-angle":      {"kind": "use", "routes": {"direct": ["rec.mark", "inf.sas_ang"]}},
  "sss-angle":      {"kind": "use", "routes": {"direct": ["rec.mark", "inf.sss_ang"]}},
  "sas-in-clutter": {"kind": "use", "distraction": "high", "routes": {"direct": ["rec.mark", "ch.sas", "rec.sas", "inf.sas_ang"]}},
  # Choosing the congruence test: one whole gate per option (review P2-P3). The menu offers all three
  # tests; negative judgments of the others are added from MENUS.
  "choose-sas-test": {"kind": "use", "routes": {"direct": ["rec.mark", "ch.sas", "rec.sas", "inf.sas_ang"]}},
  "choose-sss-test": {"kind": "use", "routes": {"direct": ["rec.mark", "ch.sss", "rec.sss", "inf.sss_ang"]}},
  "choose-asa-test": {"kind": "use", "routes": {"direct": ["rec.mark", "ch.asa", "rec.asa", "inf.asa_side"]}},
  "choose-sas-side-test": {"kind": "use", "routes": {"direct": ["rec.mark", "ch.sas", "rec.sas", "inf.sas_side"]}},
  "vertical-angles": {"kind": "use", "routes": {"direct": ["inf.straight", "inf.straight", "inf.sub_sum"]}},
  # Gate realization (note 15 §7.14 item 4): with both routes admitted the gate opens before either is
  # doable. An item-local palette mask (§7.12 item 7) removes the cut-off tool, leaving the
  # self-congruence route; the extension route stays recorded as practice. A move cap below the
  # inline length of the cut-off excludes rebuilding it from circles.
  "isosceles-base-angles": {"kind": "rider", "gate_mask": ["tool.cut"], "routes": {
      "self-congruence": ["rec.mark", "ch.sas", "rec.self", "inf.sas_ang"],
      "extension": ["ch.extend_pairs", "op.extend", "op.extend", "tool.cut", "op.join", "op.join",
                    "rec.sas", "inf.sas_side", "inf.sas_ang", "inf.sub_seg", "rec.sas", "inf.sas_ang", "inf.sub_ang"]}},
  "perp-bisector-equidistant": {"kind": "rider", "routes": {
      "sas": ["rec.mark", "ch.sas", "rec.sas", "inf.right_eq", "inf.sas_side"]}},
  "isosceles-median-perpendicular": {"kind": "rider", "routes": {
      "sss": ["rec.mark", "ch.sss", "rec.sss", "inf.sss_ang", "inf.straight", "inf.equal_supp_right"]}},
  # batch 2
  "alternate-angles-from-parallel": {"kind": "use", "routes": {"direct": ["rec.mark", "rec.alt", "inf.par_alt"]}},
  "parallel-from-alternate": {"kind": "use", "routes": {"direct": ["rec.mark", "rec.alt", "inf.alt_par"]}},
  "triangle-angle-sum": {"kind": "rider", "routes": {
      "parallel": ["ch.par_through_vertex", "tool.parallel", "rec.alt", "inf.par_alt", "rec.alt", "inf.par_alt",
                   "inf.straight", "inf.sum_ang"]}},
  "parallelogram-opposite-sides": {"kind": "rider", "routes": {
      "asa": ["rec.mark", "op.join", "rec.alt", "inf.par_alt", "rec.alt", "inf.par_alt", "ch.asa", "rec.asa", "inf.asa_side"]}},
  "parallelograms-same-base": {"kind": "rider", "routes": {
      "decompose": ["rec.mark", "ch.decompose", "rec.alt", "inf.par_alt", "ch.sas", "rec.sas", "inf.cong_area", "inf.sub_area"]},
      "forbid": ["inf.par_area"]},   # proving the result may not cite it (§7.9 item 7, legality)
  "use-parallelogram-area": {"kind": "use", "routes": {"direct": ["rec.mark", "inf.par_area"]}},
  # review 2026-11-25: cut-off, angle copy and parallel construction as whole skills (P5, P6),
  # and an indirect-proof gate whose only new unit is the indirect scope (P1)
  "cut-off-from-greater": {"kind": "construct", "routes": {
      "copy-then-circle": ["ch.cut_off", "tool.copy", "op.circle", "inf.radii", "inf.trans_seg"]}},
  "copy-angle": {"kind": "construct", "routes": {
      "triangle": ["ch.copy_angle", "op.join", "tool.copy", "tool.copy", "op.circle", "op.circle", "op.join", "op.join",
                   "inf.radii", "inf.radii", "inf.trans_seg", "inf.trans_seg", "rec.sss", "inf.sss_ang"]}},
  "parallel-through-point": {"kind": "construct", "routes": {
      "alternate": ["ch.parallel_by_alt", "op.join", "tool.copy_angle", "op.extend", "rec.alt", "inf.alt_par"]}},
  "indirect-proof": {"kind": "rider", "routes": {
      "direct": ["rec.mark", "ch.indirect", "scope.assume_not", "inf.whole_gt", "inf.contra", "scope.close_contra"]}},
  # batch 3
  "exterior-angle-use": {"kind": "use", "routes": {"direct": ["rec.mark", "rec.ext", "inf.ext_gt"]}},
  "greater-side-greater-angle": {"kind": "use", "routes": {"direct": ["rec.mark", "inf.side_ang_gt"]}},
  "greater-angle-greater-side": {"kind": "use", "routes": {"direct": ["rec.mark", "inf.ang_side_gt"]}},
  "equal-angles-equal-sides": {"kind": "rider", "forbid": [], "routes": {
      "indirect": ["rec.mark", "ch.indirect", "scope.assume_not", "tool.cut", "op.join", "ch.sas", "rec.sas",
                   "inf.cong_area", "inf.whole_gt", "inf.contra", "scope.close_contra"]}},
  "triangle-inequality": {"kind": "rider", "routes": {
      "extend": ["ch.extend_isosceles", "op.extend", "tool.cut", "op.join", "rec.self", "inf.sas_ang",
                 "inf.whole_gt", "inf.ang_side_gt", "inf.eq_gt"]}},
}

# Plans as composite productions (§7.11 item 3). Each lists its ordered
# production references; typed ports and wiring are not yet declared, so a
# plan's key is its ordered reference list (LOG item 25).
PLANS = {
  "plan.transfer_length":        ["op.join", "tool.equilateral", "op.extend", "op.extend", "op.circle", "op.circle",
                                  "inf.radii", "inf.radii", "inf.sub_seg", "inf.trans_seg"],
  "plan.cutoffs_then_apex":      ["tool.cut", "op.join", "tool.equilateral", "op.join", "rec.sss", "inf.sss_ang"],
  "plan.triangle_then_bisect":   ["tool.equilateral", "tool.bisect_angle", "rec.sas", "inf.sas_side"],
  "plan.extend_and_pair":        ["op.extend", "op.extend", "tool.cut", "op.join", "op.join", "rec.sas", "inf.sas_side",
                                  "inf.sas_ang", "inf.sub_seg", "rec.sas", "inf.sas_ang", "inf.sub_ang"],
  "plan.parallel_through_vertex": ["tool.parallel", "rec.alt", "inf.par_alt", "rec.alt", "inf.par_alt", "inf.straight", "inf.sum_ang"],
  "plan.add_subtract_common":    ["rec.alt", "inf.par_alt", "ch.sas", "rec.sas", "inf.cong_area", "inf.sub_area"],
  "plan.indirect":               ["scope.assume_not"],   # the scope skeleton; the inner derivation is a hole filled per item
  "plan.copy_then_circle":       ["tool.copy", "op.circle", "inf.radii", "inf.trans_seg"],
  "plan.triangle_from_sides":    ["op.join", "tool.copy", "tool.copy", "op.circle", "op.circle", "op.join", "op.join",
                                  "inf.radii", "inf.radii", "inf.trans_seg", "inf.trans_seg", "rec.sss", "inf.sss_ang"],
  "plan.parallel_by_alternate":  ["op.join", "tool.copy_angle", "op.extend", "rec.alt", "inf.alt_par"],
  "plan.extend_to_isosceles":    ["op.extend", "tool.cut", "op.join", "rec.self", "inf.sas_ang", "inf.whole_gt",
                                  "inf.ang_side_gt", "inf.eq_gt"],
}
# Transparent tools (note 15 §7.12 item 5): registered bodies spliced in at each call site
# to key a plan by its expanded body. Tools not listed here are opaque named operations.
TOOL_BODIES = {
  "tool.cut": ["ch.cut_off", "tool.copy", "op.circle", "inf.radii", "inf.trans_seg"],
  "tool.equilateral": ["op.circle", "op.circle", "op.join", "op.join", "inf.radii", "inf.radii", "inf.trans_seg"],
}

# Explicit inline calls in hand traces, and the tool whose body they carry out
CALL_TOOL = {"call:equilateral-on-segment": "tool.equilateral"}

def expand(refs):
    """Fully expanded production body: transparent tools spliced, learner choices dropped (they are decisions, not body)."""
    out = []
    for r in refs:
        if r in CALL_TOOL: r = CALL_TOOL[r]
        if r in TOOL_BODIES: out += expand(TOOL_BODIES[r])
        elif not r.startswith("ch.") and r not in BASE: out.append(r)
    return out

for _plan, _refs in PLANS.items():
    for _r in _refs: assert _r in REGISTRY, (_plan, _r)

# Choices the interface poses as a commit (interfaces thread, 2026-11-25; note 15 §7.15 item 8).
# No plan choice is posed: a plan shows only through the moves made and is the node's combination unit.
# Rule choices at a menu are emitted by the engine as choose[...] / judge-not[...] in derived routes;
# the hand-written congruence-test choices stand in for those until their gates are realized.
POSED_CHOICES = {"ch.sas", "ch.sss", "ch.asa"}
# One choice node per selected option (note 15 §7.15 item 13): a hand-route choice is keyed by the rule
# it selects, the next congruence-family inference on the route, so it matches the engine's choose[X].
CHOICE_TARGETS = ("inf.sas_ang", "inf.sas_side", "inf.sss_ang", "inf.asa_side", "inf.cong_area")
def _key_choices(seq):
    out = []
    for i, x in enumerate(seq):
        if x in POSED_CHOICES:
            sel = next((y for y in seq[i + 1:] if y in CHOICE_TARGETS), None)
            assert sel, (x, seq)
            REGISTRY.setdefault(f"choose[{sel}]", dict(REGISTRY[x], output=sel))
            x = f"choose[{sel}]"
        out.append(x)
    return out

for _q in PROBLEMS.values():
    for _r, _seq in list(_q["routes"].items()):
        _q["routes"][_r] = [x for x in _seq if not (x.startswith("ch.") and x not in POSED_CHOICES)]
for _t, _body in TOOL_BODIES.items():
    TOOL_BODIES[_t] = [x for x in _body if not (x.startswith("ch.") and x not in POSED_CHOICES)]
for _q in PROBLEMS.values():
    for _r, _seq in list(_q["routes"].items()):
        _q["routes"][_r] = _key_choices(_seq)
for _t, _body in TOOL_BODIES.items():
    TOOL_BODIES[_t] = _key_choices(_body)
