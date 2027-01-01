/** A sneaky lick at the cocoa baths (buildings/tomixed.1): a look left, a look right, a tiptoe up beside the door and a long
 *  pink tongue on the quarter of chocolate set in it, eyes shut with delight. The door opens a crack and two eyes look out
 *  of the dark. They freeze, tongue still out. Very slowly it goes in. A polish of the door with a sleeve, as though that
 *  was what they came for, and a stroll back, whistling. The door shuts exactly as it was. */
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 276;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

// Where things are, in pixels of building.png from the foot of the middle of the door: a column right, a row up.
// Seat 0 is .9 in front of the door. Beside it, the licker's feet are two rows below the door's foot.
const BESIDE = { dx: -1.2, dy: .617 }, DOWN = 2;
/** A pixel of height. Sunk and lifted by it while they stand there, they look as ever but cast no shadow on the door. */
const PIXEL = .1414;
/** A point on the building, as a column and row of the licker's own picture while they stand beside the door. */
const own = (c: number, r: number): [number, number] => [c - Math.round(BESIDE.dx * 10), r + DOWN];

// ---- The licker. ----

/** Their body, without its limbs: how far it reaches forward and toward us, and where the mouth is. */
function mouth(s: Solids, p: Body) {
  const solid = s.list.filter((q) => q.colour !== MATERIALS.black);
  const top = Math.max(...solid.map((q) => q.hi[2])), z = (p.eyeline ?? top - .2) - .2;
  const level = solid.filter((q) => q.lo[2] <= z && q.hi[2] >= z), body = level.length ? level : solid;
  const front = Math.max(...body.map((q) => q.hi[0])), near = Math.min(...body.map((q) => q.lo[1]));
  return spot([front - .1, near, z]);
}

/** The tongue, `out` of the way from the mouth to the chocolate, its tip `lift` rows above the chocolate's middle. */
const tongue = (out: number, lift: number): Hold => (s, p) => {
  const [mc, mr] = mouth(s, p), [tc, tr] = own(-3, 5);
  const tip: [number, number] = [Math.round(mix(mc, tc, out)), Math.round(mix(mr, tr + lift, out))];
  const dots: Dot[] = [px(mc, mr, "#230820"), px(mc, mr - 1, "#230820")];
  if (out < .06) return dots;
  // It sags a little on the way, as a long tongue does.
  const mid: [number, number] = [Math.round((mc + tip[0]) / 2), Math.round((mr + tip[1]) / 2 - out)];
  const way = [...line([mc, mr], mid), ...line(mid, tip)];
  for (const [c, r] of way) dots.push(px(c, r - 2, "#6f0f32"));
  for (const [c, r] of way) dots.push(px(c, r - 1, "#b47a8f"), px(c, r, "#eeada4"));
  dots.push(px(tip[0] + 1, tip[1], "#eeada4"), px(tip[0] + 1, tip[1] - 1, "#b47a8f"));
  return dots;
};

/** A sleeve rubbing round and round on the chocolate, and a shine left behind it. */
const polishing = (k: number, reach: number): Hold => (s, p, hands) => {
  const [mc] = mouth(s, p), a = k / 2.2, [tc, tr] = own(-1, 4);
  const [x, y, z] = hands[0];
  const c = Math.round(mix(mc, tc + 2.2 * Math.cos(a), reach)), r = Math.round(tr + 1.8 * Math.sin(a) * reach);
  const to: V3 = [(c + .5) / 10, y - .05, Math.max(.25, (r + .5) / 7.07 - y + .05)];
  for (let i = 0; i < 9; i++) s.ball("black", mix(x, to[0], i / 8), mix(y, to[1], i / 8), mix(z, to[2], i / 8), .075);
  const cuff = stamp([".ww.", "wwwb", "wwbb", ".bb."], { w: "#faf3e0", b: "#b0d3db" }, c - 2, r + 1);
  return reach > .9 && mod(k, 14) < 5 ? [...cuff, ...stamp([".y.", "yyy", ".y."], { y: "#ffeea2" }, tc + 3, tr + 4)] : cuff;
};

/** Notes that float up from their lips and drift off behind. */
const NOTE = [".aa.", ".a.a", ".a..", "aa..", "aa.."];
const HEART = [".a.a.", "aaaaa", ".aaa.", "..a.."];
const floating = (shape: string[], light: string, dark: string, froms: number[], k: number): Hold => (s) => {
  const top = Math.max(...s.list.map((q) => q.hi[2])), row = spot([0, 0, top])[1];
  const dots: Dot[] = [];
  for (const from of froms) {
    const t = span(k, from, from + 22);
    if (t < 0 || t >= 1) continue;
    const c = Math.round(3 + 4 * t + Math.sin(t * 7)), r = row - 1 + Math.round(t * 9);
    dots.push(...stamp(shape, { a: dark }, c + 1, r - 1), ...stamp(shape, { a: light }, c, r));
  }
  return dots;
};
const whistling = (k: number) => floating(NOTE, "#faf3e0", "#230820", [224, 238, 252], k);
/** Bliss: little hearts, while nobody knows. */
const bliss = (k: number) => floating(HEART, "#eeada4", "#6f0f32", [80, 98], k);

