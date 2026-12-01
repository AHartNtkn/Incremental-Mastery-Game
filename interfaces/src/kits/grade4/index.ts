// Grade 4's template kit: a chosen input of the interfaces stage, written by the grade 4 thread.
//
// responses: what a template offers at one commit. The counts are not computed here. The record stage
// (content/grade4/procedure/tools/translate.py --record, `commits`) writes, per bank problem, trace and
// trace step, the template's number of distinct responses at that commit (the m the evidence counts,
// §7.18 rules 8-9) and the responses an item lists: every option of a choice or vocabulary, otherwise
// the right response and a wrong one the production refuses. One definition (note 56 §5 item 5).
//
// givenCarrier / productCarrier: the carriers of the published conventions (translation.json
// conventions.carriers) that the family's layout puts each given and each product on. Grade 4 has one
// layout, "rack" (translate.py record: "the givens in their public order on a neutral rack: numbers as
// number-cards, pictures as figures, each clause of the story as a phrase-card holding its numbers as
// number-cards; the goal as one sentence; an empty, unlabelled place for each product").
import type { CompiledStep, Language, StepAt, TemplateKit } from "../../engine/compile";
import record from "../../../../content/grade4/procedure/translation.json";
import instanceCommits from "../../../../content/grade4/procedure/instance_commits.json";

type Commit = { size: number; listed: string[] };
type Commits = Record<string, Record<string, Record<string, Commit>>>;
// the bank problems' commits (the record) and the stored instances' (the instances stage, keyed
// <family>@<seed> and <family>@θ<i> as the compiler names them)
const COMMITS: Commits = { ...(record as unknown as { commits: Commits }).commits, ...(instanceCommits as unknown as Commits) };

const isInt = (v: unknown) => typeof v === "number" && Number.isInteger(v);
const numeral = (v: string) => /^\d+$/.test(v);
const decimal = (v: string) => /^\d*\.\d+$/.test(v);
const fraction = (v: string) => /^\d+\/\d+$/.test(v);

