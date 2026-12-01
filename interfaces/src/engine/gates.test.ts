// The gates must catch what they claim to catch: each test plants one violation. The fixture is a
// compiled item (note 56 §4), subject-neutral: 27 + 45 with a column method and a tens-first method.
import { describe, expect, it } from "vitest";
import { compileItem, type CState, type TemplateKit } from "./compile";
import { enumerateRoutes } from "./enumerate";
import { g11Presentation, g2ModeBlind, g3NoAutomation, g5Guide, g7Routes, g8WrongOptions, sentences } from "./gates";
import { Catalog } from "./session";
import type { BankProblem, Item, MoveSpec, SkillModule, Translation } from "./types";

const problem: BankProblem = {
  id: "q1", family: "add2", givens: { a: [2, 7], b: [4, 5] },
  traces: [
    { method: "columns", steps: [
      { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "add the ones" },
      { id: "s2", rule: "add.decide_carry", kind: "decision", inputs: ["step:s1"], result: "carry", options: ["carry", "no carry"], feature: "10 or more", reason: "12 is 10 or more" },
      { id: "s3", rule: "add.tens_carry", inputs: ["given:a#0", "given:b#0", "step:s2"], result: 7, reason: "the tens and the carried ten" },
      { id: "s4", rule: "write.two", inputs: ["step:s3", "step:s1"], result: 72, reason: "7 tens and 2 ones" },
    ] },
    { method: "tens_first", steps: [
      { id: "t1", rule: "add.tens", inputs: ["given:a#0", "given:b#0"], result: 60, reason: "20 and 40" },
      { id: "t2", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "7 and 5" },
      { id: "t3", rule: "add.whole", inputs: ["step:t1", "step:t2"], result: 72, reason: "60 and 12" },
    ] },
  ],
};
const tr: Translation = { types: {
  "add.ones": { mode: "drag", template: "number-board" }, "add.decide_carry": { mode: "drag", template: "option-drop" },
  "add.tens_carry": { mode: "drag", template: "number-board" }, "write.two": { mode: "entry", template: "number-field" },
  "add.tens": { mode: "drag", template: "number-board" }, "add.whole": { mode: "entry", template: "number-field" },
}, conventions: { carriers: ["number-card", "option-chip", "answer-slot"] }, families: { add2: { layout_id: "rack" } } };
const kit: TemplateKit = {
  responses: (template, step) => (template === "option-drop" ? step.options ?? [] : Array.from({ length: 100 }, (_, i) => JSON.stringify(i))),
  givenCarrier: () => "number-card",
  productCarrier: (template) => (template === "option-drop" ? "option-chip" : "answer-slot"),
};
const { catalog, item } = compileItem(problem, tr, kit, { prompt: "Add 27 and 45.", base: new Set(), roles: { "add.decide_carry": "choose" } });
const mods = [...catalog.modules.values()];
/** The catalog with one unit's module replaced. */
const swap = (unit: string, f: (m: SkillModule<CState>) => SkillModule<CState>) => new Catalog<CState>([], mods.map((m) => (m.unit === unit ? f(m) : m)), catalog.audit);
const patch = (unit: string, p: Partial<MoveSpec<CState>>) => swap(unit, (m) => ({ ...m, moves: [{ ...m.moves[0], ...p }] }));

