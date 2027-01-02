// The facts to recall (dag.json `cards`; docs/design.md "What a fact is worth"). Each stands in the town as
// something small, such as a tree (layout.json `cards`), and is bought, learned and recalled by tapping it.
//
// - A fact that a skill works out is offered once that skill is learned. One that skills only look up is offered as
//   soon as one of them could be taught, since its problems need the fact. None comes before the first building.
// - A new fact is bought, shown, and then asked for among the others of its group. It is learned when it is first
//   recalled, which leaves the memory of a lesson that taught it. From then on its reviews come at FSRS-6's intervals.
// - It is mastered by a right answer in good time on a later day, and a miss takes that away.

import { cardPrice, position, type CourseCards } from "./economy";
import { lessonMemory, perMinuteOf, practiceDay, settle, type GameState } from "./game";
import { affords, pay } from "./coins";
import { D_LESSON, S0, nextInterval, observe, observeSameDay, type Grade } from "./memory";
import { gradeOf, readMinutes } from "./pace";
import { DONE_MINUTES, DROP_MINUTES } from "./constants.generated";
import type { Figure } from "../../../interfaces/src/board/problem";
import type { CardState, ContentPackage, Node } from "../content/schema";

/** A fact as the player meets it. `says` is it in words, with "{a}" where the answer goes. `asks` are the sentences it is
 *  asked with: two when it can be asked either way round. `figures` are drawings, one of which is shown with it. */
export type Fact = { id: string; says: string; asks: string[]; figures?: Figure[]; answer: string; opens: string[][] };

/** New facts are learned a few at a time, so that each is asked for after others. Provisional. */
export const GROUP = 4;

/** The subject's facts, in the words of its cards.json. `opens`: the skills that must be learned, any one list of them. */
export function deckOf(pkg: ContentPackage): Fact[] {
  const prereqs = new Map(pkg.dag.nodes.map((n) => [n.id, n.prereqs ?? []]));
  return (pkg.dag.cards ?? []).map((c) => {
    const f = pkg.cards?.facts[c.fact];
    if (!f) throw new Error(`${c.id}: its fact has no words in the subject's cards.json`);
    if (f.seen && !pkg.figures?.[c.id]?.length) throw new Error(`${c.id}: it asks about a drawing, and figures.json has none for it`);
    const word = (x: string | number, i?: number) => f.words?.[`${i}:${x}`] ?? f.words?.[x] ?? String(x);
    const says = (given: (string | number)[]) => f.says.replace(/\{(\d)\}/g, (_, i) => word(given[+i], +i));
    const flipped = f.either && c.given[0] !== c.given[1] ? [says([...c.given].reverse())] : [];
    // a number's digits, without the empty places and zeros in front of it; or a word
    const digits = c.answer.every((x) => typeof x === "number" || x === "_");
    return {
      id: c.id, says: says(c.given), asks: f.seen ? [f.seen] : [says(c.given), ...flipped], figures: pkg.figures?.[c.id],
      answer: digits ? String(Number(c.answer.filter((x) => x !== "_").join(""))) : c.answer.map((x) => word(x)).join(" "),
      opens: c.skills.map((s) => (c.worked ? [s] : prereqs.get(s) ?? [])),
    };
  });
}

/** The subject's facts as its economy counts them: what each is worth, what opens it, and its expected minutes, a lesson
 *  being the fact shown and then asked. */
export const cardsWorth = (pkg: ContentPackage): CourseCards => ({
  worth: pkg.cards ? 1 / pkg.cards.skillSteps : 0,
  list: deckOf(pkg).map((c) => {
    const pace = pkg.players?.wordsPerMinute ?? Infinity, review = parOf(c, pace);
    return { id: c.id, opens: c.opens, minutes: { lesson: readMinutes(c.says, pace) + DONE_MINUTES + review, review } };
  }),
});

/** The facts offered to learn: those bought and not yet recalled first. */
export function freshCards(g: GameState, deck: Fact[]): Fact[] {
  const built = (id: string) => g.sites[id] === "built";
  if (!Object.keys(g.sites).some(built)) return [];
  return [...deck.filter((c) => g.cards[c.id] === null), ...deck.filter((c) => g.cards[c.id] === undefined && c.opens.some((s) => s.every(built)))];
}

/** The learned facts due for recall today, the longest overdue first. */
export function dueCards(g: GameState, deck: Fact[]): Fact[] {
  const today = practiceDay(g).at;
  const over = (c: Fact) => { const m = g.cards[c.id]; return m ? today - m.last - nextInterval(m.s) : -1; };
  return deck.filter((c) => over(c) >= 0).sort((a, b) => over(b) - over(a));
}

