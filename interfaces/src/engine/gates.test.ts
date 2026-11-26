// The gates must catch what they claim to catch: each test plants one violation.
import { describe, expect, it } from "vitest";
import { enumerateRoutes } from "./enumerate";
import { g11Presentation, g2ModeBlind, g3NoAutomation, g5Guide, g7Routes, g8WrongOptions, sentences } from "./gates";
import type { Enumeration } from "./enumerate";
import { Catalog } from "./session";
import type { MoveSpec, SkillModule } from "./types";
import { BASE_MODULES } from "../euclid/kit/base";
import { audit, type EState } from "../euclid/kit/state";
import { RADII, SUB, TRANS } from "../euclid/skills/inferences";
import { EQUILATERAL_TOOL } from "../euclid/skills/tools";
import { equilateralGate, radiiGate } from "../euclid/skills/items";
import { catalog } from "../euclid/catalog";

const swapRadii = (patch: Partial<MoveSpec<EState>>): Catalog<EState> => {
  const mod: SkillModule<EState> = { ...RADII, moves: [{ ...RADII.moves[0], ...patch }] };
  return new Catalog(BASE_MODULES, [mod, TRANS, SUB, EQUILATERAL_TOOL], audit);
};

describe("gates catch planted violations", () => {
  it("G3: a move that performs another unit's step", () => {
    const join = BASE_MODULES.find((m) => m.unit === "op.join")!;
    const bad: SkillModule<EState> = { ...join, moves: [{ ...join.moves[0], apply: (s, m) => {
      const r = join.moves[0].apply(s, m);
      return { state: r.state, effects: [...r.effects, { kind: "draw", unit: "inf.radii" }] };
    } }] };
    const cat = new Catalog(BASE_MODULES.map((b) => (b.unit === "op.join" ? bad : b)), [RADII, TRANS, SUB, EQUILATERAL_TOOL], audit);
    expect(g3NoAutomation(cat, [equilateralGate], {}).pass).toBe(false);
  });
  it("G3: a base move that silently writes a statement (reports only its drawing)", () => {
    const join = BASE_MODULES.find((m) => m.unit === "op.join")!;
    const bad: SkillModule<EState> = { ...join, moves: [{ ...join.moves[0], apply: (s, m) => {
      const r = join.moves[0].apply(s, m);
      const f = { id: `f${r.state.nFact + 1}`, s: ["AB", "AC"] as [string, string], rule: "inf.radii", prem: [], sound: true };
      return { state: { ...r.state, facts: [...r.state.facts, f], nFact: r.state.nFact + 1 }, effects: r.effects };
    } }] };
    const cat = new Catalog(BASE_MODULES.map((b) => (b.unit === "op.join" ? bad : b)), [RADII, TRANS, SUB, EQUILATERAL_TOOL], audit);
    expect(g3NoAutomation(cat, [equilateralGate], {}).pass).toBe(false);
  });
  it("G3: a skill module that calls an oracle", () => {
    expect(g3NoAutomation(catalog, [radiiGate], { "euclid/skills/x.ts": "const xs = mod.oracle?.(s);" }).pass).toBe(false);
  });
  it("G2: a module that reads a mode from a closure", () => {
    expect(g2ModeBlind(catalog, [radiiGate], 1, { "euclid/skills/x.ts": "const offers = (s) => (currentMode === 'lesson' ? [] : all(s));" }).pass).toBe(false);
  });
  it("G2: the gesture field is not a mode, but every way to read the session's still is", () => {
    const g2 = (src: string) => g2ModeBlind(catalog, [radiiGate], 1, { "kits/x.ts": src }).pass;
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
  it("G3: a view that calls an oracle", () => {
    expect(g3NoAutomation(catalog, [radiiGate], { "euclid/ui/view.tsx": "const xs = mod.oracle?.(s);" }).pass).toBe(false);
  });
  it("G2: a move function that takes a mode", () => {
    const cat = swapRadii({ offers: ((s: EState, mode?: string) => (mode === "lesson" ? [] : RADII.moves[0].offers(s))) as MoveSpec<EState>["offers"] });
    expect(g2ModeBlind(cat, [radiiGate], 2).pass).toBe(false);
  });
  it("G8: a choice offered with only the right option", () => {
    const cat = swapRadii({ offers: () => [radiiGate.script[0].move] });
    expect(g8WrongOptions(cat, radiiGate).pass).toBe(false);
  });
  it("G5: a guide step with no goal", () => {
    const item = { ...radiiGate, script: [{ ...radiiGate.script[0], goal: "" }] };
    const cat = new Catalog(BASE_MODULES, [{ ...RADII, annotations: {} }, TRANS, SUB, EQUILATERAL_TOOL], audit);
    expect(g5Guide(cat, item).pass).toBe(false);
  });
  it("G7: a palette that opens a shortcut (the tool inside its own gate)", () => {
    const item = { ...equilateralGate, palette: [...equilateralGate.palette, "tool.equilateral"] };
    const e = enumerateRoutes(catalog, item, { stateLimit: 200000 });
    const r = g7Routes(catalog, item, e, new Set());
    expect(r.pass).toBe(false);
    expect(r.findings.join(" ")).toMatch(/tie/);
  }, 120_000);

  describe("G11 presentation (note 15 §7.18 rule 13)", () => {
    const withMode = (m: SkillModule<EState>, mode: "drag" | "entry"): SkillModule<EState> => ({ ...m, moves: m.moves.map((x) => ({ ...x, mode, template: mode === "drag" ? "t-drag" : "t-field" })) });
    const skills = [RADII, TRANS, SUB, EQUILATERAL_TOOL];
    const all = [...BASE_MODULES, ...skills];
    const tr = { types: Object.fromEntries(all.map((m) => [m.unit, { mode: "drag" as const, template: "t-drag" }])) };
    const none: Enumeration = { item: radiiGate.id, budget: radiiGate.budget, exhausted: true, depthCompleted: radiiGate.budget, states: 0, routes: [], forced: [], possible: [] };
    const good = new Catalog(BASE_MODULES.map((b) => withMode(b, "drag")), skills.map((m) => withMode(m, "drag")), audit);
    it("passes when every move declares its type's mode and template", () => {
      expect(g11Presentation(good, radiiGate, none, tr).findings).toEqual([]);
    });
    it("fails a field where the translation assigns a drag", () => {
      const bad = new Catalog(BASE_MODULES.map((b) => withMode(b, "drag")), [withMode(RADII, "entry"), ...skills.slice(1).map((m) => withMode(m, "drag"))], audit);
      expect(g11Presentation(bad, radiiGate, none, tr).pass).toBe(false);
    });
    it("fails without a translation record", () => {
      expect(g11Presentation(good, radiiGate, none, undefined).pass).toBe(false);
    });
    it("fails a prompt of three sentences", () => {
      expect(sentences("Draw it. Then join them. Done.")).toBe(3);
      expect(g11Presentation(good, { ...radiiGate, prompt: "Draw it. Then join them. Done.", promptFor: undefined }, none, tr).pass).toBe(false);
    });
  });
});
