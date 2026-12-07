// A compiled item conforms to its traces by construction (note 56 §4): its admitted routes are
// exactly the orders the traces allow, its modes and templates are the record's, and compilation
// refuses inputs that cannot give a conforming item.
import { describe, expect, it } from "vitest";
import { compileItem, componentOf, linearExtensions, mergeCatalogs, posedFamily, type TemplateKit } from "./compile";
import { atLesson, freshSize, freshWorst, memberRate, opening, within } from "./skillfree";
import { flattenings, g10Conformance, matchRoute } from "./conformance";
import { enumerateRoutes } from "./enumerate";
import { g11Presentation } from "./gates";
import { contextCounts, g12Carriers } from "./presentation";
import { Session } from "./session";
import type { Rules } from "./rules";
import type { Ports, Reading, Sorted } from "./bindings";
import type { BankProblem, Translation } from "./types";

// 27 + 45, two admitted methods: column addition with a carry decision, and add tens then ones.
const problem: BankProblem = {
  id: "q1", family: "add2", givens: { a: [2, 7], b: [4, 5] },
  traces: [
    { method: "columns", steps: [
      { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "add the ones: 7 and 5" },
      { id: "s2", rule: "add.decide_carry", kind: "decision", inputs: ["step:s1"], result: "carry", options: ["carry", "no carry"], feature: "the ones make 10 or more", reason: "12 is 10 or more" },
      { id: "s3", rule: "add.tens_carry", inputs: ["given:a#0", "given:b#0", "step:s2"], result: 7, reason: "2 and 4 tens and the carried ten" },
      { id: "s4", rule: "write.two", inputs: ["step:s3", "step:s1"], result: 72, reason: "7 tens and the 2 left in the ones" },
    ] },
    { method: "tens_first", steps: [
      { id: "t1", rule: "add.tens", inputs: ["given:a#0", "given:b#0"], result: 60, reason: "20 and 40 make 60" },
      { id: "t2", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "7 and 5 make 12" },
      { id: "t3", rule: "add.whole", inputs: ["step:t1", "step:t2"], result: 72, reason: "60 and 12 make 72" },
    ] },
  ],
};
const tr: Translation = { types: {
  "add.ones": { mode: "drag", template: "number-board" }, "add.decide_carry": { mode: "drag", template: "option-drop" },
  "add.tens_carry": { mode: "drag", template: "number-board" }, "write.two": { mode: "drag", template: "number-field" },
  "add.tens": { mode: "drag", template: "number-board" }, "add.whole": { mode: "drag", template: "number-field" },
}, conventions: { carriers: ["number-card", "option-chip", "answer-slot"] }, families: { add2: { layout_id: "rack" } } };
const kit: TemplateKit = {
  responses: (template, step) => {
    if (template === "option-drop") return step.options ?? [];
    if (template === "number-board") return Array.from({ length: 21 }, (_, i) => JSON.stringify(i)).concat(step.result);
    return Array.from({ length: 100 }, (_, i) => JSON.stringify(i));
  },
  givenCarrier: () => "number-card",
  productCarrier: (template) => (template === "option-drop" ? "option-chip" : "answer-slot"),
};
const opts = { prompt: "Add 27 and 45.", base: new Set<string>() };
// the ports, sorts and reading a `ports` pick needs (note 69 §§4-5): numbers and words, grade 4's (H)
const one = (s: string): Ports["sigs"][number][number] => [s, null, 1, 1];
const PORTS: Record<string, Ports> = {
  "add.ones": { sigs: [[one("number"), one("number")]], extras: null }, "add.tens": { sigs: [[one("number"), one("number")]], extras: null },
  "add.decide_carry": { sigs: [[one("number")]], extras: null }, "add.tens_carry": { sigs: [[one("number"), one("number"), one("word")]], extras: null },
  "write.two": { sigs: [[one("number"), one("number")]], extras: null }, "add.whole": { sigs: [[one("number"), one("number")]], extras: null },
};
const sortOf = (v: string): Sorted => { const x = JSON.parse(v) as unknown; return typeof x === "number" ? [["number", null]] : typeof x === "string" ? [["word", null]] : []; };
const H: Reading = { cap: null, repeaters: null, repStar: false, repBounded: true, reach: "sort" };
const LAWS = { "number-board": { pick: { binds: "ports", order: "ordered", state: "any" }, drop: { on: "board-detent", among: "board" } },
  "option-drop": { pick: { binds: "ports", order: "ordered", state: "any" }, drop: { on: "option-chip", among: "vocabulary" } },
  "number-field": { pick: { binds: "ports", order: "ordered", state: "any" }, drop: null } };
const trF3 = { ...tr, conventions: { ...tr.conventions, laws: LAWS } } as Translation;
const optsF3 = { ...opts, ports: PORTS, sortOf, reading: H };