/** The carrier a value sits on in the rack layout. */
function carrierOf(name: string, value: unknown): string {
  const key = name.replace(/#\d+$/, "");
  if (key === "story") return "phrase-card";                       // a clause of the story
  if (key === "figure") return "figure";
  if (typeof value === "boolean") return "word-card";
  if (isInt(value)) return "number-card";
  if (typeof value === "string") {
    if (numeral(value)) return "number-card";
    if (decimal(value)) return "decimal-card";
    if (fraction(value)) return "fraction-card";
    return "word-card";
  }
  if (Array.isArray(value)) {
    if (value.every(isInt)) return "number-card";                  // a row of number-cards
    if (value.every((x) => typeof x === "string")) return value.every((x) => decimal(x as string)) ? "decimal-card" : "word-card";
    return "figure";                                                // models drawn as figures
  }
  if (value && typeof value === "object") return "text" in (value as object) ? "phrase-card" : "figure";
  throw new Error(`grade4 kit: no carrier for given ${name}`);
}

/** A component a step reads (given:a#k): a digit of a numeral sits on a digit-cell, a member of a list
 *  on its own carrier. */
function componentCarrier(name: string, part: unknown): string {
  if (typeof part === "string" && part.length === 1 && /\d|\./.test(part)) return "digit-cell";
  return carrierOf(name, part);
}

const PRODUCT: Record<string, string> = {
  "option-drop": "option-chip",
  "number-board": "board-detent",
  "card-drop": "number-card",
  "gap-drop": "row-gap",
  "place-drop": "digit-cell",
  "slot-fill": "number-card",
  "number-field": "number-card",
  "chart-field": "digit-cell",
  "fraction-field": "fraction-card",
  "decimal-field": "decimal-card",
  "count-unit-field": "decimal-card",
  "pair-field": "number-card",
  "relation-field": "phrase-card",
  "equation-field": "phrase-card",
  "word-field": "word-card",
  "answer-field": "answer-slot",
  "tile-to-cell": "chart-cell",                                     // a tray tile dropped on its product's cell (note 79 §2.1)
};

// The words that caption a step type's row, board or field where an item draws several of one template
// (TemplateKit.typeName; decision "A step type's row or board is captioned where an item draws several of
// one template"). Player-facing: short, plain (docs/vision/writing-style-references.md), each told apart
// from the others, taken from the stored reasons' and options' own words where they name the step.
const TYPE_NAMES: Record<string, string> = {
  "add.decide_carry": "carry or not",
  "add.digit_on": "add a digit on",
  "add.fact": "add two digits",
  "add.missing_fact": "missing number in a sum",
  "ang.full_turn": "degrees in a full turn",
  "card.decide_fits_high": "not too big",
  "card.decide_fits_low": "not too small",
  "card.decide_high_binds": "the top limit",
  "card.decide_low_binds": "the bottom limit",
  "card.decide_places_free": "any limit left",
  "cmp.decide_keep": "keep or take",
  "cmp.decide_more_places": "more places or line up",
  "cmp.decide_next_place": "next place or settled",
  "cmp.digits": "compare two digits",
  "cmp.whole": "compare two numbers",
  "cnt.intervals": "count the intervals",
  "cnt.items": "count the shapes",
  "cnt.level": "count up to the level",
  "cnt.next": "the next number",
  "cnt.parts": "count the parts",
  "cnt.prev": "one fewer",
  "cnt.shaded": "count the shaded parts",
  "dec.in_units": "tenths in the end",
  "dist.decide_from_candidate": "which way to subtract",
  "div.decide_divide": "divide or zero here",
  "div.fact": "divide",
  "div.one": "divide by one",
  "div.qdigit": "digit of the quotient",
  "div.self": "a number divided by itself",
  "eq.decide_addend": "write as a missing part",
  "eq.decide_difference": "write as a difference",
  "eq.decide_factor": "write as a missing factor",
  "eq.decide_quotient": "write as a quotient",
  "eq.write_difference": "equation with a difference",
  "eq.write_missing_addend": "equation with a missing part",
  "eq.write_missing_factor": "equation with a missing factor",
  "eq.write_product": "equation with a product",
  "eq.write_quotient": "equation with a quotient",
  "fac.decide_go_on": "a pair or go on",
  "fac.decide_stop": "try or stop",
  "fac.is_prime": "prime or not",
  "frac.cmp_like": "same-size parts",
  "frac.decide_num_same": "same number of parts",
  "frac.decide_same": "same-size parts or scale",
  "frac.meth_common": "common denominator",
  "frac.meth_find_scale": "find the scale",
  "frac.meth_gap": "short of a whole",
  "frac.meth_half": "against one half",
  "frac.meth_numerators": "sizes of the parts",
  "frac.meth_one": "against one whole",
  "frac.meth_tenths": "tenths as hundredths",
  "frac.unit_count": "count the parts of a size",
  "frac.via_benchmark": "which side of one half",
  "frac.via_gap": "the piece missing",
  "frac.via_numerators": "bigger parts",
  "frac.whole_as": "a whole in parts",
  "geo.rect_sides": "sides of the rectangle",
  "geo.side_count": "number of sides",
  "ins.decide_here": "place it or go lower",
  "line.count_on": "count the ticks",
  "logic.and": "both true",
  "logic.and_not": "one but not the other",
  "meth.add_known_first": "how to take away",
  "meth.add_sides": "add the four sides",
  "meth.combine_first": "add first",
  "meth.divide": "divide or multiply",
  "meth.double_sum": "double a length plus a width",
  "meth.each_then_add": "multiply each first",
  "meth.recall_factor": "recall a times fact",
  "meth.recall_part": "recall an adding fact",
  "meth.subtract": "subtract or add",
  "meth.subtract_each": "take each away",
  "meth.sum_first": "add, then multiply",
  "meth.times_each": "multiply each, then add",
  "meth.twice_each": "double each side",
  "mix.decide_keep": "make a whole or keep",
  "mix.decide_no_trade": "trade a whole or not",
  "mix.decide_wholes_differ": "wholes or fractions",
  "mix.meth_convert": "all in parts",
  "mix.meth_wholes": "wholes and parts apart",
  "mul.double": "double",
  "mul.fact": "multiply two digits",
  "mul.missing_fact": "missing factor",
  "mul.one": "times one",
  "mul.square_fact": "a number times itself",
  "name.read": "read the number",
  "ord.by_digit": "rank by a digit",
  "ord.by_places": "rank by places",
  "ord.decide_next_place": "settled or next place",
  "ord.meth_insert": "one by one",
  "ord.meth_line_up": "line them up",
  "pv.add_ten": "add the ten",
  "pv.bring_down": "bring a digit down",
  "pv.combine": "put the digits together",
  "pv.compose": "read the answer off the chart",
  "pv.count_places": "count the places",
  "pv.count_units": "the ones left",
  "pv.decide_no_term": "a term or none",
  "pv.digit_up": "one more in a place",
  "pv.div10": "divide by ten",
  "pv.half_unit": "half of a place",
  "pv.place_ratio": "ten times the place",
  "pv.tens": "the tens",
  "pv.tens_count": "how many tens",
  "pv.tenths_of": "hundredths to tenths",
  "pv.term_hundred_thousands": "value of the hundred-thousands",
  "pv.term_hundreds": "value of the hundreds",
  "pv.term_ten_thousands": "value of the ten-thousands",
  "pv.term_tens": "value of the tens",
  "pv.term_thousands": "value of the thousands",
  "pv.times10": "ten hundredths in each tenth",
  "pv.times_pow10": "times ten, a hundred or a thousand",
  "pv.unit_product": "the place of a product",
  "pv.units_in": "how many in one",
  "rel.area": "area",
  "rel.area_side": "side from the area",
  "rel.arrays": "rows times columns",
  "rel.equal_groups_total": "total of equal groups",
  "rel.how_many_groups": "how many groups",
  "rel.join": "put together",
  "rel.perimeter": "distance around",
  "rel.same_count": "groups of one of each",
  "rel.share_equally": "share equally",
  "rel.square_area": "side of a square from its area",
  "rel.square_perimeter": "distance around a square",
  "rel.take_away": "take away",
  "rem.decide_drop": "what is left over",
  "rnd.decide_down": "round up or down",
  "rnd.decide_down_half": "past halfway or not",
  "rnd.meth_digit": "next digit",
  "rnd.meth_halfway": "halfway number",
  "scale.one_interval": "one interval's worth",
  "sub.decide_lend_here": "take one here or further",
  "sub.decide_no_regroup": "regroup or not",
  "sub.fact": "subtract two digits",
  "sub.lend": "take one from a place",
  "sub.self": "a digit take itself",
  "test.divides": "in the times table",
  "test.ends_0_or_5": "ends in 0 or 5",
  "test.equal": "the same number",
  "test.even": "even",
  "test.is_equal": "equal",
  "test.is_greater": "greater",
  "test.is_less": "less",
  "test.relation": "the sign agrees",
  "test.zero": "nothing left",
  "unit.compare": "which unit is longer",
  "unit.factor": "small units in one big unit",
  "unit.perimeter": "unit of the distance around",
};

export const KIT: TemplateKit = {
  typeName(rule: string): string | undefined {
    return TYPE_NAMES[rule];
  },
  responses(template: string, step: CompiledStep, _givens: Record<string, unknown>, at: StepAt): Language {
    const c = COMMITS?.[at.problem]?.[String(at.trace)]?.[at.id];
    if (!c) throw new Error(`grade4 kit: the translation record has no commit ${at.problem} trace ${at.trace} ${at.id} (${step.rule}, ${template}); run the record and instances stages`);
    return { listed: c.listed, size: c.size };
  },
  givenCarrier(layoutId: string, name: string, value: unknown): string {
    // the chart layout (note 79 §2): a number written in sits in its row, each digit on its own cell
    if (layoutId === "chart" && /#\d+$/.test(name) && (isInt(value) || (typeof value === "string" && numeral(value)))) return "digit-cell";
    return /#\d+$/.test(name) ? componentCarrier(name, value) : carrierOf(name, value);
  },
  productCarrier(template: string, step: CompiledStep): string {
    const c = PRODUCT[template];
    if (!c) throw new Error(`grade4 kit: no product carrier for template ${template} (${step.rule})`);
    return c;
  },
};
