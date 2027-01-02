import { beforeEach, describe, expect, it } from "vitest";
import dag from "../../../content/grade4/dag.json";
import figures from "../../../content/grade4/figures.json";
import words from "../../content/grade4/cards.json";
import type { ContentPackage, DagFile } from "../content/schema";
import { normalize } from "../content/schema";
import { GROUP, answerCard, buyCards, cardStates, onBoard, writesNumber, cardsReward, cardsWorth, deckOf, dueCards, freshCards, isRight, nextGroup, priceOf } from "./cards";
import { cardPrice, economy, skillPrice } from "./economy";
import { DAY_MS, advance, buy, canAfford, endTutorial, finishLesson, lessonChoices, newGame, perMinuteOf, practiceDay, priceNow, settle, type GameState } from "./game";
import { starters } from "./economy";
import { S0 } from "./memory";
import { Model } from "./planner";

const pkg = { dag: dag as unknown as DagFile, cards: words, figures, lessons: {}, kinds: {}, label: "" } as unknown as ContentPackage;
const nodes = normalize(pkg), deck = deckOf(pkg), card = (id: string) => deck.find((c) => c.id === id)!;
const at = (g: GameState, days: number): GameState => ({ ...g, offsetMs: g.offsetMs + days * DAY_MS });
const building = () => ({ s: S0, d: 5, last: practiceDay(g).stamp, mastered: false });
let g: GameState;
beforeEach(() => {
  g = newGame("grade4", nodes, cardsWorth(pkg));
  const n = nodes.find((x) => x.id === "sumof.1")!;
  g = { ...g, sites: { "sumof.1": "built" }, mem: { [n.unit]: building() }, coins: { ...g.coins, m: 1e9 } };
});

describe("the facts", () => {
  it("read as sentences with a written answer", () => {
    expect(deck).toHaveLength(105);
    for (const c of deck) { expect(c.asks[0]).toMatch(/\{a\}/); expect(c.asks[0]).not.toMatch(/\{\d\}|undefined/); }
    expect(card("times:6,8")).toMatchObject({ asks: ["6 × 8 = {a}", "8 × 6 = {a}"], answer: "48" });
    expect(card("unit:cm,mm")).toMatchObject({ asks: ["1 centimeter = {a} millimeters"], answer: "10" });
    expect(card("unit:kg,g").answer).toBe("1000");
    expect(card("anglename:<").answer).toBe("acute");
    expect(onBoard(card("times:6,8").asks[0])).toEqual({ lines: ["6×8"], ask: "Write the answer." });
    expect(onBoard(card("unit:cm,mm").asks[0])).toEqual({ lines: [], ask: "1 centimeter = ? millimeters" });
    expect(deck.filter((c) => !writesNumber(c)).map((c) => c.id.split(":")[0]).every((f) => ["anglename", "sidename", "shapename"].includes(f))).toBe(true);
    // what can be drawn is asked with a drawing in place of the words that describe it
    expect(card("shapename:two pairs, equal sides")).toMatchObject({ asks: ["The most exact name for this shape is {a}."], answer: "rhombus" });
    expect(deck.filter((c) => c.figures?.length).map((c) => c.id.split(":")[0]).sort()).toEqual([...Array(3).fill("anglename"), ...Array(5).fill("shapename"), ...Array(3).fill("sidename"), ...Array(3).fill("turn")]);
    expect(isRight(card("unit:kg,g"), " 1,000")).toBe(true);
    expect(isRight(card("times:6,8"), "84")).toBe(false);
  });

  it("are offered after the skill that works them out, or before the one that looks them up, and none before a building", () => {
    const fresh = (x: GameState) => new Set(freshCards(x, deck).map((c) => c.id.split(":")[0]));
    expect(fresh({ ...g, sites: {} })).toEqual(new Set());
    expect(fresh(g)).toEqual(new Set(["plus", "shapename"]));
    expect(fresh({ ...g, sites: { ...g.sites, "multiply.1": "built", "multiply.3": "built" } })).toEqual(new Set(["plus", "shapename", "unit"]));
  });

  it("are learned when first recalled, come back by FSRS-6, and are mastered on a later day", () => {
    const id = "plus:2,3";
    g = buyCards(g, [id], nodes);
    expect(answerCard(g, id, false, "good", nodes).cards[id]).toBeNull();
    g = answerCard(g, id, true, "good", nodes);
    g = answerCard(g, id, true, "good", nodes);
    expect(g.cards[id]!.mastered).toBe(false);
    expect(dueCards(g, deck)).toEqual([]);
    g = at(g, 30);
    expect(dueCards(g, deck).map((c) => c.id)).toEqual([id]);
    const missed = answerCard(g, id, false, "good", nodes);
    expect(missed.cards[id]!.s).toBeLessThan(g.cards[id]!.s);
    expect(answerCard(missed, id, true, "good", nodes).cards[id]!.mastered).toBe(false);
    g = answerCard(g, id, true, "good", nodes);
    expect(g.cards[id]!.mastered).toBe(true);
    expect(dueCards(g, deck)).toEqual([]);
  });
});

