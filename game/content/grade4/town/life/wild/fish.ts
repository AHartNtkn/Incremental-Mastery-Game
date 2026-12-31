// A fish in the river: a soft dark shape gliding under the water, which once a round leaps in a low arc,
// lands in a spread of rings and stays out of sight for a while.

import type { Animal } from "../../../../../src/life/wild";
import { px, stamp } from "../../../../../src/life/pixels";

const SWIM = 272, LEAP = 16, SPLASH = 32, QUIET = 40, LOOP = SWIM + LEAP + SPLASH + QUIET;

/** Under water: the body, and the thinner parts the water nearly hides. */
const DEEP = [["#3e609d", "#3d6db5"], ["#2d717f", "#368e90"], ["#2f4f98", "#3d6db5"]];
/** In the air: back, belly, fins and tail. */
const BRIGHT = [["#2a566a", "#e9dabc", "#2d717f"], ["#233461", "#c8c1c8", "#3e609d"], ["#436156", "#f9cc69", "#54924f"]];

// The way it swims, as far from home on screen; the first and last points only set the ends' direction.
const PATH = [[6, 11], [6, 4], [5, -4], [2, -11], [-3, -12], [-5, -6], [-3, 1], [2, 6], [3, 11], [-1, 13], [-6, 11], [-8, 7], [-6, 3], [-1, 1]];
const spline = (i: number, t: number, a: number) => {
  const [p, q, r, s] = [PATH[i - 1][a], PATH[i][a], PATH[i + 1][a], PATH[i + 2][a]];
  return q + .5 * t * (r - p + t * (2 * p - 5 * q + 4 * r - s + t * (3 * q - p - 3 * r + s)));
};
// Points along it with the length so far, so that it swims at an even pace.
const trail: [x: number, y: number, far: number][] = [];
for (let i = 1; i < PATH.length - 2; i++) for (let j = i === 1 ? 0 : 1; j <= 20; j++) {
  const x = spline(i, j / 20, 0), y = spline(i, j / 20, 1), last = trail.at(-1);
  trail.push([x, y, last ? last[2] + Math.hypot(x - last[0], y - last[1]) : 0]);
}
const along = (far: number) => {
  const all = trail.at(-1)![2], d = Math.min(Math.max(far, 0), all);
  const i = Math.max(trail.findIndex((p) => p[2] >= d), 1), a = trail[i - 1], b = trail[i], t = (d - a[2]) / (b[2] - a[2] || 1);
  return { x: a[0] + (b[0] - a[0]) * t, y: a[1] + (b[1] - a[1]) * t };
};

// Heading up the screen: broad at the shoulder, narrowing to a forked tail, which swings to either side.
const UP = ["..d..", ".ddd.", "sddds", ".ddd.", ".ddd.", ".sds.", "..d..", "..d..", ".s.s."];
const upright = (swing: number) => UP.map((r, j) => {
  const by = j < 6 ? 0 : j < 7 ? (swing > 0 ? 1 : 0) - (swing < 0 ? 1 : 0) : swing;
  return `.${r}.`.slice(1 - by, 8 - by);
});
// Heading up and to the right.
const BODY = [".....dd", "...sddd", "...ddd.", "..dddd.", "..dds.."];
const TAILS = [["sdd....", "..s...."], ["ssd....", "..s...."], [".sd....", "s.s...."]];
type Way = "n" | "ne" | "e" | "se" | "s" | "sw" | "w" | "nw";
const WAYS: Way[] = ["e", "se", "s", "sw", "w", "nw", "n", "ne"];
const mirror = (rows: string[]) => rows.map((r) => [...r].reverse().join(""));
const turn = (rows: string[]) => [...rows[0]].map((_, i) => rows.map((r) => r[i]).reverse().join(""));   // a quarter to the right
function shape(way: Way, swing: number): string[] {
  if (way.length === 1) {
    const up = upright(swing);
    return way === "n" ? up : way === "s" ? [...up].reverse() : way === "e" ? turn(up) : mirror(turn(up));
  }
  const ne = [...BODY, ...TAILS[swing + 1]];
  return way === "ne" ? ne : way === "nw" ? mirror(ne) : way === "se" ? [...ne].reverse() : mirror([...ne].reverse());
}

// Out of the water, leaping to the right: rising, level and falling. b back, w belly, f fin, t tail, e eye.
const AIR = {
  rise: ["....bbb", "...bbeb", "..fbbw.", ".fbbw..", ".bbw...", "ttb....", ".t....."],
  level: ["t..ff....", "tt.bbbbb.", ".tbbbbbeb", "tt.wwwww.", "t........"],
  fall: [".t.....", "ttbf...", ".wbbf..", "..wbbf.", "...wbbb", "....web", ".....bb"],
};

