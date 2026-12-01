// A family laid out on a chart (theory/79 §2): each product sits in the cell the record reserves for
// it, the numbers written into the chart sit on its given rows, and an answer cell takes no gesture
// until the decision on the value it is written from is committed.
import { describe, expect, it } from "vitest";
import { compileItem, type StepAt, type TemplateKit } from "./compile";
import { g10Conformance } from "./conformance";
import { enumerateRoutes } from "./enumerate";
import { Session } from "./session";
import type { BankProblem, ChartCell, Translation } from "./types";

// 47 + 38 as note 79 §2.2 walks it: the ones carry, the tens do not
const problem: BankProblem = {
  id: "c1", family: "addc", givens: { a: 47, b: 38 },
  traces: [{ method: "columns", steps: [
    { id: "s1", rule: "pv.split", inputs: ["given:a"], result: [7, 4], reason: "write 47 in the chart" },
    { id: "s2", rule: "pv.split", inputs: ["given:b"], result: [8, 3], reason: "write 38 in the chart" },
    { id: "s3", rule: "add.fact", inputs: ["step:s1#0", "step:s2#0"], result: 15, reason: "7 and 8" },
    { id: "s4", rule: "add.decide_carry", kind: "decision", inputs: ["step:s3"], result: "carry", options: ["carry", "no carry"], feature: "10 or more", reason: "15 is 10 or more" },
    { id: "s5", rule: "pv.ones", inputs: ["step:s3"], result: 5, reason: "write the 5" },
    { id: "s6", rule: "pv.tens", inputs: ["step:s3"], result: 1, reason: "carry the 1" },
    { id: "s7", rule: "add.fact", inputs: ["step:s1#1", "step:s2#1"], result: 7, reason: "4 and 3" },
    { id: "s8", rule: "add.fact", inputs: ["step:s7", "step:s6"], result: 8, reason: "and the carried 1" },
    { id: "s9", rule: "add.decide_carry", kind: "decision", inputs: ["step:s8"], result: "no carry", options: ["carry", "no carry"], feature: "10 or more", reason: "8 is less than 10" },
    { id: "s10", rule: "copy", inputs: ["step:s8"], result: 8, reason: "bring the 8 down" },
    { id: "s11", rule: "pv.compose", inputs: ["step:s5", "step:s10"], result: 85, reason: "read the answer off the chart" },
  ] }],
};
const PLACES: Record<string, [number, string, number]> = {
  s3: [0, "add.fact", 1], s5: [0, "pv.ones", 1], s6: [1, "pv.tens", 1], s7: [1, "add.fact", 1], s8: [1, "add.fact", 2], s10: [1, "copy", 1],
};
const place = (at: StepAt) => PLACES[at.id];
const writtenIn = (at: StepAt) => at.id === "s1" || at.id === "s2"; // the fixture's pv.split steps
const cells: ChartCell[] = [0, 1, 2].flatMap((col) => [
  { id: `w${col}a`, column: col, row: "working" as const, index: 0 }, { id: `w${col}b`, column: col, row: "working" as const, index: 1 },
  { id: `a${col}`, column: col, row: "answer" as const, index: 0 }, { id: `k${col}`, column: col, row: "carry" as const, index: 0 },
]);
const tr: Translation = {
  types: {
    "pv.split": { mode: "entry", template: "chart-field" }, "add.fact": { mode: "drag", template: "number-board" },
    "add.decide_carry": { mode: "drag", template: "option-drop" }, "pv.ones": { mode: "drag", template: "tile-to-cell" },
    "pv.tens": { mode: "drag", template: "tile-to-cell" }, "copy": { mode: "drag", template: "slot-fill" },
    "pv.compose": { mode: "entry", template: "number-field" },
  },
  conventions: { carriers: ["number-card", "option-chip", "chart-cell", "answer-slot"] },
  families: { addc: { layout_id: "chart", chart: { columns: 3, given_rows: 2, cells },
    rows: { "0|add.fact|1": "working", "0|pv.ones|1": "answer", "1|pv.tens|1": "carry", "1|add.fact|1": "working", "1|add.fact|2": "working", "1|copy|1": "answer" },
    tray: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] } },
};
const kit: TemplateKit = {
  responses: (template, step) => {
    if (template === "option-drop") return step.options ?? [];
    if (template === "number-board") return Array.from({ length: 20 }, (_, i) => JSON.stringify(i));
    if (template === "tile-to-cell") return Array.from({ length: 10 }, (_, i) => JSON.stringify(i));
    if (template === "chart-field") return { listed: [step.result, JSON.stringify([0])], size: 10_000_000 };
    return { listed: [step.result, JSON.stringify(0)], size: 10_000_000 };
  },
  givenCarrier: () => "number-card",
  productCarrier: (template) => (template === "option-drop" ? "option-chip" : template === "number-field" ? "answer-slot" : "chart-cell"),
};
const opts = { prompt: "Add 47 and 38.", base: new Set<string>(), place, writtenIn };

