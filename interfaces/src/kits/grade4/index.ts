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
import names from "../../../../content/grade4/names.json";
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
// each step type's short player-facing name, from content/grade4/names.json (chosen inputs, written by hand)
const TYPE_NAMES: Record<string, string> = (names as { types: Record<string, string> }).types;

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
