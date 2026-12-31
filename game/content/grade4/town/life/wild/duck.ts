import type { Dot } from "../../../../../src/life/draw";
import { px, stamp } from "../../../../../src/life/pixels";
import type { Animal } from "../../../../../src/life/wild";

/** Ducks on the river: a hen, her ducklings and a drake. Each paddles a slow oval that runs with the water, and now
 *  and then stops to dabble, tail up. Placed by hand, pixel by pixel, so that there is no shadow to lift it off the water. */

// h head lit, H head, E eye, B bill, R collar, N breast, L back, W wing, M flank, D belly at the waterline, T tail
type Who = "hen" | "duckling" | "drake";
const COLOURS: Record<Who, Record<string, string>> = {
  hen: { h: "#c39d63", H: "#8b5846", E: "#230820", B: "#f4964c", R: "#c39d63", N: "#a57c5f", L: "#d7ae76", W: "#724f40", M: "#a57c5f", D: "#5e3b32", T: "#e9dabc" },
  duckling: { h: "#ffeea2", H: "#f9cc69", E: "#230820", B: "#d57c47", R: "#f9cc69", N: "#f9cc69", L: "#f9cc69", W: "#a57c5f", M: "#f9cc69", D: "#e3b347", T: "#ffeea2" },
  drake: { h: "#54924f", H: "#2d514a", E: "#10142b", B: "#f9cc69", R: "#faf3e0", N: "#7c2938", L: "#e6e3e3", W: "#8b7cac", M: "#c8c1c8", D: "#745f99", T: "#30151b" },
};

// Five ways of facing; the three to the left are the right ones mirrored.
type View = "side" | "front" | "back" | "nearer" | "farther" | "dip" | "up";
const ADULT: Record<View, string[]> = {
  side: [
    "......hh..",
    ".....hhEh.",
    ".....HHHBB",
    "......RR..",
    "T..LLLNNN.",
    "TTLWWWLNN.",
    ".MMMWWMMN.",
    "..DDDDDD.."],
  front: [
    "...TT...",
    "..LLLL..",
    ".LhhhhL.",
    "LLEhhELL",
    "WLHBBHLW",
    "WWRBBRWW",
    ".MNNNNM.",
    "..DDDD.."],
  back: [
    "...hh...",
    "..hhhh..",
    "..HHHH..",
    "..LRRL..",
    ".WLLLLW.",
    ".WWLLWW.",
    ".MWTTWM.",
    "..DTTD.."],
  nearer: [
    ".....hhh..",
    "T...hhEhE.",
    "TLL.HHHBBB",
    ".LLLLRR...",
    ".LWWWLNN..",
    ".MWWWNNN..",
    "..MMMNN...",
    "...DDDD..."],
  farther: [
    ".....hh...",
    "....hhhEB.",
    "....HHHHBB",
    "...LRRH...",
    ".LLLLLNN..",
    "TLWWWLMM..",
    "TTMWWMM...",
    ".TDDDD...."],
  dip: [
    "T.........",
    "TTLLL.....",
    ".LWWWLL...",
    ".MWWWMNNh.",
    "..DDDDDHHH"],
  up: [
    "....T...",
    "...TT...",
    "...TLL..",
    "..BLLLB.",
    "..LWWLL.",
    ".LWWWWM.",
    ".MMMMMM.",
    "..DDDD.."],
};
const SMALL: Record<View, string[]> = {
  side: [
    "...hh.",
    "...hEh",
    "...HHBB",
    "hLLNN.",
    "MWWMM.",
    ".DDD.."],
  front: [
    ".hh.",
    "hhhh",
    "EhhE",
    "MBBM",
    "MNNM",
    ".DD."],
  back: [
    ".hh.",
    "hhhh",
    ".HH.",
    "LWWL",
    "MTTM",
    ".DD."],
  nearer: [
    "..hh..",
    ".hhhh.",
    "hLEhEB",
    "MWNBB.",
    "MMNN..",
    ".DD..."],
  farther: [
    "..hh..",
    ".hhhEB",
    ".HHHB.",
    "LWWN..",
    "TMMM..",
    ".DD..."],
  dip: [
    "h.....",
    "LLL...",
    "MWWNh.",
    ".DDDHH"],
  up: [
    "..T..",
    "..TL.",
    ".BLLB",
    ".LWL.",
    ".DDD."],
};

/** The eight ways it can head, clockwise from the right: the view, whether it is mirrored, and the way on screen. */
const HEADINGS: [View, boolean, number, number][] = [
  ["side", false, 1, 0], ["nearer", false, .8, .6], ["front", false, 0, 1], ["nearer", true, -.8, .6],
  ["side", true, -1, 0], ["farther", true, -.8, -.6], ["back", false, 0, -1], ["farther", false, .8, -.6],
];

const NEAR = "#7bb4e0", FAINT = "#5596c4", GLINT = "#b0d3db", UNDER = "#2a566a", DEEP = "#3d6db5";