/** How each fact offered, bought or learned looks in the town; one that isn't open yet has no look. */
export function cardStates(g: GameState, deck: Fact[]): Map<string, CardState> {
  const due = new Set(dueCards(g, deck).map((c) => c.id)), fresh = new Set(freshCards(g, deck).map((c) => c.id));
  return new Map(deck.flatMap((c): [string, CardState][] => {
    const m = g.cards[c.id];
    return m ? [[c.id, due.has(c.id) ? "due" : m.mastered ? "mastered" : "learned"]] : fresh.has(c.id) ? [[c.id, m === null ? "new" : "open"]] : [];
  }));
}

/** What the facts not yet paid for among `ids` cost together. */
export const priceOf = (g: GameState, ids: string[]) => cardPrice(position(g.sites, g.cards), ids.filter((id) => g.cards[id] === undefined).length);

/** The next group of `deck` to learn, as many as the town can pay for: those bought before, then the one tapped, then the rest in
 *  order. So a tap anywhere among them costs the same, and the one tapped is asked first where it can be. */
export function nextGroup(g: GameState, deck: Fact[], tapped?: string): string[] {
  const rank = (c: Fact) => (g.cards[c.id] === null ? 0 : 2) + (c.id === tapped ? 0 : 1);
  const ids = freshCards(g, deck).sort((a, b) => rank(a) - rank(b)).slice(0, GROUP).map((c) => c.id);
  while (ids.length && !affords(g.coins, priceOf(g, ids))) ids.pop();
  return ids;
}

/** Pay for facts; one already paid for stays paid. */
export function buyCards(g: GameState, ids: string[], nodes: Node[]): GameState {
  g = settle(g, nodes);
  return { ...g, coins: pay(g.coins, priceOf(g, ids)), cards: { ...Object.fromEntries(ids.map((id) => [id, null])), ...g.cards } };
}

/** How much more a minute the town makes once `ids` are learned. */
export function cardsReward(g: GameState, ids: string[], nodes: Node[]): number {
  const m = { s: S0, d: D_LESSON, last: practiceDay(g).stamp, mastered: false };
  return perMinuteOf({ ...g, cards: { ...g.cards, ...Object.fromEntries(ids.map((id) => [id, m])) } }, nodes) - perMinuteOf(g, nodes);
}

/** Whether what the player wrote is the answer: case, spaces and the commas of a large number don't matter. */
const plain = (x: string) => x.toLowerCase().replace(/[\s,]/g, "");
export const isRight = (c: Fact, written: string) => plain(written) === plain(c.answer);

/** Whether the answer is a number, which the board can read. */
export const writesNumber = (c: Fact) => /^\d+$/.test(c.answer);
/** How a sentence is posed on the board: a sum or product stands on it as in a lesson, and words stand over it. */
export const onBoard = (ask: string): { lines: string[]; ask: string } =>
  /[a-z]/i.test(ask.replace("{a}", "")) ? { lines: [], ask: ask.replace("{a}", "?") } : { lines: [ask.replace(/ = \{a\}$/, "").replace(/\s/g, "")], ask: "Write the answer." };

/** A fact's expected minutes: reading the sentence (taking in a drawing counts as reading the words it stands for), one standard drop a character, and handing it in, as for a problem on
 *  the board (pace.ts boardMinutes). */
const parOf = (c: Fact, wordsPerMinute: number) => readMinutes(c.says, wordsPerMinute) + c.answer.length * DROP_MINUTES + DONE_MINUTES;
/** The grade of a right answer from its time. */
export const cardGrade = (c: Fact, minutes: number, wordsPerMinute: number): Grade =>
  gradeOf({ minutes, par: parOf(c, wordsPerMinute) });

/** Apply one answer. A fact not yet learned stays so until it is recalled. */
export function answerCard(g: GameState, id: string, ok: boolean, grade: Grade, nodes: Node[]): GameState {
  g = settle(g, nodes);
  const day = practiceDay(g), cur = g.cards[id];
  if (cur === undefined) throw new Error(`${id} has not been bought`);
  if (cur === null) return ok ? { ...g, cards: { ...g.cards, [id]: { ...lessonMemory({ pass: true, units: {}, items: [grade], taught: true }), last: day.stamp, mastered: false } } } : g;
  const mem = { [id]: cur };
  if (cur.last <= day.at) observe(mem, id, ok, day.stamp, grade);
  // asked again on the day it was shown, it can't show mastery
  else { observeSameDay(mem, id, ok, grade); mem[id].mastered = ok && cur.mastered; }
  return { ...g, cards: { ...g.cards, ...mem } };
}