describe("a fact in the town", () => {
  it("shows from when it is offered, and looks as far along as it is", () => {
    const look = (id: string, x = g) => cardStates(x, deck).get(id), id = "plus:2,3";
    expect([look(id), look("times:2,3")]).toEqual(["open", undefined]);
    g = buyCards(g, [id], nodes);
    expect(look(id)).toBe("new");
    g = answerCard(g, id, true, "good", nodes);
    expect(look(id)).toBe("learned");
    g = at(g, 30);
    expect(look(id)).toBe("due");
    expect(look(id, answerCard(g, id, true, "good", nodes))).toBe("mastered");
  });
  it("is in the group a tap on it learns, which costs what any tap there does", () => {
    const sums = deck.filter((c) => c.id.startsWith("plus:"));
    expect(nextGroup(g, sums, "plus:7,8")).toEqual(["plus:7,8", "plus:2,2", "plus:2,3", "plus:2,4"]);
    g = buyCards(g, ["plus:2,2", "plus:5,5"], nodes);
    expect(nextGroup(g, sums, "plus:7,8")).toEqual(["plus:2,2", "plus:5,5", "plus:7,8", "plus:2,3"]);
    expect(nextGroup(g, sums, "plus:5,5")[0]).toBe("plus:5,5");
    expect(priceOf(g, nextGroup(g, sums, "plus:7,8"))).toBe(priceOf(g, nextGroup(g, sums)));
  });
});

describe("what a fact is worth (docs/design.md)", () => {
  it("costs its share of a skill's price, and raises later prices by its share", () => {
    // as many facts as a skill is long cost about a skill, between this price and the next
    expect(cardPrice(3, words.skillSteps)).toBeGreaterThanOrEqual(skillPrice(3) * (1 - 1e-9));
    expect(cardPrice(3, words.skillSteps)).toBeLessThanOrEqual(skillPrice(4) * (1 + 1e-9));
    const ids = nextGroup(g, deck), price = priceOf(g, ids), before = priceNow(g);
    expect(ids).toHaveLength(GROUP);
    const after = buyCards(g, ids, nodes);
    expect((g.coins.m - after.coins.m) / price).toBeCloseTo(1, 1);
    expect(priceOf(after, ids)).toBe(0);
    expect(priceNow(after)).toBeCloseTo(skillPrice(1 + GROUP / words.skillSteps), 9);
    expect(before).toBeCloseTo(skillPrice(1), 9);
  });
  it("follows the first skill, and is then affordable within seconds", () => {
    const start = starters(nodes, deck), first = nodes.find((n) => n.id === start[0])!, model = new Model(nodes);
    let x = endTutorial(advance(newGame("grade4", nodes, cardsWorth(pkg)), nodes, model));
    expect(lessonChoices(x, nodes, model, start)).toEqual(start);
    // each of them opens facts by itself
    expect(start.length).toBeGreaterThan(0);
    for (const id of start) expect(deck.some((c) => c.opens.some((l) => l.join() === id)), id).toBe(true);
    expect(priceNow(x)).toBeCloseTo(x.coins.m, 9);
    // failing one gives the coin back for another of them, and failing them all opens every other skill
    let failed = x;
    start.forEach((id, i) => {
      const n = nodes.find((m) => m.id === id)!;
      failed = finishLesson(buy(failed, n), n, { pass: false, units: {} }, nodes).g;
      if (i < start.length - 1) expect(lessonChoices(failed, nodes, model, start)).toEqual(start.slice(i + 1));
    });
    const others = lessonChoices(failed, nodes, model, start);
    expect(others.length).toBeGreaterThan(5);
    expect(canAfford(failed, nodes.find((n) => n.id === others[0])!)).toBe(true);
    x = finishLesson(buy(x, first), first, { pass: true, units: { [first.unit]: true } }, nodes).g;
    expect(lessonChoices(x, nodes, model, start).length).toBeGreaterThan(5);
    for (let s = 0; s < 30; s++) x = settle({ ...x, offsetMs: x.offsetMs + 1000 }, nodes);
    expect(nextGroup(x, deck).length).toBeGreaterThan(0);
  });
  it("earns its share of a building and raises the rest by its share", () => {
    const { q, card: w } = economy(), one = perMinuteOf(g, nodes);
    expect(cardsReward(g, ["plus:2,3"], nodes)).toBeCloseTo(one * ((1 + w) * q ** w - 1), 6);
  });
  it("makes nothing while its review is due, like a building", () => {
    const x = answerCard(buyCards(g, ["plus:2,3"], nodes), "plus:2,3", true, "good", nodes);
    expect(perMinuteOf(x, nodes)).toBeGreaterThan(0);
    expect(perMinuteOf(at(x, 30), nodes)).toBe(0);
    expect(perMinuteOf(answerCard(at(x, 30), "plus:2,3", true, "good", nodes), nodes)).toBeGreaterThan(0);
  });
  it("offers only as many new facts as the town can pay for", () => {
    const two = priceOf(g, ["plus:2,2", "plus:2,3"]);
    expect(nextGroup({ ...g, coins: { ...g.coins, m: two } }, deck)).toHaveLength(2);
    expect(nextGroup({ ...g, coins: { ...g.coins, m: 0 } }, deck)).toHaveLength(0);
  });
});