describe("compiled items (note 56 §4)", () => {
  it("names a step's own board in the direction where the item draws several boards (TemplateKit.typeName; review 4, C2)", () => {
    const named = { ...kit, typeName: (r: string) => ({ "add.ones": "ones", "add.tens_carry": "tens", "add.tens": "tens first" } as Record<string, string>)[r] };
    const { item } = compileItem(problem, trF3, named, optsF3);
    const d = item.script.find((x) => x.move.kind === "add.ones")!.direction;
    expect(d).toMatch(/on the "ones" number board/);
    // a template drawn once in the item is not named
    expect(item.script.find((x) => x.move.kind === "add.decide_carry")!.direction).not.toMatch(/under/);
  });

  it("poses an item on its family's stored instances: own givens, budget, script and grade; answers per seed (Item.at)", () => {
    // 38 + 26, another instance of the family, with its own stored traces
    const other: BankProblem = { id: "add2@1", family: "add2", givens: { a: [3, 8], b: [2, 6] }, traces: [
      { method: "columns", steps: [
        { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 14, reason: "add the ones: 8 and 6" },
        { id: "s2", rule: "add.decide_carry", kind: "decision", inputs: ["step:s1"], result: "carry", options: ["carry", "no carry"], feature: "the ones make 10 or more", reason: "14 is 10 or more" },
        { id: "s3", rule: "add.tens_carry", inputs: ["given:a#0", "given:b#0", "step:s2"], result: 6, reason: "3 and 2 tens and the carried ten" },
        { id: "s4", rule: "write.two", inputs: ["step:s3", "step:s1"], result: 64, reason: "6 tens and the 4 left in the ones" },
      ] },
    ] };
    const base = compileItem(problem, tr, kit, opts), inst = compileItem(other, tr, kit, opts);
    const cat = mergeCatalogs({ q1: base.catalog, "add2@1": inst.catalog });
    const fam = posedFamily(base.item, [() => inst.item], new Set(["add.decide_carry"]));
    expect(fam.at!(0)).toBe(fam);
    const t = new Session(cat, fam, "test", () => 0, 1);
    expect(t.item.id).toBe("add2@1");
    expect(t.item.budget).toBe(4);
    for (const st of t.item.script) expect(t.commit(st.move).verdict.ok).toBe(true);
    expect(t.submit().ok).toBe(true);
    // the bank problem's worked example does not solve the instance
    const c = new Session(cat, fam, "test", () => 0, 1);
    let copied = true;
    try { for (const st of base.item.script) c.commit(st.move); copied = c.submit().ok; } catch { copied = false; }
    expect(copied).toBe(false);
    // seeds past the stored ones wrap round them
    expect(fam.at!(2).id).toBe("add2@1");
    expect(fam.answersOf!(1)).toBe('add.decide_carry: "carry"');
  });

  const { catalog, item, methods } = compileItem(problem, tr, kit, opts);

  it("admits exactly the orders the traces allow", () => {
    const e = enumerateRoutes(catalog, item);
    expect(e.exhausted).toBe(true);
    const got = new Set(e.routes.map((r) => (r.moveList ?? []).map((m) => String(m.args[0])).sort().join("|")));
    const want = new Set(methods.map((m) => m.steps.map((s) => s.key).sort().join("|")));
    expect(got).toEqual(want);
    // an offer names its step by an opaque key: no result shows before the commit (§7.18 rule 7c)
    const offered = catalog.visible(item.palette).flatMap((sp) => sp.offers(item.givens(0)));
    expect(offered.every((m) => /^c\d+$/.test(String(m.args[0])))).toBe(true);
    // and every order of a method replays: the decision is a commit, made after the ones
    const cols = linearExtensions(methods[0]);
    expect(cols.length).toBe(1);
    expect(linearExtensions(methods[1]).length).toBe(2);
  });

  it("offers a step that follows a decision only after the decision (after)", () => {
    const p2: BankProblem = { ...problem, id: "q2", traces: [{ method: "columns", steps: [
      { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "add the ones" },
      { id: "s2", rule: "add.decide_carry", kind: "decision", inputs: ["step:s1"], result: "carry", options: ["carry", "no carry"], feature: "f", reason: "12 is 10 or more" },
      { id: "s3", rule: "add.tens", inputs: ["given:a#0", "given:b#0"], result: 60, reason: "the tens", after: ["step:s2"] },
      { id: "s4", rule: "write.two", inputs: ["step:s3", "step:s1"], result: 72, reason: "write it" },
    ] }] };
    const c = compileItem(p2, tr, kit, opts);
    const exts = linearExtensions(c.methods[0]).map((o) => o.map((sig) => c.methods[0].steps.find((s) => s.sig === sig)!.rule));
    expect(exts).toEqual([["add.ones", "add.decide_carry", "add.tens", "write.two"]]);
  });

  it("takes every mode and template from the translation record", () => {
    for (const sp of catalog.specs.values()) {
      expect(sp.mode).toBe(tr.types[sp.unit].mode);
      expect(sp.template).toBe(tr.types[sp.unit].template);
    }
    const e = enumerateRoutes(catalog, item);
    expect(g11Presentation(catalog, item, e, tr).pass).toBe(true);
  });

  it("passes G10 on an op-only problem", () => {
    const opOnly: BankProblem = { ...problem, traces: [problem.traces[1]] };
    const c = compileItem(opOnly, tr, kit, opts);
    const e = enumerateRoutes(c.catalog, c.item);
    expect(g10Conformance(c.item, e, { q1: opOnly }).pass).toBe(true);
  });

  it("passes G10 with decisions posed as commits and a step that follows a decision (after)", () => {
    const e = enumerateRoutes(catalog, item);
    expect(g10Conformance(item, e, { q1: problem }).pass).toBe(true);
    const p2: BankProblem = { ...problem, id: "q2", traces: [{ method: "columns", steps: [
      { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "add the ones" },
      { id: "s2", rule: "add.decide_carry", kind: "decision", inputs: ["step:s1"], result: "carry", options: ["carry", "no carry"], feature: "f", reason: "12 is 10 or more" },
      { id: "s3", rule: "add.tens", inputs: ["given:a#0", "given:b#0"], result: 60, reason: "the tens", after: ["step:s2"] },
      { id: "s4", rule: "write.two", inputs: ["step:s3", "step:s1"], result: 72, reason: "write it" },
    ] }] };
    const c = compileItem(p2, tr, kit, opts);
    expect(g10Conformance(c.item, enumerateRoutes(c.catalog, c.item), { q2: p2 }).pass).toBe(true);
  });

  it("gives a step repeated in one method its own commit", () => {
    const p3: BankProblem = { ...problem, id: "q3", traces: [{ method: "m", steps: [
      { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "add the ones" },
      { id: "s2", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "again, for the check" },
      { id: "s3", rule: "add.whole", inputs: ["step:s1", "step:s2"], result: 24, reason: "both" },
    ] }] };
    const c = compileItem(p3, tr, kit, opts);
    expect(new Set(c.methods[0].steps.map((s) => s.sig)).size).toBe(3);
    expect(g10Conformance(c.item, enumerateRoutes(c.catalog, c.item), { q3: p3 }).pass).toBe(true);
  });

  it("lets the route search make a repeated step where the move names its inputs (ports)", () => {
    // the repeat has the first's binding and response, so only its occurrence tells the two moves apart
    const p3: BankProblem = { ...problem, id: "q3p", traces: [{ method: "m", steps: [
      { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "add the ones" },
      { id: "s2", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "again, for the check" },
      { id: "s3", rule: "add.whole", inputs: ["step:s1", "step:s2"], result: 24, reason: "both" },
    ] }] };
    const c = compileItem(p3, trF3, kit, optsF3);
    expect(g10Conformance(c.item, enumerateRoutes(c.catalog, c.item), { q3p: p3 }).pass).toBe(true);
  });

  it("counts a field's declared language exactly (m, a) without listing it", () => {
    const field: TemplateKit = { ...kit, responses: (_t, step) => ({ listed: [step.result, JSON.stringify("x")], size: 1000 }) };
    const one: BankProblem = { ...problem, id: "q4", traces: [{ method: "m", steps: [problem.traces[1].steps[0]] }] };
    const c = compileItem(one, tr, field, opts);
    const sp = c.catalog.spec("add.tens"), s0 = c.item.givens(0);
    expect(contextCounts(sp, s0, sp.offers(s0)[0])).toEqual({ m: 1000, a: 1 });
    // a typed value the kit did not list is a wrong response of the field, not an illegal move
    expect(sp.accepts(s0, { kind: "add.tens", args: [sp.offers(s0)[0].args[0], JSON.stringify(55)] })).toBe(true);
  });

  it("keeps every move in a lesson and ends the item at its one submission (theory/127: a try is a fresh problem answered once)", () => {
    const ses = new Session(catalog, item, "lesson", () => 0);
    const wrong = () => ses.offers().find((m) => !catalog.spec(m.kind).verdict(ses.state, m).ok)!;
    for (let i = 0; i < 5; i++) expect(ses.commit(wrong()).accepted).toBe(true); // no move is refused
    expect(ses.refused).toBe(0);
    expect(ses.submit().ok).toBe(false);
    expect(ses.submitted?.ok).toBe(false);
    expect(ses.doneOffered()).toBe(false);
  });

  it("passes on the end state: a wrong move kept off the answer's derivation, or many extra moves, do not fail it", () => {
    const t = new Session(catalog, item, "test", () => 0);
    t.commit(t.offers().find((m) => m.kind === "add.tens" && m.args[1] === JSON.stringify(13))!); // a dead end, kept
    for (const st of item.script) t.commit(st.move);
    expect(t.kept).toBeGreaterThan(item.budget);
    expect(t.submit().ok).toBe(true);
  });

  it("logs each act's inputs and mark; after a wrong commit in a test, acts are graded on their actual inputs (theory/79 §2.2)", () => {
    const t = new Session(catalog, item, "test", () => 0);
    const tens = t.offers().find((m) => m.kind === "add.tens" && m.args[1] === JSON.stringify(60))!;
    t.commit(t.offers().find((m) => m.kind === "add.ones" && m.args[1] === JSON.stringify(13))!); // wrong, kept
    t.commit(tens);
    const [wrong, after] = t.log;
    expect(wrong).toMatchObject({ accepted: true, right: false, unscored: false, inputs: [7, 5] });
    expect(after).toMatchObject({ right: true, unscored: false, inputs: [2, 4] });
    // undo past the wrong commit: acts are marked by the verdict again
    t.undo(); t.undo();
    t.commit(tens);
    expect(t.log[t.log.length - 1]).toMatchObject({ right: true, unscored: false });
  });

  it("offers undo in every mode, the guide included, and reads the cap on kept commits at submission (theory/110 rules 4, 6)", () => {
    // the guide: undo steps the walk back; no commit once the walk is done
    const g = new Session(catalog, item, "guide", () => 0);
    expect(g.canUndo()).toBe(false);
    for (const st of item.script) g.commit(st.move);
    expect(g.offers()).toEqual([]);
    expect(g.canUndo()).toBe(true);
    expect(g.undo()).toBe(true);
    expect(g.offers().length).toBeGreaterThan(0);
    // a test: undo is free and no cap on kept commits is read anywhere ("Items are playgrounds", rule 3)
    const short = { ...item, budget: 1 };
    const t = new Session(catalog, short, "test", () => 0);
    t.commit(t.offers()[0]);
    expect(t.offers().length).toBeGreaterThan(0);
    expect(t.canUndo()).toBe(true);
    t.commit(t.offers()[0]);
    expect(t.submit()).toMatchObject({ ok: false, error: expect.not.stringMatching(/cap/) });
    // in play, a failed Done is offered again only after an act (rule 6)
    const l = new Session(catalog, item, "play", () => 0);
    expect(l.doneOffered()).toBe(true);
    expect(l.submit().ok).toBe(false);
    expect(l.doneOffered()).toBe(false);
    const n = l.log.length;
    l.submit();
    expect(l.log.length).toBe(n);
    l.commit(l.offers().find((m) => catalog.spec(m.kind).verdict(l.state, m).ok)!);
    expect(l.doneOffered()).toBe(true);
    // a budget that is not a whole number is refused in every mode (rule 4)
    expect(() => new Session(catalog, { ...item, budget: Infinity }, "test", () => 0)).toThrow(/budget/);
  });

  it("takes a response that is not the product: right when the kit's product of it is the step's result", () => {
    // a card per number on the board: the response is the card, its product the number
    const cards: TemplateKit = { ...kit,
      responses: (template, step, g, at) => { const r = kit.responses(template, step, g, at); return template === "number-board" && Array.isArray(r) ? r.map((x) => JSON.stringify(`card ${x}`)) : r; },
      product: (template, _st, r) => (template === "number-board" ? (/^"card (\d+)"$/.exec(r) ? /^"card (\d+)"$/.exec(r)![1] : undefined) : r),
    };
    const c = compileItem(problem, tr, cards, opts);
    const ses = new Session(c.catalog, c.item, "test", () => 0);
    const ones = ses.offers().filter((m) => m.kind === "add.ones");
    expect(ones.every((m) => String(m.args[1]).startsWith('"card'))).toBe(true);
    ses.commit(ones.find((m) => m.args[1] === JSON.stringify("card 13"))!); // wrong card, kept: no product
    expect(Object.keys(ses.state.done)).toEqual([]);
    ses.commit(ones.find((m) => m.args[1] === JSON.stringify("card 12"))!);
    expect(Object.values(ses.state.done)).toEqual(["12"]);
    expect(g10Conformance(c.item, enumerateRoutes(c.catalog, c.item), { q1: problem }).pass).toBe(true);
    expect(() => compileItem(problem, tr, { ...cards, product: () => undefined }, opts)).toThrow(/cannot give/);
  });

  it("accepts only the step's result; a wrong response makes no product", () => {
    const s0 = item.givens(0);
    const sp = catalog.spec("add.ones");
    const offers = sp.offers(s0);
    expect(offers.length).toBeGreaterThan(1);
    const wrong = offers.find((m) => m.args[1] !== JSON.stringify(12))!;
    const after = sp.apply(s0, wrong).state;
    expect(Object.keys(after.done)).toEqual([]);
    expect(sp.verdict(s0, wrong).ok).toBe(false);
  });

  it("walks the trace as the worked example: goal is the reason", () => {
    expect(item.script.map((s) => s.goal)).toEqual(problem.traces[0].steps.map((s) => s.reason));
  });

  it("lays the givens out on the published carriers the family's layout assigns (§7.18 rule 10, G12)", () => {
    // both numbers, and each digit a step reads on its own card
    expect(item.display!(item.givens(0)).map((c) => `${c.id}:${c.template}=${c.value}`)).toEqual(["given:a:number-card=[2,7]", "given:b:number-card=[4,5]",
      "given:a#1:number-card=7", "given:b#1:number-card=5", "given:a#0:number-card=2", "given:b#0:number-card=4"]);
    expect(g12Carriers(catalog, item, enumerateRoutes(catalog, item), { q1: problem }, tr).findings).toEqual([]);
    expect(() => compileItem(problem, tr, { ...kit, givenCarrier: () => "given" }, opts)).toThrow(/not a published carrier/);
    expect(() => compileItem(problem, { ...tr, families: {} }, kit, opts)).toThrow(/no layout_id/);
  });

  it("matches a commit only to a step that reads the givens it acts on (G10, G12)", () => {
    // two methods apply the same rule with the same result to different givens
    const twin: BankProblem = { id: "q6", family: "add2", givens: { a: 5, b: 5 }, traces: [
      { method: "from_a", steps: [{ id: "a1", rule: "add.tens", inputs: ["given:a"], result: 5, reason: "a" }, { id: "a2", rule: "add.whole", inputs: ["step:a1", "given:a"], result: 10, reason: "a" }] },
      { method: "from_b", steps: [{ id: "b1", rule: "add.tens", inputs: ["given:b"], result: 5, reason: "b" }, { id: "b2", rule: "add.whole", inputs: ["step:b1", "given:b"], result: 10, reason: "b" }] },
    ] };
    const c = compileItem(twin, tr, kit, opts);
    const e = enumerateRoutes(c.catalog, c.item);
    expect(e.routes.map((r) => r.steps!.map((x) => x.givens!.join(",")).join(" ")).sort()).toEqual(["given:a given:a", "given:b given:b"]);
    expect(g10Conformance(c.item, e, { q6: twin }).pass).toBe(true);
    expect(g12Carriers(c.catalog, c.item, e, { q6: twin }, tr).findings).toEqual([]);
    // a route that acts on b realizes no step of the method that reads a
    const onB = e.routes.find((r) => r.steps![0].givens![0] === "given:b")!;
    expect(matchRoute(onB.steps!, flattenings(twin.traces[0].steps)[0])).toBeNull();
  });

  it("runs every item on one merged catalog exactly as on its own (the game's CATALOG)", () => {
    const p5: BankProblem = { ...problem, id: "q5", family: "add2", traces: [problem.traces[1]] };
    const a = compileItem(problem, tr, kit, opts), b = compileItem(p5, tr, kit, opts);
    const one = mergeCatalogs({ q1: a.catalog, q5: b.catalog });
    for (const c of [a, b]) {
      const own = enumerateRoutes(c.catalog, c.item), merged = enumerateRoutes(one, c.item);
      const sigs = (e: typeof own) => e.routes.map((r) => (r.moveList ?? []).map((m) => `${m.args[0]}=${m.args[1]}`).join("|")).sort();
      expect(sigs(merged)).toEqual(sigs(own));
      const s0 = c.item.givens(0);
      expect(one.visible(c.item.palette).flatMap((sp) => sp.offers(s0))).toEqual(c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(s0)));
    }
    // q5 has no carry decision: the merged decision kind offers nothing there
    expect(one.spec("add.decide_carry").offers(b.item.givens(0))).toEqual([]);
  });

  it("asks the kit for each trace occurrence of a step and keeps each occurrence's responses", () => {
    const seen: string[] = [];
    const k2: TemplateKit = { ...kit, responses: (t, st, g, at) => { seen.push(`${at.problem}/${at.trace}/${at.id}`); return kit.responses(t, st, g, at); } };
    compileItem(problem, tr, k2, opts);
    // add.ones on the same digits is one commit in both traces: asked at s1 and at t2
    expect(seen.filter((x) => /\/0\/s1$|\/1\/t2$/.test(x)).sort()).toEqual(["q1/0/s1", "q1/1/t2"]);
    // a drag's responses are what the route put on the display first, so they may differ by occurrence:
    // at a state, the offers are those of the first occurrence on a method still alive
    const split: TemplateKit = { ...kit, responses: (t, st, g, at) => (at.trace === 1 && st.rule === "add.ones" ? [st.result, JSON.stringify(99)] : kit.responses(t, st, g, at)) };
    const c = compileItem(problem, tr, split, opts);
    const s0 = c.item.givens(0), only1 = { ...s0, alive: [s0.alive[1]] };
    const listed = (s: typeof s0) => c.catalog.spec("add.ones").offers(s).map((m) => String(m.args[1])).sort();
    expect(listed(only1)).toEqual([JSON.stringify(12), JSON.stringify(99)].sort());
    expect(listed(s0)).not.toContain(JSON.stringify(99));
    // every occurrence still gives the step's result by exactly one response
    const none: TemplateKit = { ...kit, responses: (t, st, g, at) => (at.trace === 1 && st.rule === "add.ones" ? [JSON.stringify(98), JSON.stringify(99)] : kit.responses(t, st, g, at)) };
    expect(() => compileItem(problem, tr, none, opts)).toThrow(/cannot give/);
  });

  it("keeps a commit's size per occurrence: the listed responses agree, the size is the alive route's", () => {
    const sized: TemplateKit = { ...kit, responses: (t, st, g, at) => {
      const got = kit.responses(t, st, g, at);
      const listed = Array.isArray(got) ? got : got.listed;
      return st.rule === "add.ones" ? { listed, size: at.trace === 0 ? 30 : 40 } : got;
    } };
    const c = compileItem(problem, tr, sized, opts);
    const s0 = c.item.givens(0);
    const mv = c.catalog.spec("add.ones").offers(s0)[0];
    expect(c.catalog.spec("add.ones").counts!(s0, mv).m).toBe(30); // both methods alive: the first occurrence's
    expect(c.catalog.spec("add.ones").counts!({ ...s0, alive: [s0.alive[1]] }, mv).m).toBe(40);
  });

  it("refuses a step type the record does not translate", () => {
    const t2: Translation = { ...tr, types: { ...tr.types } };
    delete t2.types["add.whole"];
    expect(() => compileItem(problem, t2, kit, opts)).toThrow(/no gesture and template/);
  });

  it("refuses a template with no wrong response (e = 0)", () => {
    const only: TemplateKit = { ...kit, responses: (_t, step) => [step.result] };
    expect(() => compileItem(problem, tr, only, opts)).toThrow(/e = 0/);
  });

  it("refuses a method that contains another (never an irredundant route)", () => {
    const longer = { method: "detour", steps: [...problem.traces[1].steps, { id: "t4", rule: "add.tens", inputs: ["given:b#0", "given:a#0"], result: 60, reason: "again" }] };
    expect(() => compileItem({ ...problem, traces: [problem.traces[1], longer] }, tr, kit, opts)).toThrow(/irredundant/);
  });

  describe("acts on every legal binding (theory/69 §4)", () => {
    const c = compileItem(problem, trF3, kit, optsF3);
    const at = (ids: string[]) => `@${JSON.stringify(ids)}`;
    const ones = at(["given:a#1", "given:b#1"]), swapped = at(["given:b#1", "given:a#1"]);

    it("takes the right carriers in another order as an act: wrong, kept with its product in a test, tried at its own site", () => {
      const sp = c.catalog.spec("add.ones"), s0 = c.item.givens(0);
      // the trace's own binding, and the swapped one, are both legal groups (rule 1)
      expect(sp.accepts(s0, { kind: "add.ones", args: [ones, "12"] })).toBe(true);
      expect(sp.accepts(s0, { kind: "add.ones", args: [swapped, "12"] })).toBe(true);
      // a word at a number port is not a legal group
      const t = new Session(c.catalog, c.item, "test", () => 0);
      t.commit({ kind: "add.ones", args: [ones, "12"] });
      t.commit({ kind: "add.decide_carry", args: [at([`product:${c.methods[0].steps[0].sig}`]), '"carry"'] });
      const carry = c.item.display!(t.state).find((x) => x.value === "carry")!.id;
      expect(c.catalog.spec("add.ones").accepts(t.state, { kind: "add.ones", args: [at(["given:a#1", carry]), "12"] })).toBe(false);
      // without the subject's rules, an act that is no stored step cannot be judged right; it is kept and sets its product
      const w = new Session(c.catalog, c.item, "test", () => 0);
      const r = w.commit({ kind: "add.ones", args: [swapped, "12"] });
      expect(r.verdict.ok).toBe(false);
      expect(r.accepted).toBe(true);
      expect(c.item.display!(w.state).some((x) => x.id === "act:0" && x.value === 12)).toBe(true);
      // the product can be bound by a later act
      expect(c.catalog.spec("add.decide_carry").accepts(w.state, { kind: "add.decide_carry", args: [at(["act:0"]), '"carry"'] })).toBe(true);
      expect(s0.acts).toEqual([]);
    });

    // the subject's rules, as rules.ts runs productions.py: here, addition and the carry decision
    const rules: Rules = {
      judge: (rule, ins, res) => {
        const n = ins as number[];
        if (rule === "add.ones" || rule === "add.tens" || rule === "add.whole") return n.length === 2 && n.every((x) => typeof x === "number") ? (n[0] + n[1] === res ? "right" : "wrong") : "out";
        if (rule === "add.decide_carry") return typeof n[0] === "number" ? ((n[0] >= 10 ? "carry" : "no carry") === res ? "right" : "wrong") : "out";
        if (rule === "add.tens_carry") return n[0] + n[1] + (ins[2] === "carry" ? 1 : 0) === res ? "right" : "wrong";
        if (rule === "write.two") return n[0] * 10 + (n[1] % 10) === res ? "right" : "wrong";
        return undefined;
      },
      sorts: (v) => sortOf(JSON.stringify(v)),
    };
    const ruled = compileItem(problem, trF3, kit, { ...optsF3, rules });

    it("judges an act no trace stores by the rules on its actual inputs: the swapped ones are right (rule 2)", () => {
      const w = new Session(ruled.catalog, ruled.item, "test", () => 0);
      expect(w.commit({ kind: "add.ones", args: [swapped, "12"] }).verdict.ok).toBe(true);
      expect(w.state.acts[0]).toMatchObject({ ok: true });
      expect(w.log[0]).toMatchObject({ right: true, unscored: false, inputs: [5, 7] });
      expect(w.commit({ kind: "add.ones", args: [swapped, "13"] }).verdict.ok).toBe(false);
    });

    it("passes an unstored route that ends in a valid derivation of the answer, and fails one whose answer rests on a wrong act", () => {
      // tens first, with the ones taken in the other order: no stored trace has that binding
      const ok = new Session(ruled.catalog, ruled.item, "test", () => 0);
      ok.commit({ kind: "add.tens", args: [at(["given:a#0", "given:b#0"]), "6"] }); // 2 + 4 tens, as a count of tens
      ok.commit({ kind: "add.ones", args: [swapped, "12"] });
      const ones = ok.item.display!(ok.state).find((x) => x.id === "act:1")!.id;
      ok.commit({ kind: "add.decide_carry", args: [at([ones]), '"carry"'] });
      const chip = ok.item.display!(ok.state).find((x) => x.id === "act:2")!.id;
      ok.commit({ kind: "add.tens_carry", args: [at(["given:a#0", "given:b#0", chip]), "7"] });
      const tens = ok.item.display!(ok.state).find((x) => x.id === "act:3")!.id;
      ok.commit({ kind: "write.two", args: [at([tens, ones]), "72"] });
      expect(ok.submit()).toMatchObject({ ok: true });
      // the same answer written from a wrong count of the ones fails, and names the unit that made it
      const bad = new Session(ruled.catalog, ruled.item, "test", () => 0);
      bad.commit({ kind: "add.ones", args: [swapped, "11"] });
      bad.commit({ kind: "add.decide_carry", args: [at(["act:0"]), '"carry"'] });
      bad.commit({ kind: "add.tens_carry", args: [at(["given:a#0", "given:b#0", "act:1"]), "7"] });
      bad.commit({ kind: "write.two", args: [at(["act:2", "act:0"]), "72"] });
      expect(bad.submit().ok).toBe(false);
      expect(ruled.item.judge!(bad.state)).toMatchObject({ ok: false, faulty: expect.arrayContaining(["add.ones", "write.two"]) });
    });

    it("keeps a wrong binding in a lesson: nothing is refused", () => {
      const l = new Session(c.catalog, c.item, "lesson", () => 0);
      const r = l.commit({ kind: "add.ones", args: [swapped, "13"] });
      expect(r.accepted).toBe(true);
      expect(l.state.acts).toHaveLength(1);
    });

    it("counts the binding alternatives in m (rule 4): legal groups times responses", () => {
      const s0 = c.item.givens(0);
      // four number carriers (the read digits) and the two whole givens are not numbers: 4 x 4 ordered groups
      const { m, a } = c.catalog.spec("add.ones").counts!(s0, { kind: "add.ones", args: [ones, "12"] });
      expect(m).toBe(16 * 21); // the board lists 0-20, the result among them
      expect(a).toBe(1);
    });

    it("grades an act after a wrong commit on its actual inputs, by the bounds table where it tabulates them", () => {
      const table = (rule: string, ins: unknown[]) => (rule === "add.ones" && ins.every((x) => typeof x === "number") ? JSON.stringify((ins as number[]).reduce((p, q) => p + q, 0)) : undefined);
      const g = compileItem(problem, trF3, kit, { ...optsF3, table });
      const s0 = g.item.givens(0);
      expect(g.item.gradeAct!(s0, { kind: "add.ones", args: [swapped, "12"] })).toMatchObject({ right: true, unscored: false });
      expect(g.item.gradeAct!(s0, { kind: "add.ones", args: [swapped, "13"] })).toMatchObject({ right: false, unscored: false });
      expect(g.item.gradeAct!(s0, { kind: "add.tens", args: [swapped, "12"] })).toMatchObject({ unscored: true, ungraded: true });
    });

    it("refuses a step whose own inputs are not a legal group under its pick law (§7.18 rule 7(a))", () => {
      const wordy = { ...PORTS, "add.ones": { sigs: [[one("word"), one("word")]], extras: null } };
      expect(() => compileItem(problem, trF3, kit, { ...optsF3, ports: wordy })).toThrow(/not a legal ordered group/);
      expect(() => compileItem(problem, trF3, kit, { ...optsF3, ports: undefined })).toThrow(/no port declaration/);
      // a ports law that states no order is refused, not read as a set (tool review 5, I5-1)
      const unordered = { ...trF3, conventions: { ...trF3.conventions, laws: { ...LAWS, "number-board": { pick: { binds: "ports", state: "any" }, drop: { on: "board-detent", among: "board" } } } } } as Translation;
      expect(() => compileItem(problem, unordered, kit, optsF3)).toThrow(/states no order/);
    });

    it("counts a display whose carriers are in two sorts exactly under a free reading, and refuses it under caps", () => {
      // a number below ten is a number and a digit (Book I's points made with facts are a pt and a fact)
      const twoSorts = (v: string): Sorted => { const x = JSON.parse(v) as unknown; return typeof x === "number" && x < 10 ? [["number", null], ["digit", null]] : sortOf(v); };
      const free: Reading = { cap: null, repeaters: null, repStar: true, repBounded: true, reach: "sort" };
      const g = compileItem(problem, trF3, kit, { ...optsF3, sortOf: twoSorts, reading: free });
      // the four read digits are numbers and digits: still 4 x 4 ordered groups, each counted once
      const { m } = g.catalog.spec("add.ones").counts!(g.item.givens(0), { kind: "add.ones", args: [ones, "12"] });
      expect(m).toBe(16 * 21);
      expect(Number.isFinite(g.sites)).toBe(true);
      // a free reading on a display of one-sort carriers is counted by countFree too (tool review 7, R7-2)
      const d = compileItem(problem, trF3, kit, { ...optsF3, reading: free });
      expect(d.catalog.spec("add.ones").counts!(d.item.givens(0), { kind: "add.ones", args: [ones, "12"] }).m).toBe(16 * 21);
      expect(() => compileItem(problem, trF3, kit, { ...optsF3, sortOf: twoSorts })).toThrow(/two sorts/);
      // a count past the largest double is held at it, a lower bound, never carried as Infinity into m
      // (tool review 8, R8-1): 400 number ports beside the pair take at least 4^400 ordered groups
      const huge = { ...PORTS, "add.ones": { sigs: [[one("number"), one("number")], Array.from({ length: 400 }, () => one("number"))], extras: null } };
      const h = compileItem(problem, trF3, kit, { ...optsF3, ports: huge, reading: free });
      expect(Number.isFinite(h.catalog.spec("add.ones").counts!(h.item.givens(0), { kind: "add.ones", args: [ones, "12"] }).m)).toBe(true);
      expect(h.sites).toBe(Number.MAX_VALUE);   // the full display's count passes the largest double
    });
  });

  it("refuses a step kind it does not compile yet", () => {
    const withCall: BankProblem = { ...problem, traces: [{ method: "m", steps: [{ id: "c", rule: "node u", kind: "call", node: "u", inputs: [], result: 1, reason: "use u", expansion: [] }] }] };
    expect(() => compileItem(withCall, tr, kit, opts)).toThrow(/not compiled yet/);
  });
});