// A ring on the water, squashed by the camera, broken where the light leaves it.
function ring(radius: number, colour: string, gaps: boolean) {
  const seen = new Map<string, [number, number]>();
  for (let i = 0; i < 80; i++) {
    const a = (i / 80) * 2 * Math.PI;
    if (gaps && Math.abs(Math.cos(2 * a)) < .35) continue;
    const c = Math.round(radius * Math.cos(a)), r = Math.round(radius * .6 * Math.sin(a));
    seen.set(`${c},${r}`, [c, r]);
  }
  return [...seen.values()].map(([c, r]) => px(c, r, colour));
}

const fish: Animal = {
  size: { w: 24, h: 30, foot: 15 },
  loop: LOOP,
  reach: { x: 10, y: 14 },
  step(k, n) {
    const t = (k + n * 137) % LOOP, side = n % 2 ? -1 : 1, hue = n % DEEP.length;
    const at = (x: number, y: number, key: string) => ({ key, x: Math.round(x) * side || 0, y: Math.round(y) || 0 });
    const facing = side > 0 ? "r" : "l";
    if (t < SWIM) {
      const pace = trail.at(-1)![2] / SWIM, p = along(t * pace), a = along(t * pace - 2), b = along(t * pace + 2);
      const i = Math.round(Math.atan2(b.y - a.y, (b.x - a.x) * side) / (Math.PI / 4));
      const swing = [-1, 0, 1, 0][Math.floor(t / 4) % 4];
      // Rising from the deep at first.
      return at(p.x, p.y, `swim ${WAYS[(i + 8) % 8]} ${swing} ${hue} ${t < 12 ? 1 : 0}`);
    }
    if (t < SWIM + LEAP) {
      const u = (t - SWIM + .5) / LEAP, high = Math.round(36 * u * (1 - u));
      return at(-6 + 12 * u, 3 - high, `leap ${facing} ${u < .34 ? "rise" : u < .66 ? "level" : "fall"} ${high} ${hue}`);
    }
    const since = t - SWIM - LEAP;
    return since < SPLASH ? at(6, 3, `splash ${Math.floor(since / 2)}`) : undefined;
  },
  draw(_, key) {
    const [what, ...rest] = key.split(" ");
    if (what === "swim") {
      const [way, swing, hue, faint] = rest, [body, soft] = DEEP[+hue], rows = shape(way as Way, +swing);
      return stamp(rows, +faint ? { d: soft } : { d: body, s: soft }, -(rows[0].length >> 1), rows.length >> 1);
    }
    if (what === "leap") {
      const [facing, pose, high, hue] = rest, [b, w, f] = BRIGHT[+hue];
      let rows: string[] = AIR[pose as keyof typeof AIR];
      if (facing === "l") rows = mirror(rows);
      const h = +high, c = -(rows[0].length >> 1);
      // Its shadow on the water under it, and drops where it has just left or is about to meet it.
      const under = [-2, -1, 0, 1, 2].map((i) => px(i, -h, "#3d6db5"));
      const drops = h > 6 ? [] : [[-4, -h + 1], [-3, -h - 1], [3, -h], [4, -h + 2]].map(([x, y]) => px(x, y, "#b0d3db"));
      return [...under, ...stamp(rows, { b, w, f, t: f, e: "#10142b" }, c, rows.length >> 1), ...drops];
    }
    const i = +rest[0], out = [];
    // Two rings, the second after the first, paling as they spread.
    for (const [from, far] of [[0, 9], [5, 6]]) {
      const age = i - from;
      if (age < 0 || age > 11) continue;
      out.push(...ring(3 + (far - 3) * Math.sin((age / 11) * Math.PI / 2), age < 4 ? "#b0d3db" : age < 8 ? "#7bb4e0" : "#5596c4", age > 6));
    }
    // The water thrown up falls back.
    if (i < 5) {
      const up = [3, 5, 5, 3, 1][i], wide = 2 + i;
      out.push(px(-wide, up - 1, "#b0d3db"), px(wide, up - 1, "#b0d3db"), px(-1, up + 1, "#faf3e0"), px(1, up, "#b0d3db"));
      if (i < 3) out.push(...stamp([".w.", "w.w"], { w: "#faf3e0" }, -1, 1));
    }
    return out;
  },
};

export default fish satisfies Animal;
