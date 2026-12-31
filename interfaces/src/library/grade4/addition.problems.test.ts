// "Add one column" (content/grade4/problems/group40.1.json): no common wrong way passes a hard problem. That each
// problem can be solved as written is checked for every skill in ../problems.test.ts.
import { describe, expect, it } from "vitest";
import set from "../../../../content/grade4/problems/group40.1.json";

/** What a way of doing a column leaves of its total `n` (`m` without the carried one): in it, and in the next. */
type Way = (n: number, m: number) => [stay: number, go: number];
const right: Way = (n) => [n % 10, Math.floor(n / 10)];
const wrong: Record<string, Way> = {
  "leaves the carried bead": (_, m) => right(m, m),
  "never sends a ten": (n) => [n, 0],
  "frames and sends whatever is there": (n) => (n < 10 ? [0, n] : [n - 10, 1]),
  "keeps the ten and sends the ones": (n) => (n < 10 ? [n, 0] : [10, n - 10]),
};
const digit = (n: string, p: number) => Number(n[n.length - 1 - p] ?? 0);
/** Whether doing the asked columns this way passes; `shifted`: the numbers lined up from the left. */
function passes(p: (typeof set.pool)[number], way: Way, shifted = false) {
  const { a, b, ask, carried } = p.parts[0].givens as { a: string; b: string; ask: number[]; carried?: number[] };
  const lower = !shifted ? b : a.length > b.length ? b.padEnd(a.length, "0") : b.slice(0, a.length);
  const trays = Array.from({ length: 6 }, (_, q) => digit(a, q));
  for (const q of ask) {
    const m = digit(a, q) + digit(lower, q);
    const [stay, go] = way(m + (carried?.includes(q) ? 1 : 0), m);
    trays[q] = stay;
    trays[q + 1] += go;
  }
  return p.answer.every((x) => String(trays[Number(x.piece.slice(4))]) === x.value);
}

describe("Add one column: hard problems", () => {
  it("are passed by the skill and by no wrong way", () => {
    for (const p of set.pool) {
      expect(passes(p, right), p.id).toBe(true);
      for (const [name, way] of Object.entries(wrong)) expect(passes(p, way), `${p.id}: ${name}`).toBe(false);
      expect(passes(p, right, true), `${p.id}: lines the numbers up from the left`).toBe(false);
    }
  });
});