describe("a component read `…#k` (procedure/check.py)", () => {
  it("reads an element of a list or a fact a construction's result carries, and nothing off a number or a string", () => {
    expect(componentOf([4, 5], 1)).toBe(5);
    const made = { at: [0, 0], facts: [["on", "A", "BC"], ["eq", "AB", "AC"]] };
    expect(componentOf(made, 1)).toEqual(["eq", "AB", "AC"]);
    expect(componentOf(27, 0)).toBeUndefined();
    expect(componentOf("27", 0)).toBeUndefined();
  });

  it("reads a point a construction that makes several points carries (`…#X`, productions.component), as the point value", () => {
    const made = { points: { E: [0.1, 0.2], F: [0.3, 0.4] }, facts: [["pg", "ABEF"]] };
    expect(componentOf(made, "F")).toEqual({ pt: "F", at: [0.3, 0.4] });
    expect(componentOf(made, "0")).toEqual(["pg", "ABEF"]);
    expect(componentOf(made, "G")).toBeUndefined();
    expect(componentOf([4, 5], "E")).toBeUndefined();
  });

  it("lays out a made point a later step reads (`step:s1#F`) on its own carrier, and the stored route passes", () => {
    const made = { points: { E: [0.5, 0], F: [0.5, 0.5] }, facts: [["pg", "ABEF"]] };
    const pts: BankProblem = {
      id: "q2", family: "make2", givens: { A: { pt: "A", at: [0, 0] }, B: { pt: "B", at: [1, 0] } },
      traces: [{ method: "m", steps: [
        { id: "s1", rule: "make.two", inputs: ["given:A", "given:B"], result: made, reason: "make E and F" },
        { id: "s2", rule: "join", inputs: ["given:A", "step:s1#F"], result: { seg: "AF" }, reason: "join AF" },
        { id: "s3", rule: "state", inputs: ["step:s1#0", "step:s2"], result: ["pg", "ABEF"], reason: "so ABEF" },
      ] }],
    };
    const trP: Translation = { types: { "make.two": { mode: "drag", template: "board" }, join: { mode: "drag", template: "board" }, state: { mode: "drag", template: "board" } },
      conventions: { carriers: ["point", "answer-slot"] }, families: { make2: { layout_id: "fig" } } };
    const kitP: TemplateKit = { responses: (_t, step) => [step.result, JSON.stringify("none")], givenCarrier: () => "point", productCarrier: () => "answer-slot" };
    const { item } = compileItem(pts, trP, kitP, { prompt: "Make them.", base: new Set<string>() });
    const t = new Session(compileItem(pts, trP, kitP, { prompt: "Make them.", base: new Set<string>() }).catalog, item, "test", () => 0);
    t.commit(item.script[0].move);
    const shown = item.display!(t.state);
    expect(shown.find((c) => c.id.endsWith("#F"))?.value).toBe(JSON.stringify({ pt: "F", at: [0.5, 0.5] }));
    expect(shown.find((c) => c.id.endsWith("#0"))?.value).toBe(JSON.stringify(["pg", "ABEF"]));
    for (const st of item.script.slice(1)) expect(t.commit(st.move).verdict.ok).toBe(true);
    expect(t.submit().ok).toBe(true);
  });
});

