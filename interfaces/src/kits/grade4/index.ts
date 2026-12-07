// Grade 4's kit: the published carrier each value sits on, and the words a carrier shows. A chosen input of
// the interfaces stage (engine/skill.ts Kit). Grade 4 has one layout: the page's values in their stated
// order on a neutral rack (numbers as number-cards, pictures as figures, each clause of a story as a
// phrase-card), and each act's product on the carrier of its component's template.
import type { Kit } from "../../engine/skill";
import types from "../../../../content/grade4/procedure/translation_types.json";

const isInt = (v: unknown) => typeof v === "number" && Number.isInteger(v);
const numeral = (v: string) => /^\d+$/.test(v);
const decimal = (v: string) => /^\d*\.\d+$/.test(v);
const fraction = (v: string) => /^\d+\/\d+$/.test(v);

/** The carrier a value sits on in the rack layout. */
function carrierOf(name: string, value: unknown): string {
  const key = name.replace(/#\d+$/, "");
  if (key === "story") return "phrase-card";
  if (key === "figure") return "figure";
  if (/#\d+$/.test(name) && typeof value === "string" && value.length === 1 && /\d|\./.test(value)) return "digit-cell";
  if (typeof value === "boolean") return "word-card";
  if (isInt(value)) return "number-card";
  if (typeof value === "number") return "decimal-card";
  if (typeof value === "string") {
    if (numeral(value)) return "number-card";
    if (decimal(value)) return "decimal-card";
    if (fraction(value)) return "fraction-card";
    return "word-card";
  }
  if (Array.isArray(value)) {
    if (value.every(isInt)) return "number-card";
    if (value.every((x) => typeof x === "string")) return value.every((x) => decimal(x as string)) ? "decimal-card" : "word-card";
    return "figure";
  }
  if (value && typeof value === "object") return "text" in (value as object) ? "phrase-card" : "figure";
  return "word-card";
}

const PRODUCT: Record<string, string> = {
  "option-drop": "option-chip",
  "number-board": "board-detent",
  "number-field": "number-card",
  "chart-field": "digit-cell",
  "fraction-field": "fraction-card",
  "decimal-field": "decimal-card",
  "count-unit-field": "decimal-card",
  "pair-field": "number-card",
  "relation-field": "phrase-card",
  "equation-field": "phrase-card",
  "answer-field": "answer-slot",
  "take": "number-card",                                          // a value taken as it is: a card holding it
  "word-field": "word-card",
};
// the chart's place labels, lowest place first (the chart-field's declared places)
const PLACES = ((types as unknown as { conventions: { field_templates: Record<string, { places?: string[] }> } }).conventions.field_templates["chart-field"]?.places) ?? [];

export const KIT: Kit = {
  carrier: carrierOf,
  product(template: string): string {
    const c = PRODUCT[template];
    if (!c) throw new Error(`grade4 kit: no product carrier for template ${template}`);
    return c;
  },
  face(carrier: string, value: unknown): string | undefined {
    if (carrier === "place-label" && typeof value === "number") return PLACES[value];
    return undefined;
  },
};
