"""Typed traces for a first batch of Book I problems (draft, 2026-11-24).

Each problem has one or more routes (methods). Each route is the ordered list
of step instances a careful teacher would write, at the grain of a person's
steps. Each instance is (role, conclusion, premises, schema):

  role        execute | infer | recognize | choose | scope   (note 15 §7.9 item 3)
  conclusion  typed predicate produced (e.g. seg_eq, ang_eq, circle)
  premises    typed predicates consumed (multiset; order irrelevant)
  schema      for choose/recognize/scope: the rule or goal/feature schema;
              for infer: the justifying rule; "" for plain executions

Point names are already erased: a key never mentions A, B, C.
Nothing here encodes Euclid's order or citations; a cited result appears only
as a step that uses it (role infer/execute with its rule in `schema`).
"""

def E(concl, prem=(), schema=""):   return ("execute", concl, tuple(sorted(prem)), schema)
def I(concl, prem=(), schema=""):   return ("infer", concl, tuple(sorted(prem)), schema)
def R(concl, prem=(), schema=""):   return ("recognize", concl, tuple(sorted(prem)), schema)
def C(concl, prem=(), schema=""):   return ("choose", concl, tuple(sorted(prem)), schema)
def S(concl, prem=(), schema=""):   return ("scope", concl, tuple(sorted(prem)), schema)

# Reusable step instances -------------------------------------------------
circle       = E("circle", ("pt", "pt"), "postulate: circle with centre through point")
segment      = E("seg", ("pt", "pt"), "postulate: join two points")
extend       = E("line", ("seg",), "postulate: extend a segment")
radii        = I("seg_eq", ("circle", "on_circle", "on_circle"), "radii of one circle are equal")
trans_seg    = I("seg_eq", ("seg_eq", "seg_eq"), "equal to the same are equal")
trans_ang    = I("ang_eq", ("ang_eq", "ang_eq"), "equal to the same are equal")
sub_seg      = I("seg_eq", ("seg_eq", "seg_eq", "between", "between"), "equals from equals")
sub_ang      = I("ang_eq", ("ang_eq", "ang_eq", "inside", "inside"), "equals from equals")
sas_side     = I("seg_eq", ("seg_eq", "seg_eq", "ang_eq"), "SAS: third sides equal")
sas_ang      = I("ang_eq", ("seg_eq", "seg_eq", "ang_eq"), "SAS: remaining angles equal")
sss_ang      = I("ang_eq", ("seg_eq", "seg_eq", "seg_eq"), "SSS: corresponding angles equal")
rec_sas      = R("tri_pair", ("figure",), "find two triangles matching SAS data")
rec_sss      = R("tri_pair", ("figure",), "find two triangles matching SSS data")
choose_sas   = C("ang_eq|seg_eq", ("two sides and included angle known",), "goal: equal part of triangles -> SAS")
choose_sss   = C("ang_eq", ("three sides known",), "goal: equal angles -> SSS")
choose_circle_locus = C("pt", ("need point at given distance from given point",), "use a circle as locus")
straight_sum = I("ang_sum_2R", ("straight",), "angles on a straight line make two right angles")
supp_equal_right = I("right", ("ang_eq", "ang_sum_2R"), "equal adjacent angles on a line are right")
read_mark    = R("given", ("marked figure",), "read marked equalities")          # candidate base
self_match   = R("tri_pair", ("figure",), "match a triangle with itself in another vertex order")

# Construction tools that later problems may cite as one move (rule 4 macros)
tool_equilateral = E("tri_equilateral", ("seg",), "tool: equilateral triangle on a segment")
tool_copy        = E("seg", ("pt", "seg"), "tool: segment equal to a given one at a point")
tool_cut         = E("pt", ("seg", "seg"), "tool: cut off from the greater a part equal to the less")

PROBLEMS = {
  # --- constructions ---------------------------------------------------
  "equilateral-on-segment": {"kind": "construct", "routes": {
      "circles": [choose_circle_locus, circle, circle, segment, segment,
                  radii, radii, trans_seg]}},
  "copy-segment-to-point": {"kind": "construct", "routes": {
      "with-tool": [C("seg", ("need segment equal to given at point",), "transfer length via equilateral triangle and circles"),
                    segment, tool_equilateral, extend, extend, circle, circle,
                    radii, radii, sub_seg, trans_seg],
      "inline":    [C("seg", ("need segment equal to given at point",), "transfer length via equilateral triangle and circles"),
                    segment, choose_circle_locus, circle, circle, segment, segment, radii, radii, trans_seg,
                    extend, extend, circle, circle, radii, radii, sub_seg, trans_seg]}},
  "bisect-angle": {"kind": "construct", "routes": {
      "with-tools": [C("line", ("need ray making equal angles",), "equal cut-offs then apex of equilateral triangle"),
                     tool_cut, segment, tool_equilateral, segment,
                     rec_sss, sss_ang]}},
  "bisect-segment": {"kind": "construct", "routes": {
      "with-tools": [C("pt", ("need midpoint",), "equilateral triangle then bisect its apex angle"),
                     tool_equilateral, E("line", ("ang",), "tool: bisect an angle"),
                     rec_sas, sas_side]}},
  # --- uses of results on marked figures --------------------------------
  "sas-third-side": {"kind": "use", "routes": {"direct": [read_mark, sas_side]}},
  "sas-angle":      {"kind": "use", "routes": {"direct": [read_mark, sas_ang]}},
  "sss-angle":      {"kind": "use", "routes": {"direct": [read_mark, sss_ang]}},
  "sas-in-clutter": {"kind": "use", "routes": {"direct": [read_mark, choose_sas, rec_sas, sas_ang]}},
  "which-congruence": {"kind": "use", "routes": {
      "sas": [read_mark, choose_sas, sas_ang],
      "sss": [read_mark, choose_sss, sss_ang]}},
  "vertical-angles": {"kind": "use", "routes": {
      "direct": [straight_sum, straight_sum,
                 I("ang_eq", ("ang_sum_2R", "ang_sum_2R"), "equals from equals (sums)")]}},
  # --- riders ------------------------------------------------------------
  "isosceles-base-angles": {"kind": "rider", "routes": {
      "self-congruence": [read_mark, choose_sas, self_match, sas_ang],
      "extension": [C("ang_eq", ("isosceles, no congruent pair visible",), "extend equal sides, build congruent pairs"),
                    extend, extend, tool_cut, segment, segment,
                    rec_sas, sas_side, sas_ang, sub_seg, rec_sas, sas_ang, sub_ang]}},
  "perp-bisector-equidistant": {"kind": "rider", "routes": {
      "sas": [read_mark, choose_sas, rec_sas, I("ang_eq", ("right", "right"), "right angles are equal"), sas_side]}},
  "isosceles-median-perpendicular": {"kind": "rider", "routes": {
      "sss": [read_mark, choose_sss, rec_sss, sss_ang, straight_sum, supp_equal_right]}},
}