describe("skill-free pass of a group (theory/136)", () => {
  // two answer classes, ten problems each: a sheet is right on half of the members
  const even = { classes: Array.from({ length: 20 }, (_, k) => k % 2), accepts: [[0], [1]], g1: 0.1, sheet: true };
  it("a fresh member passes with the commonest share of the classes posable, at least random play", () => {
    expect(memberRate(even, [0, 1])).toBe(0.5);
    expect(memberRate(even, [0])).toBe(1);
    expect(memberRate({ ...even, sheet: false }, [0, 1])).toBe(0.1);
  });
  it("sizes a group by the product: five halves meet 0.05", () => {
    expect(freshWorst(even, 4)).toBe(1 / 16);
    expect(freshSize(even, 0.05)).toBe(5);
  });
  it("a class smaller than the group leaves the members after it certain", () => {
    const skew = { ...even, classes: [0, 0, 1, ...Array.from({ length: 17 }, () => 0)] };
    expect(freshWorst(skew, 2)).toBe(0.5);
    expect(freshSize(skew, 0.05)).toBeUndefined();
  });
  it("a whole posing is guessed with one over the ways to give its classes their counts (theory/137)", () => {
    // ten digits, two of one answer: 45 ways; three signs, two of one answer: 3 ways
    const digits = { classes: [1, 0, 0, 0, 0, 1, 0, 0, 0, 0], accepts: [[0], [1]], g1: 0.5, sheet: true, whole: true };
    expect(freshWorst(digits, 10)).toBeCloseTo(1 / 45);
    expect(freshWorst(digits, 9)).toBe(1);
    expect(freshSize(digits, 0.05)).toBe(10);
    expect(freshSize({ ...digits, classes: [0, 0, 1] }, 0.05)).toBeUndefined();
  });
  it("an answer right on two classes counts both", () => {
    expect(memberRate({ classes: [0, 1, 2], accepts: [[0], [0, 1], [2]], g1: 0, sheet: true }, [0, 1, 2])).toBeCloseTo(2 / 3);
  });
  it("a group posed at the lesson is sized on the problems that need nothing beyond the skill's prerequisites", () => {
    // the odd seeds, all of class 1, need another skill: at the lesson only class 0 is posable, so one answer
    // passes every member and no group meets the bound, though one would over all twenty
    const needs = Object.fromEntries(Array.from({ length: 10 }, (_, k) => [2 * k + 1, ["other"]]));
    const gated = { ...even, needs };
    expect(freshSize(gated, 0.05)).toBe(5);
    expect(within(gated, atLesson(gated)).classes).toEqual(Array.from({ length: 10 }, () => 0));
    expect(freshSize(within(gated, atLesson(gated)), 0.05)).toBeUndefined();
  });
  it("a choice whose every problem needs another skill is sized on those posable with the worked example's", () => {
    const d = { classes: [0, 1, 2, 3], accepts: [[0], [1], [2], [3]], g1: 0.01, sheet: false, needs: { 0: ["a"], 1: ["a"], 2: ["b"], 3: ["a", "b"] } };
    expect([0, 1, 2, 3].filter(atLesson(d))).toEqual([0, 1]);
    expect(opening(d)).toEqual([["a"], ["b"]]);
    expect(opening({ ...d, needs: { 2: ["b"] } })).toBeUndefined();
  });
});