/** The water a paddling duck leaves: two arms of short dashes that spread from its stern and die away. */
function wake(small: boolean, heading: number, beat: number): Dot[] {
  const [, , fx, fy] = HEADINGS[heading], dots: Dot[] = [], half = small ? 2.5 : 4.5;
  for (let i = 0; i < (small ? 2 : 3); i++) {
    const back = half + .5 + i * 2.2 + beat * .55, out = (small ? 1 : 2) + i * .9 + beat * .22;
    for (const side of [-1, 1]) {
      const x = -fx * back - fy * side * out, y = -fy * back * .75 + fx * side * out * .75 - (small ? 0 : 1);
      // (x, y) on screen, y down, about the middle of the hull.
      const colour = i === 0 ? NEAR : FAINT, c = Math.round(x), r = Math.round((small ? 0 : .5) - y);
      dots.push(px(c, r, colour));
      if (i < 2) dots.push(px(c - Math.sign(Math.round(fx * 2)), r + Math.sign(Math.round(fy * 2)), colour));
    }
  }
  return dots;
}

/** A ring going out from where it dabbles or has just come up. */
function ring(small: boolean, age: number): Dot[] {
  const rx = (small ? 3.5 : 5.5) + age * 1.1, ry = (small ? 1.5 : 2.5) + age * .55, colour = age < 2 ? NEAR : FAINT;
  const some = age < 1 ? [20, 55, 125, 160, 200, 235, 305, 340] : age < 3 ? [10, 35, 145, 170, 215, 325, 90, 270] : [0, 180, 60, 120, 250, 290];
  return some.map((d) => px(Math.round(Math.cos(d * Math.PI / 180) * rx - .5), Math.round(Math.sin(d * Math.PI / 180) * ry - .5), colour));
}

function duck(who: Who, view: View, mirrored: boolean, beat: number): Dot[] {
  const small = who === "duckling", art = (small ? SMALL : ADULT)[view], w = Math.max(...art.map((r) => r.length));
  const rows = art.map((r) => r.padEnd(w, "."));
  const shown = mirrored ? rows.map((r) => [...r].reverse().join("")) : rows;
  const left = -Math.ceil(w / 2), foot = shown[shown.length - 1];
  const from = foot.search(/[^.]/), to = w - 1 - [...foot].reverse().join("").search(/[^.]/);
  // Its dark likeness just under it, broken and shifting, and a glint where the water laps its sides.
  const under: Dot[] = [];
  for (let i = from; i <= to; i++) under.push(px(left + i, -2, UNDER));
  for (let i = from + 1; i < to; i++) if ((i + beat) % 3) under.push(px(left + i, -3, DEEP));
  const lap = beat % 2 ? [px(left + from - 1, -1, GLINT), px(left + to + 1, -1, NEAR)] : [px(left + from - 1, -1, NEAR), px(left + to + 1, -1, GLINT)];
  return [...under, ...lap, ...stamp(shown, COLOURS[who], left, shown.length - 2)];
}

const LOOP = 540;
/** Where in the loop it dabbles, and for how long. */
const DABBLE = 200, FOR = 66, AFTER = 30;
const whoIs = (n: number): Who => (["hen", "duckling", "drake"] as const)[n % 3];

export default {
  size: { w: 32, h: 34, foot: 21 },
  loop: LOOP,
  reach: { x: 8, y: 16 },
  step(k, n) {
    const who = whoIs(n), t = (k + n * 173) % LOOP;
    // How far round its oval it is: it holds still to dabble, and drifts faster and slower on the way.
    const swum = t < DABBLE ? t : t < DABBLE + FOR ? DABBLE : t - FOR, turn = swum / (LOOP - FOR);
    const a = 2 * Math.PI * turn + .35 * Math.sin(4 * Math.PI * turn) + n * .9;
    const wide = who === "duckling" ? 4 : 6, long = who === "duckling" ? 11 : 13;
    const x = Math.round(wide * Math.cos(a)), y = Math.round(long * Math.sin(a));
    // It heads the way it goes, the up and down taken a little short so that it turns through every side.
    const way = Math.atan2(long * Math.cos(a) * .6, -wide * Math.sin(a));
    const heading = (Math.round(way / (Math.PI / 4)) + 8) % 8;
    const since = t - DABBLE, small = who === "duckling" ? "duckling" : who;
    if (since >= 0 && since < FOR) {
      const facing = Math.cos(way) < 0 ? "l" : "r";
      if (since < 7 || since >= FOR - 7) return { key: `${small} dip ${facing} ${Math.floor(since / 4) % 4}`, x, y };
      // Its tail waggles as it feeds.
      return { key: `${small} up ${Math.floor(since / 9) % 3 === 1 ? "l" : "r"} ${Math.floor((since - 7) / 7) % 4}`, x, y };
    }
    if (since >= FOR && since < FOR + AFTER) return { key: `${small} rest ${heading} ${Math.floor((since - FOR) / 8)}`, x, y };
    return { key: `${small} swim ${heading} ${Math.floor(k / 9) % 4}`, x, y };
  },
  draw(_, key) {
    const [who, doing, at, b] = key.split(" ") as [Who, string, string, string], beat = Number(b), small = who === "duckling";
    if (doing === "dip" || doing === "up") return [...ring(small, beat), ...duck(who, doing, at === "l", beat)];
    const [view, mirrored] = HEADINGS[Number(at)];
    return [...(doing === "rest" ? ring(small, beat) : wake(small, Number(at), beat)), ...duck(who, view, mirrored, beat)];
  },
} satisfies Animal;