function pose(_seat: number, k: number): Pose {
  const blink = [6, 7, 44, 45, 170, 171, 190, 191, 262, 263].includes(k);
  // Look left... look right... and at us.
  if (k < 40) {
    const face: Face = within(k, 10, 21) ? 3 : within(k, 21, 32) ? 1 : within(k, 32, 40) ? 0 : 2;
    return { face, blink, lean: within(k, 13, 20) ? -.05 : within(k, 24, 31) ? .05 : 0 };
  }
  // On tiptoe, high careful steps, to the side of the door.
  if (k < 64) {
    const t = ease(k, 40, 64);
    return {
      face: 3, dx: BESIDE.dx * t, dy: BESIDE.dy * t, step: Math.floor(k / 4) % 4, hop: Math.floor(k / 4) % 2 ? .14 : 0,
      arms: [[-1, .22, .18, .12], [1, .22, .18, .12]],
    };
  }
  const here = { face: 1 as Face, ...BESIDE, hop: PIXEL, sunk: PIXEL };
  // Out it comes, and up and down the chocolate, eyes shut.
  if (k < 126) {
    const out = ease(k, 68, 82), lick = out < 1 ? 0 : Math.round(1.6 * Math.sin(((k - 82) / 22) * 2 * Math.PI));
    return { ...here, blink: k >= 74, lean: lick > 0 ? .03 : 0, hold: k >= 66 ? (s, p, hands) => [...(tongue(out, lick)(s, p, hands) ?? []), ...(bliss(k)(s, p, hands) ?? [])] : undefined };
  }
  // Caught. Not a hair moves. Then, very slowly, in it goes.
  if (k < 196) {
    const out = 1 - ease(k, 156, 194);
    return { ...here, blink, hold: tongue(out, 0) };
  }
  // Just polishing!
  if (k < 222) {
    const reach = ease(k, 196, 202) - ease(k, 217, 222);
    return { ...here, dx: BESIDE.dx + .1 * reach, hold: polishing(k, reach), arms: [[-1, 0, 0, 0]] };
  }
  // And away, whistling, not a care.
  if (k < 254) {
    const t = ease(k, 222, 254);
    return { face: k < 236 ? 3 : 0, dx: BESIDE.dx * (1 - t), dy: BESIDE.dy * (1 - t), step: Math.floor(k / 4) % 4, hold: whistling(k) };
  }
  return { face: k < 266 ? 0 : 2, blink, hold: k < 266 ? whistling(k) : undefined };
}

// ---- The door, which opens inward on its left hinge. ----

/** How wide the crack is, in pixels, from one frame on. */
const CRACK: [number, number][] = [[0, 0], [100, 1], [108, 2], [112, 3], [116, 4], [119, 6], [246, 4], [250, 3], [254, 2], [258, 1], [262, 0]];
const crack = (k: number) => CRACK.filter(([from]) => k >= from).at(-1)![1];

/** The leaf and the dark beside it, over building.png's door: columns -6 to 5, rows 0 to 11. */
function door(_s: Solids, k: number): Dot[] | void {
  const g = crack(k);
  if (!g) return;
  const dots: Dot[] = [], wide = 12 - g, edge = -7 + wide;
  // The quarter of chocolate narrows with the leaf it is set in.
  const left = -6 + Math.round(wide / 4), right = -7 + Math.round((wide * 3) / 4);
  for (let r = 0; r < 12; r++) for (let c = -6; c <= 5; c++) {
    let colour = c > edge ? "#230820" : c === edge ? "#6f0f32" : r === 11 ? "#e16052" : "#9e3443";
    if (c >= left && c <= right && r >= 3 && r <= 7) colour = r === 7 ? "#a57c5f" : c === left ? "#8b5846" : c === right ? "#4e2c2f" : "#5e3b32";
    dots.push(px(c, r, colour));
  }
  // Two eyes, narrowed at first, then wide, on whoever it is; they follow them away.
  if (g === 6 && k >= 122 && !within(k, 146, 149) && !within(k, 208, 211)) {
    const open = k >= 128;
    for (const c of [1, 4]) {
      dots.push(px(c, 4, open ? "#230820" : "#faf3e0"), px(c + 1, 4, "#faf3e0"));
      if (open) dots.push(px(c, 5, "#faf3e0"), px(c + 1, 5, "#faf3e0"));
    }
  }
  return dots;
}

/** door-canopy.png again, where it hangs before the top of the door: its rows 96 to 100, columns 134 to 145. */
const SHADE = ["rrrwwwwwwrrr",
               "rrrwwwwwwrrr",
               "rrrwwwwwwrrr",
               "rrrwwwwwwrrr",
               " ggHHHHHHggg"];
const canopy = (): Dot[] => stamp(SHADE, { r: "#e16052", w: "#faf3e0", g: "#7c2938", H: "#4c3d48" }, -6, 11);

/** Behind the licker: the door's own place, .9 from seat 0. */
const AT_DOOR = .9;

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: AT_DOOR, draw: door },
    { needs: "door-canopy", x: 0, y: AT_DOOR - .01, draw: (_s, k) => (crack(k) ? canopy() : undefined) },
  ],
} satisfies Act;