describe("a supposition (note 51; TRANSLATE.md §1, \"The supposition\")", () => {
  // subject-free: suppose a relation of two givens, argue from it and a carried given to absurd in the
  // supposition's own figure, and state the negation; `other` is a step of the problem's own scope
  const sup: BankProblem = {
    id: "r1", family: "rel", givens: { a: 3, b: 5, c: 7 },
    traces: [{ method: "m", steps: [
      { id: "s0", rule: "other", inputs: ["given:a"], result: 4, reason: "one more than a" },
      { id: "s1", rule: "suppose", kind: "suppose", inputs: ["given:c"], supposed: ["gt", 3, 5], figure: { P: 11 }, result: ["not", ["gt", 3, 5]], reason: "suppose a greater than b",
        expansion: [
          { id: "s1", rule: "use", inputs: ["arg:0", "fig:P"], result: ["mid", 11], reason: "from the supposition, in its figure" },
          { id: "s2", rule: "contra", inputs: ["step:s1", "arg:1"], result: ["absurd"], reason: "against c" },
        ] },
      { id: "s2", rule: "state", inputs: ["step:s1", "step:s0"], result: ["done"], reason: "so the goal" },
    ] }],
  };
  const trS: Translation = { types: {
    other: { mode: "drag", template: "board" }, suppose: { mode: "drag", template: "suppose" }, use: { mode: "drag", template: "board" },
    contra: { mode: "drag", template: "board" }, state: { mode: "drag", template: "board" },
  }, conventions: { carriers: ["card", "slot", "relation-chip"] }, families: { rel: { layout_id: "fig" } } };
  const kitS: TemplateKit = {
    responses: (_t, step) => [step.result, JSON.stringify("none")],
    givenCarrier: () => "card",
    productCarrier: (template) => (template === "suppose" ? "relation-chip" : "slot"),
    // the group whose values are the supposed relation's terms, in order
    binding: (_t, step, shown) => {
      const [, x, y] = JSON.parse(step.supposed!) as [string, unknown, unknown];
      const find = (v: unknown) => shown.find((c) => JSON.stringify(c.value) === JSON.stringify(v))?.id;
      const g = [find(x), find(y)];
      return g.every(Boolean) ? (g as string[]) : undefined;
    },
  };
  const c = compileItem(sup, trS, kitS, { prompt: "Show it.", base: new Set<string>() });
  const open = c.methods[0].steps.find((s) => s.kind === "suppose")!;

  it("binds the supposition's commit to the carriers of its terms, not its inputs, and carries its inputs in", () => {
    expect(open.inputs).toEqual(["given:a", "given:b"]);
    expect(open.opens!.carried).toEqual(["given:c"]);
    expect(open.result).toBe(JSON.stringify(["gt", 3, 5]));
    const inner = c.methods[0].steps.filter((s) => s.scope === open.sig);
    expect(inner.map((s) => s.path)).toEqual(["s1/s1", "s1/s2"]);
    expect(inner[0].inputs).toEqual([`product:${open.sig}`, `fig${open.opens!.n}:P`]);
    expect(inner[1].inputs.at(-1)).toBe("given:c");
    expect(open.opens!.absurd).toBe(inner[1].sig);
  });

  it("shows the supposition's figure while its argument runs, offers only its steps, and returns to the problem's figure closed", () => {
    const t = new Session(c.catalog, c.item, "test", () => 0);
    const kinds = () => c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(t.state)).map((m) => m.kind);
    const steps = c.item.script;
    expect(steps.map((x) => x.move.kind)).toEqual(["other", "suppose", "use", "contra", "state"]);
    expect(t.commit(steps[0].move).verdict.ok).toBe(true);
    expect(t.commit(steps[1].move).verdict.ok).toBe(true);
    // inside: the figure, the fact supposed and the carried given; not the problem's other carriers
    const ids = c.item.display!(t.state).map((x) => x.id);
    expect(ids).toEqual(expect.arrayContaining([`fig${open.opens!.n}:P`, `product:${open.sig}`, "given:c"]));
    expect(ids).not.toContain("given:a");
    expect(c.item.supposing!(t.state)).toMatchObject({ carrier: `product:${open.sig}`, depth: 1 });
    expect(new Set(kinds())).toEqual(new Set(["use"]));
    expect(t.commit(steps[2].move).verdict.ok).toBe(true);
    expect(t.commit(steps[3].move).verdict.ok).toBe(true);
    // closed: the problem's figure again, the supposition now reads its negation, with the absurd as its reason
    expect(c.item.supposing!(t.state)).toBeUndefined();
    const back = c.item.display!(t.state);
    expect(back.map((x) => x.id)).toContain("given:a");
    expect(back.find((x) => x.id === `product:${open.sig}`)!.value).toBe(JSON.stringify(["not", ["gt", 3, 5]]));
    expect(c.item.concluded!(t.state)).toEqual([{ carrier: `product:${open.sig}`, by: `product:${open.opens!.absurd}` }]);
    expect(kinds()).toContain("state");
    expect(t.commit(steps[4].move).verdict.ok).toBe(true);
    expect(t.submit().ok).toBe(true);
  });

  it("matches the stored trace's route (G10) with the supposition bound to its terms", () => {
    const flats = flattenings(sup.traces[0].steps);
    expect(flats.some((f) => f.some((x) => x.terms))).toBe(true);
  });

  it("refuses a supposition no group of the visible carriers makes", () => {
    const none = { ...kitS, binding: () => undefined };
    expect(() => compileItem(sup, trS, none, { prompt: "Show it.", base: new Set<string>() })).toThrow(/no group of the carriers visible/);
  });
});
