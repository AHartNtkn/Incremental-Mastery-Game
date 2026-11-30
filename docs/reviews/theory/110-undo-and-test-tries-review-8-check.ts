// Theory review 8 of note 110 (round 4, reader B). Measurements only; writes nothing.
//
// 1. The cap's form F2 (note 110 round 4, 3a and 3c: "the first commit past budget is kept, logged
//    and ends the item, failed"), applied in a lesson to the game's hand-written items at 3d's
//    budget 1: after the right commit, is a commit still offered, and what does F2 then do?
// 2. Where the session's test mode sits in the game's lesson card (game/src/ui/Card.tsx): the
//    order of the stages, read from the source, so the test's place in note 42 Q2 can be named.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-8-check.ts
import { readFileSync } from "node:fs";
import { Session } from "../../../interfaces/src/engine/session";
import type { Item } from "../../../interfaces/src/engine/types";
import { STUB_MODULE } from "../../../game/src/content/stub";
import { fallbackItems } from "../../../game/src/content/fallback";

console.log("1. F2 in a lesson on hand-written items at budget 1");
const fb = fallbackItems({ nodes: [{ id: "n" }], items: { f1: { node: "n", example: { prompt: "p", answer: "42" } } } } as any, () => false);
const cases: [string, any, Item<any>][] = [
  ...Object.keys(STUB_MODULE.ITEMS).map((id) => [`stub ${id}`, STUB_MODULE.CATALOG, { ...(STUB_MODULE.ITEMS[id] as Item<any>), budget: 1 }] as [string, any, Item<any>]),
  ["fallback f1", fb.catalog, { ...fb.items.f1, budget: 1 }],
];
let offeredAfterRight = 0, passBefore = 0;
for (const [label, cat, it] of cases) {
  const ses = new Session(cat, it, "lesson", () => 0, 0, 0);
  const right = label.startsWith("fallback") ? { kind: it.script[0].move.kind, args: ["42"] } : it.script[0].move;
  ses.commit(right);
  const graded = it.grade(ses.state).ok;
  const again = ses.offers().filter((m) => m.kind === right.kind);
  if (graded) passBefore++;
  if (again.length) offeredAfterRight++;
  // F2: the commit past budget is kept, logged and ends the item, failed
  const f2 = again.length ? `F2 ends the lesson failed at kept ${ses.kept + 1} > budget ${it.budget}` : "nothing offered";
  console.log(`  ${label}: kept ${ses.kept}, grade ${graded ? "pass" : "fail"}, same-kind commits still offered ${again.length}; ${f2}`);
}
console.log(`  ${cases.length} items: ${passBefore} grade pass after the right commit; ${offeredAfterRight} still offer a commit (F2 would end that lesson failed)`);

console.log("2. The stages of the game's lesson card (Card.tsx), in order, with each runner's mode");
const card = readFileSync("game/src/ui/Card.tsx", "utf8");
for (const m of card.matchAll(/stage === "(\w+)" && \w+ && \(\s*<ItemRunner[^>]*?mode="(\w+)"/g)) console.log(`  stage ${m[1]}: mode ${m[2]}`);