describe("a chart family (theory/79 §2)", () => {
  const { catalog, item } = compileItem(problem, tr, kit, opts);
  const right = (ses: Session<never> | Session<import("./compile").CState>, rule: string) => ses.offers().find((m) => m.kind === rule && catalog.spec(m.kind).verdict(ses.state, m).ok)!;

  it("puts each product in its reserved cell and each number written in on a given row", () => {
    const ses = new Session(catalog, item, "lesson", () => 0);
    expect(item.layout?.chart?.columns).toBe(3);
    expect(item.layout?.tray).toHaveLength(10);
    ses.commit(right(ses, "pv.split")); ses.commit(right(ses, "pv.split"));
    ses.commit(right(ses, "add.fact"));
    const at = Object.fromEntries(item.display!(ses.state).filter((c) => c.at).map((c) => [c.at, c.value]));
    expect(at).toEqual({ "row:0": "[7,4]", "row:1": "[8,3]", w0a: 15 });
  });

  it("names each tile or slot commit's cell, and the answer cell waits for its column's decision", () => {
    const ses = new Session(catalog, item, "lesson", () => 0);
    for (const r of ["pv.split", "pv.split", "add.fact"]) ses.commit(right(ses, r));
    expect(ses.offers().some((m) => m.kind === "pv.ones")).toBe(false); // the ones' carry decision is not committed
    ses.commit(right(ses, "add.decide_carry"));
    const ones = right(ses, "pv.ones");
    expect(item.cellOf!(String(ones.args[0]))).toBe("a0");
    expect(item.cellOf!(String(right(ses, "pv.tens").args[0]))).toBe("k1");
  });

  it("reads the given rows off the record's given cells, and puts every product in a cell on a chart-cell", () => {
    const given = [0, 1, 2].flatMap((col) => [0, 1].map((i) => ({ id: `g${col}${i}`, column: col, row: "given" as const, index: i })));
    const t2 = { ...tr, families: { addc: { ...tr.families!.addc, chart: { columns: 3, cells: [...given, ...cells] } } } };
    const c = compileItem(problem, t2, { ...kit, productCarrier: () => "answer-slot" }, opts);
    const ses = new Session(c.catalog, c.item, "lesson", () => 0);
    for (const r of ["pv.split", "pv.split", "add.fact"]) ses.commit(ses.offers().find((m) => m.kind === r && c.catalog.spec(m.kind).verdict(ses.state, m).ok)!);
    const shown = c.item.display!(ses.state).filter((x) => x.at);
    expect(shown.find((x) => x.at === "w0a")?.template).toBe("chart-cell");
    expect(shown.find((x) => x.at === "row:1")?.template).toBe("answer-slot"); // a number written in keeps the kit's carrier
  });

  it("writes each number into the chart's next free row, in the order the player writes them", () => {
    const ses = new Session(catalog, item, "lesson", () => 0);
    const split = ses.offers().filter((m) => m.kind === "pv.split" && catalog.spec(m.kind).verdict(ses.state, m).ok);
    ses.commit(split.find((m) => m.args[1] === "[8,3]")!);
    expect(item.display!(ses.state).find((c) => c.at === "row:0")?.value).toBe("[8,3]");
  });

  it("passes G10", () => {
    expect(g10Conformance(item, enumerateRoutes(catalog, item), { c1: problem }).pass).toBe(true);
  });

  it("gives a commit two methods share one cell, by the least colouring where the per-trace ranks disagree (theory/101 Rule C″)", () => {
    const steps = problem.traces[0].steps;
    const x0 = { id: "x0", rule: "add.fact", inputs: ["step:s2#0", "step:s1#0"], result: 15, reason: "8 and 7" };
    const y0 = { id: "y0", rule: "add.fact", inputs: ["step:s2#1", "step:s1#1"], result: 7, reason: "3 and 4" }; // only the first method's
    const two: BankProblem = { ...problem, traces: [{ method: "columns", steps: [...steps.slice(0, 10), y0, steps[10]] }, { method: "other", steps: [steps[0], steps[1], x0, ...steps.slice(2)] }] };
    const placeX = (at: StepAt) => (at.id === "x0" ? [0, "add.fact", 1] as [number, string, number] : at.id === "y0" ? [2, "add.fact", 1] as [number, string, number] : place(at));
    const tr2 = { ...tr, families: { addc: { ...tr.families!.addc, rows: { ...tr.families!.addc.rows, "2|add.fact|1": "working" as const } } } };
    const c = compileItem(two, tr2, kit, { ...opts, place: placeX });
    const ses = new Session(c.catalog, c.item, "lesson", () => 0);
    for (const r of ["pv.split", "pv.split"]) ses.commit(ses.offers().find((m) => m.kind === r && c.catalog.spec(m.kind).verdict(ses.state, m).ok)!);
    const facts = ses.offers().filter((m) => m.kind === "add.fact" && c.catalog.spec(m.kind).verdict(ses.state, m).ok);
    const cells = facts.map((m) => c.item.cellOf!(String(m.args[0]))).sort();
    // 7 + 8 (both methods; per-trace ranks 0 and 1) keeps w0a and 8 + 7 takes w0b; 4 + 3 and 3 + 4 are
    // in their own columns
    expect(cells).toEqual(["w0a", "w0b", "w1a", "w2a"]);
  });

  it("writes each direction as the move to make, from the template's law and the inputs as shown (decision 2026-11-24 annotated solutions)", () => {
    const laws = { "number-board": { pick: { binds: "ports", order: "ordered", state: "any" }, drop: { on: "board-detent", among: "board" } },
      "option-drop": { pick: { binds: "ports", order: "ordered", state: "any" }, drop: { on: "option-chip", among: "vocabulary" } },
      "tile-to-cell": { pick: { binds: "one", state: "tray" }, drop: { on: "chart-cell", among: "cell-of-product" } } };
    const t3 = { ...tr, conventions: { ...tr.conventions, laws, field_templates: { "chart-field": { parse: "digits, lowest place first" } } } };
    const n = (k: number): [string, null, number, number][] => Array.from({ length: k }, () => ["number", null, 1, 1]);
    const ports = { "add.fact": { sigs: [n(2)], extras: null }, "add.decide_carry": { sigs: [n(1)], extras: null } };
    const sortOf = (v: string): [string, null][] => (typeof JSON.parse(v) === "number" ? [["number", null]] : []);
    const reading = { cap: null, repeaters: null, repStar: false, repBounded: true, reach: "sort" as const };
    const c = compileItem(problem, t3 as Translation, kit, { ...opts, ports, sortOf, reading });
    const dirs = c.item.script!.map((x) => x.direction);
    expect(dirs.slice(0, 5)).toEqual(["Pick 47, then type 47 in the chart field.", "Pick 38, then type 38 in the chart field.",
      "Drag 7 and 8 onto 15 on the number board.", "Drag 15 onto \"carry\".", "Drag the 5 tile onto its cell in the chart."]);
    expect(dirs.every((d) => !/given:|product:/.test(d ?? ""))).toBe(true);
  });

  it("refuses a chart family without its chart, its rows, a place for its steps, or room in a column", () => {
    expect(() => compileItem(problem, { ...tr, families: { addc: { layout_id: "chart" } } }, kit, opts)).toThrow(/no chart and rows/);
    expect(() => compileItem(problem, tr, kit, { ...opts, place: undefined })).toThrow(/places of the trace steps/);
    const narrow = { ...tr, families: { addc: { ...tr.families!.addc, chart: { columns: 3, given_rows: 2, cells: cells.filter((c) => c.id !== "w1b") } } } };
    expect(() => compileItem(problem, narrow, kit, opts)).toThrow(/needs 2 working cells/);
  });
});
