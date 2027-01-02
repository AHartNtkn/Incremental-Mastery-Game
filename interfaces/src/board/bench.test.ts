import { expect, it } from "vitest";
import { drawn, dropped, high, laid, places, type Find, type Groups, type Item, type Kind, type Rect } from "./bench";

const room = (kind: Kind, n: number): Rect => ({ x: 0, y: 100, w: 340, h: high(kind, n, 200) });
const bit = (v: number, s = String(v), more: Partial<Item> = {}): Item => ({ lay: { v, s }, ...more });
/** Clipped numbers: the k-th of line 1. */
const clipped = (...vs: number[]): Find => (i) => (i.at ? vs[i.at.k] === undefined ? undefined : { v: vs[i.at.k], s: String(vs[i.at.k]) } : i.lay);
const find = clipped();
/** Takes hold of a strip or glass in its middle and lets it go in the middle of another, or behind it. */
function put(kind: Kind, gs: Groups, from: [number, number], on: [number, number], how: "on" | "behind" | "off") {
  const r = room(kind, gs.length), all = places(kind, gs, find, r), at = ([g, i]: [number, number]) => all.find((s) => s.g === g && s.i === i)!;
  const a = at(from), b = at(on), x = a.x + a.w / 2, y = a.y + a.h / 2, to: [number, number] = how === "off" ? [x, -50] : [how === "on" ? Math.min(b.x + 6, b.x + b.w / 2) : b.x + b.w + 8, b.y + b.h / 2];
  return dropped(kind, gs, find, r, a, [to[0] - x, to[1] - y], to);
}
const values = (gs: Groups) => gs.map((g) => g.map((i) => i.lay!.v - (i.less ?? 0)));

it("draws strips to one scale, and amounts of another kind to their own", () => {
  const all = places("strips", [[bit(60)], [bit(30)], [{ lay: { v: 9000, s: "9 km", kind: 1 } }]], find, room("strips", 3));
  expect(all[1].w).toBeCloseTo(all[0].w / 2, 6);
  expect(all[2].w).toBeCloseTo(all[0].w, 6);
});
it("lays a strip behind another, with those that lie behind it", () => {
  expect(values(put("strips", [[bit(68)], [bit(25)], [bit(40), bit(3)]], [2, 0], [1, 0], "behind"))).toEqual([[68], [25, 40, 3]]);
});
it("cuts a longer strip with a shorter one, which goes back, and never the other way round", () => {
  const once = put("strips", [[bit(190)], [bit(25)]], [1, 0], [0, 0], "on");
  expect(values(once)).toEqual([[165], [25]]);
  expect(values(put("strips", [[bit(25)], [bit(190)]], [1, 0], [0, 0], "on"))).toEqual([[25], [190]]);
  expect(values(put("strips", [[bit(25)], [bit(25)]], [1, 0], [0, 0], "on"))).toEqual([[25]]);
});
it("doesn't say how long a strip is once it is cut, or how much is poured together", () => {
  const cut = put("strips", [[bit(190)], [bit(25)]], [1, 0], [0, 0], "on");
  expect(drawn("strips", cut, find, room("strips", 2)).match(/>[\d/]+</g)).toEqual([">25<"]);
  const poured = put("glasses", [[bit(1 / 2, "1/2")], [bit(1 / 3, "1/3")]], [1, 0], [0, 0], "on");
  expect(poured).toHaveLength(1);
  expect(drawn("glasses", poured, find, room("glasses", 1))).not.toMatch(/>[\d/]+</);
});
it("puts away what is dropped off the bench", () => {
  expect(values(put("strips", [[bit(68)], [bit(25)]], [1, 0], [0, 0], "off"))).toEqual([[68]]);
  expect(values(put("glasses", [[bit(0.5)], [bit(0.25)]], [0, 0], [1, 0], "off"))).toEqual([[0.25]]);
});
it("lays strips of one number end to end, and puts each glass by itself", () => {
  const f = clipped(7, 8), twice = (k: Kind) => [0, 1, 0].reduce((g: Groups, k_) => laid(k, g, f, { l: 1, k: k_ }), []);
  expect(twice("strips").map((g) => g.length)).toEqual([2, 1]);
  expect(twice("glasses").map((g) => g.length)).toEqual([1, 1, 1]);
});
it("keeps many glasses on the bench", () => {
  const r = room("glasses", 2), all = places("glasses", [[bit(74 + 6 / 7)], [bit(524 / 7)]], find, r);
  expect(all[1].x + all[1].w).toBeLessThanOrEqual(r.x + r.w);
  expect(all[0].w).toBeCloseTo(all[1].w, 3);
});
