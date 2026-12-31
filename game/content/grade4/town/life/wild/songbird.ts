import { px, stamp } from "../../../../../src/life/pixels";
import type { Animal, Step } from "../../../../../src/life/wild";

/** A little songbird of the meadows: hops, pecks, looks about, and now and then flies a round and comes down again.
 *  A robin, a bluebird or a finch. Placed by hand, facing right; the other way is its mirror. */

// h head, m back, w wing, t tail, c breast, u belly, e eye, k beak, l leg
const KINDS: Record<string, string>[] = [
  { h: "#5e3b32", m: "#724f40", w: "#4e2c2f", t: "#4e2c2f", c: "#e16052", u: "#e9dabc", e: "#0d021e", k: "#f9cc69", l: "#4e2c2f" },
  { h: "#3d6db5", m: "#3d6db5", w: "#1e3986", t: "#233461", c: "#f4964c", u: "#faf3e0", e: "#0d021e", k: "#e3b347", l: "#4e2c2f" },
  { h: "#f9cc69", m: "#e3b347", w: "#3a2532", t: "#3a2532", c: "#ffeea2", u: "#f9cc69", e: "#0d021e", k: "#d57c47", l: "#5e3b32" },
];

const SIDE: Record<string, string[]> = {
  stand: ["....hh..", "....hek.", "t.mmhcc.", ".tmwwcc.", "...wwcu.", "....l.l."],
  // The head turned over its shoulder.
  back: ["...hh...", "..kehh..", "t.mmhcc.", ".tmwwcc.", "...wwcu.", "....l.l."],
  // Head up a little further, singing.
  sing: ["....hhk.", "....he..", "....hck.", "t.mmhcc.", ".tmwwcc.", "...wwcu.", "....l.l."],
  dip: ["t.......", ".tmm.hh.", "..mwwhek", "...wwcc.", "....l.l."],
  peck: ["t.......", ".t......", ".tmm....", "..mwwhh.", "...wwche", "....l.lk"],
  hop: ["....hh..", "....hek.", "t.mmhcc.", ".tmwwcc.", "...wwuu.", "....ll.."],
  up: ["..w.....", "..ww.hh.", "...wwhek", "ttmmwcc.", "...ccu..", "........"],
  level: ["........", ".....hh.", ".....hek", "ttwwwcc.", "..wwcu..", "........"],
  down: [".....hh.", "ttmmmhek", "...wwcc.", "...wwu..", "...w....", "........"],
  glide: ["........", ".....hh.", "..w..hek", "ttwwwcc.", "...ccu..", "........"],
};
const FRONT = [".hhh.", "hekeh", "mcccm", "wcccw", ".uuu.", ".l.l."];

const LOOP = 360, FAR = 19, DEEP = 8, HIGH = 13;

type Now = { pose: string; dir: number; x: number; y?: number; alt?: number };
/** What it does on the ground: a pose, held for so many frames, or hops of three pixels each. */
type Act = [pose: string, frames: number, dir: number] | ["go", number, number];
const pecks = (dir: number, n: number): Act[] => [["dip", 2, dir], ...Array.from({ length: n }, (): Act[] => [["peck", 3, dir], ["dip", 5, dir]]).flat()];
const BEFORE: Act[] = [
  ["stand", 16, 1], ...pecks(1, 2), ["stand", 12, 1], ["go", 3, 1], ["stand", 8, 1], ["front", 20, 1], ...pecks(1, 3),
  ["back", 14, 1], ["stand", 6, -1], ["go", 5, -1], ["stand", 14, -1], ...pecks(-1, 2), ["sing", 5, -1], ["stand", 4, -1], ["sing", 7, -1], ["stand", 14, -1],
  ["go", 2, 1], ["stand", 10, 1], ["dip", 4, 1],
];
const FLIGHT = 84;
const AFTER: Act[] = [["dip", 4, 1], ["stand", 14, 1], ["back", 12, 1], ["stand", 8, 1], ...pecks(1, 1), ["front", 16, 1]];
const HOP = 6;

function play(acts: Act[], k: number, x: number): { now?: Now; used: number; x: number } {
  let used = 0;
  for (const [pose, long, dir] of acts) {
    const frames = pose === "go" ? long * HOP : long, t = k - used;
    if (t < frames) {
      if (pose !== "go") return { now: { pose, dir, x }, used, x };
      const i = t % HOP, moved = 3 * Math.floor(t / HOP) + [0, 1, 2, 3, 3, 3][i];
      return { now: { pose: i === 1 || i === 2 ? "hop" : "stand", dir, x: x + dir * moved, alt: [0, 1, 2, 0, 0, 0][i] }, used, x };
    }
    used += frames;
    if (pose === "go") x += dir * 3 * long;
  }
  return { used, x };
}

const smooth = (v: number) => { const c = Math.min(1, Math.max(0, v)); return c * c * (3 - 2 * c); };
/** A round out over the far side and back to where it left from. */
function fly(t: number, x: number): Now {
  const u = t / FLIGHT, a = 2 * Math.PI * (u * .7 + smooth(u) * .3), dir = Math.cos(a) >= 0 ? 1 : -1;
  const alt = Math.max(1, Math.round(HIGH * Math.min(smooth(u / .24), smooth((1 - u) / .28))));
  // Beats going up and coming in, with a short glide between.
  const gliding = (t >= 36 && t < 46) || (t >= 60 && t < 68);
  const pose = t >= FLIGHT - 4 ? "up" : gliding ? "glide" : ["up", "level", "down", "level"][Math.floor(t / 2) % 4];
  // It leans out to FAR and ends where it began.
  return { pose, dir, x: Math.round(x * Math.max(0, Math.cos(a)) + FAR * Math.sin(a)), y: -Math.round(DEEP * (1 - Math.cos(a)) / 2), alt };
}

/** The ground part takes what the flight leaves; it stands about for the rest. */
function at(k: number): Now {
  const before = play(BEFORE, k, 0);
  if (before.now) return before.now;
  const t = k - before.used;
  if (t < FLIGHT) return fly(t, before.x);
  const after = play(AFTER, t - FLIGHT, before.x);
  if (after.now) return after.now;
  // Home again in small hops, then quiet until the loop begins anew.
  const rest = t - FLIGHT - after.used, hops = Math.round(Math.abs(after.x) / 3), dir = after.x > 0 ? -1 : 1;
  const home = play([["stand", 4, dir], ["go", hops, dir]], rest, after.x);
  return home.now ?? { pose: "stand", dir: 1, x: 0 };
}

export default {
  size: { w: 12, h: 26, foot: 23 },
  loop: LOOP,
  reach: { x: 24, y: 28 },
  step: (k, n): Step => {
    // Each starts somewhere else in the loop, and every other one goes about it the other way round.
    const now = at((k + n * 137) % LOOP), side = n % 2 ? -1 : 1;
    return { key: `${n % KINDS.length} ${now.pose} ${now.dir * side} ${now.alt ?? 0}`, x: now.x * side, y: now.y ?? 0 };
  },
  draw: (_, key) => {
    const [kind, pose, dir, alt] = key.split(" "), colours = KINDS[Number(kind)], up = Number(alt);
    const rows = pose === "front" ? FRONT : SIDE[pose].map((r) => (dir === "1" ? r : [...r].reverse().join("")));
    // Its shadow stays on the grass, smaller when it is high.
    const shadow = (up > 6 ? [-1, 0] : [-2, -1, 0, 1]).map((c) => px(c, up ? -1 : 0, "#629265"));
    return [...shadow, ...stamp(rows, colours, pose === "front" ? -2 : -4, rows.length - 1 + up)];
  },
} satisfies Animal;