describe("gates catch planted violations", () => {
  it("the fixture passes the gates the plants break", () => {
    expect(g3NoAutomation(catalog, [item], {}).findings).toEqual([]);
    expect(g2ModeBlind(catalog, [item], 4).findings).toEqual([]);
    expect(g8WrongOptions(catalog, item).findings).toEqual([]);
    expect(g5Guide(catalog, item).findings).toEqual([]);
  });
  it("G3: a move that reports another unit's step", () => {
    const ones = mods.find((m) => m.unit === "add.ones")!.moves[0];
    const cat = patch("add.ones", { apply: (s, m) => { const r = ones.apply(s, m); return { state: r.state, effects: [...r.effects, { kind: "product", unit: "add.tens" }] }; } });
    expect(g3NoAutomation(cat, [item], {}).pass).toBe(false);
  });
  it("G3: a move that silently makes another step's product (read off the state, not its report)", () => {
    const ones = mods.find((m) => m.unit === "add.ones")!.moves[0];
    const tens = [...catalog.modules.get("add.tens")!.oracle!(item.givens(0))][0];
    const cat = patch("add.ones", { apply: (s, m) => {
      const r = ones.apply(s, m);
      const done = catalog.spec("add.tens").apply(r.state, tens).state.done; // the tens product, written unasked
      return { state: { ...r.state, done }, effects: r.effects };
    } });
    expect(g3NoAutomation(cat, [item], {}).pass).toBe(false);
  });
  it("G3: a skill module that calls an oracle", () => {
    expect(g3NoAutomation(catalog, [item], { "kits/x.ts": "const xs = mod.oracle?.(s);" }).pass).toBe(false);
  });
  it("G2: a module that reads a mode from a closure", () => {
    expect(g2ModeBlind(catalog, [item], 1, { "kits/x.ts": "const offers = (s) => (currentMode === 'lesson' ? [] : all(s));" }).pass).toBe(false);
  });
  it("G2: the gesture field is not a mode, but every way to read the session's still is", () => {
    const g2 = (src: string) => g2ModeBlind(catalog, [item], 1, { "kits/x.ts": src }).pass;
    // the step type's gesture, declared and read from the translation record (§7.18 rule 7d)
    expect(g2("const sp = {\n    mode: tr.types[rule].mode,\n    template: t };")).toBe(true);
    expect(g2("const sp = { kind, mode: \"drag\" };")).toBe(true);
    // leaks: a mode's name, the session's type, a session, a mode read off anything else
    expect(g2("const sp = { mode: ctx.mode };")).toBe(false);
    expect(g2("if (s.mode) return [];")).toBe(false);
    expect(g2("const sp = { mode: m === 'test' ? 'drag' : 'entry' };")).toBe(false);
    expect(g2("import type { Mode } from './session';")).toBe(false);
    expect(g2("const go = (x: Session<S>) => x.offers();")).toBe(false);
    expect(g2("let mode = read(); const sp = { mode: mode };")).toBe(false);
    // review 3: a mode: key is exempt only with a gesture's value
    expect(g2("const { mode: m } = ctx;")).toBe(false);
    expect(g2("const sp = { kind: 'a', mode: currentSessionMode() };")).toBe(false);
    expect(g2("const sp = { mode: tr.types[rule].mode, other: ctx.mode };")).toBe(false);
    expect(g2("type G = { mode?: \"drag\" | \"entry\" };")).toBe(true);
  });
  it("G3: an oracle defined as forwarding to another oracle is not a call; any other call still is", () => {
    const g3 = (src: string) => g3NoAutomation(catalog, [item], { "engine/compile.ts": src }).pass;
    expect(g3("    return {\n      oracle: (s) => of(s, unit)?.oracle?.(s) ?? [],\n    };")).toBe(true);
    expect(g3("      oracle: (s) => of(s, unit)?.oracle?.(s) ?? [], offers: () => mod.oracle?.(t),")).toBe(false);
    expect(g3("      oracle: (s) => of(s, unit)?.oracle?.(t) ?? [],")).toBe(false);
    expect(g3("      offers: (s) => of(s, unit)?.oracle?.(s) ?? [],")).toBe(false);
    // review 4, G3-1: an oracle call before the forward on the same line
    expect(g3("      oracle: (s) => session.commit(mod.oracle(s)[0]) && of(s, unit)?.oracle?.(s) ?? [],")).toBe(false);
    expect(g3("      oracle: (s) => autoplay(kit.oracle(s)) || of(s, unit).oracle(s)")).toBe(false);
    expect(g3("      oracle: (s) => (commit(other.oracle(s)[0]), of(s, unit)?.oracle?.(s) ?? []),")).toBe(false);
  });
  it("G3: a view that calls an oracle", () => {
    expect(g3NoAutomation(catalog, [item], { "ui/view.tsx": "const xs = mod.oracle?.(s);" }).pass).toBe(false);
  });
  it("G2: a move function that takes a mode", () => {
    const ones = mods.find((m) => m.unit === "add.ones")!.moves[0];
    const cat = patch("add.ones", { offers: ((s: CState, mode?: string) => (mode === "lesson" ? [] : ones.offers(s))) as MoveSpec<CState>["offers"] });
    expect(g2ModeBlind(cat, [item], 2).pass).toBe(false);
  });
  it("G8: a choice offered with only the right option", () => {
    const right = item.script.find((x) => x.move.kind === "add.decide_carry")!.move;
    const dec = mods.find((m) => m.unit === "add.decide_carry")!.moves[0];
    const cat = patch("add.decide_carry", { offers: (s) => dec.offers(s).filter((m) => m.args[1] === right.args[1]) });
    expect(g8WrongOptions(cat, item).pass).toBe(false);
  });
  it("G5: a guide step with no goal", () => {
    const bad: Item<CState> = { ...item, script: [{ ...item.script[0], goal: "" }, ...item.script.slice(1)] };
    expect(g5Guide(catalog, bad).pass).toBe(false);
  });
  it("G7: units on some admitted routes but not all (a tie)", () => {
    const r = g7Routes(catalog, item, enumerateRoutes(catalog, item), new Set());
    expect(r.pass).toBe(false);
    expect(r.findings.join(" ")).toMatch(/tie/);
  });

  describe("G11 presentation (note 15 §7.18 rule 13)", () => {
    const none = enumerateRoutes(catalog, item);
    it("passes when every move declares its type's mode and template", () => {
      expect(g11Presentation(catalog, item, none, tr).findings).toEqual([]);
    });
    it("fails a field where the translation assigns a drag", () => {
      const t2: Translation = { ...tr, types: { ...tr.types, "write.two": { mode: "drag", template: "number-field" } } };
      expect(g11Presentation(catalog, item, none, t2).pass).toBe(false);
    });
    it("fails without a translation record", () => {
      expect(g11Presentation(catalog, item, none, undefined).pass).toBe(false);
    });
    it("fails a prompt of three sentences", () => {
      expect(sentences("Draw it. Then join them. Done.")).toBe(3);
      expect(g11Presentation(catalog, { ...item, prompt: "Draw it. Then join them. Done.", promptFor: undefined }, none, tr).pass).toBe(false);
    });
  });
});
