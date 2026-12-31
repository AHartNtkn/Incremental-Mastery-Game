/** A small moment under the toy station's green engine: somebody in a little red station cap peers up its chimney. The
 *  engine grunts and puffs, and the cap sails up on the puff. They run left, right, left under it, arms out, while it
 *  swings the other way each time, and it lands behind them, on the chimney. The next puff sends it straight back down on
 *  to their head, back to front and over the eyes. They salute the engine, sooty, and put it right. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 288;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** A value that rests between moves: each [from, to, value] is eased to from the one before. */
const track = (k: number, start: number, moves: [from: number, to: number, value: number][]) => {
  let v = start;
  for (const [a, b, to] of moves) if (k > a) v = mix(v, to, swing(span(k, a, b)));
  return v;
};

/** The frames at which things happen. */
const GRUNT = 42, OFF = 52, HIGH = 74, FALL = 88, LANDS = 148, AGAIN = 178, DOWN = 202, ON = 210, ROUND = 232, RIGHT = 264;

// Everything here is placed by the pixels of front-engine.png: a column and a row of the building's picture. Seat 0 stands
// at column 100, its feet on row 114.
/** How far they have run, to a whole pixel. */
const X = (k: number) => Math.round(10 * track(k, 0, [[88, 102, 1.3], [104, 118, -.2], [120, 134, 1.3], [162, 176, 0]])) / 10;

// ---- The cap ----

const INKS: Record<string, string> = { o: "#230820", R: "#c34a48", L: "#e16052", D: "#9e3443", Y: "#f9cc69", W: "#faf3e0", K: "#38343f", k: "#8b7cac" };
/** As seen with its peak to us, to the right, away and to the left. */
const FRONT = ["..ooooo..", ".oLLRRRo.", ".oLRRRDo.", ".oYYWYYo.", "oKkkKKKKo", ".ooooooo."];
const SIDE = ["..ooooo....", ".oLLRRRo...", ".oLRRRDo...", ".oYWYYYoo..", ".ooooooKKo.", ".......oo.."];
const BACK = ["..ooooo..", ".oLLRRRo.", ".oLRRRDo.", ".oRRRRDo.", ".oYYoYYo.", "..oo.oo.."];
const TURNS = [FRONT, SIDE, BACK, SIDE.map((r) => [...r].reverse().join(""))];
type Put = (col: number, row: number, colour: string) => Dot;
/** The cap turned `turn` quarters, the middle of its crown at `col`, its lowest row at `row`, its crown `deeper` rows deeper. */
function cap(put: Put, col: number, row: number, turn: number, deeper = 0, lit = false): Dot[] {
  const t = ((Math.round(turn) % 4) + 4) % 4, plain = TURNS[t];
  const rows = [...plain.slice(0, 3), ...Array<string>(deeper).fill(plain[2]), ...plain.slice(3)];
  const left = Math.round(col) - (t === 3 ? 6 : 4), top = Math.round(row) - rows.length + 1;
  // In the air, a pale rim parts it from the busy wall behind.
  const rim = lit ? rows.flatMap((line, j) => [...line].flatMap((c, i): Dot[] => c === "." ? [] :
    [[-1, 0], [1, 0], [0, -1], [0, 1]].map(([a, b]) => put(left + i + a, top + j + b, INKS.W)))) : [];
  return rim.concat(rows.flatMap((line, j) => [...line].flatMap((c, i): Dot[] => c === "." ? [] : [put(left + i, top + j, INKS[c])])));
}

/** Where the cap rides while it is high, away from anyone's head: its column, its lowest row and how it is turned. */
function aloft(k: number): [number, number, number] | undefined {
  if (k >= OFF + 6 && k < HIGH) {
    const t = swing(span(k, OFF + 6, HIGH)), u = span(k, OFF + 6, HIGH);
    return [mix(100, 98, t), mix(86, 46, u * (2 - u)), 2 + Math.floor((k - OFF) / 7)];
  }
  if (k >= HIGH && k < FALL) return [98, 46 + Math.round(Math.sin((k - HIGH) / 3)), 5 + Math.floor((k - HIGH) / 8)];
  if (k >= FALL && k < LANDS) {
    // Like a leaf: out to one side, then the other, dipping in the middle of each swing and lifting at its end.
    const col = track(k, 98, [[88, 102, 88], [104, 118, 117], [120, 134, 87], [136, LANDS, 98]]);
    const row = track(k, 46, [[88, 102, 50], [104, 118, 54], [120, 134, 57], [136, LANDS, 64]]);
    const part = k < 104 ? span(k, 88, 102) : k < 120 ? span(k, 104, 118) : k < 136 ? span(k, 120, 134) : span(k, 136, LANDS);
    return [col, row + 4 * Math.sin(Math.PI * Math.min(1, part)), k < 103 ? 3 : k < 119 ? 1 : k < 135 ? 3 : k < 142 ? 1 : 0];
  }
  // At rest on the chimney, then up on the second puff and straight down.
  if (k >= LANDS && k < AGAIN + 4) return [98, k < LANDS + 3 ? 66 : 65, 0];
  if (k >= AGAIN + 4 && k < DOWN) {
    if (k < 192) { const u = span(k, AGAIN + 4, 192); return [98, mix(65, 49, u * (2 - u)), Math.floor((k - AGAIN) / 4)]; }
    const u = span(k, 192, DOWN);
    return [mix(98, 100, swing(u)), mix(49, 86, u * u), 2];
  }
}

// ---- The engine and its puffs ----

/** Pixels of the building's picture, as the stand below is placed: its anchor 20 rows above the front's foot. */
const there: Put = (col, row, colour) => [(col - 99.5) / 10, 0, (87.5 - row) / 7.07, colour];

/** A grunt: the engine's chimney and nose a pixel bigger, in front-engine.png's own colours. */
function swell(): Dot[] {
  const dots: Dot[] = [], rect = (c0: number, c1: number, r0: number, r1: number, colour: string) => { for (let c = c0; c <= c1; c++) for (let r = r0; r <= r1; r++) dots.push(there(c, r, colour)); };
  // the red top of the chimney, a pixel wider and taller
  rect(94, 102, 63, 68, "#7c2938");
  rect(95, 101, 64, 65, "#e16052"); rect(94, 102, 66, 66, "#83364f"); rect(95, 101, 66, 66, "#e16052");
  rect(94, 102, 67, 68, "#4e0632"); rect(95, 101, 67, 67, "#9e3443"); rect(96, 100, 68, 68, "#9e3443");
  // and the boiler's nose and back
  rect(94, 94, 69, 79, "#2d514a"); rect(95, 95, 72, 77, "#54924f"); rect(101, 104, 68, 68, "#1e3841");
  return dots;
}

/** A round puff of smoke about (col, row). */
function puff(col: number, row: number, r: number): Dot[] {
  const dots: Dot[] = [], R = Math.ceil(r);
  for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) {
    const d = Math.hypot(i, j);
    if (d > r + .3) continue;
    const colour = d > r - .8 ? "#8b7cac" : i + j > r * .5 ? "#c8c1c8" : i + j < -r * .6 ? "#faf3e0" : "#e6e3e3";
    dots.push(there(Math.round(col) + i, Math.round(row) + j, colour));
  }
  return dots;
}

/** A puff leaving the chimney at frame `from`, rising to `top`, then breaking into three. */
function smoke(k: number, from: number, top: number): Dot[] {
  const t = k - from;
  if (t < 0 || t >= 34) return [];
  const u = Math.min(1, t / 22), row = mix(61, top, u * (2 - u));
  if (t < 24) return puff(98, row, Math.min(6, 2 + t / 3));
  const apart = 4 + (t - 24) * .7, r = 3.2 - (t - 24) * .27;
  return [...puff(98 - apart, row + 1, r), ...puff(98 + apart, row, r), ...puff(98, row - apart * .6, r * .8)];
}

function sky(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [], grunt = (at: number) => (k >= at && k < at + 4) || (k >= at + 6 && k < at + 9);
  if (grunt(GRUNT) || grunt(AGAIN - 2)) dots.push(...swell());
  dots.push(...smoke(k, GRUNT + 4, 50), ...smoke(k, AGAIN + 2, 53));
  const c = aloft(k);
  const [col, row, turn] = c ?? [];
  if (c) dots.push(...cap(there, col!, row!, turn!, 0, k < LANDS || (k >= AGAIN + 4)));
  return dots;
}

// ---- The one below ----

/** The top of whoever it is, and how far its front is, without their arms. */
const bulk = (s: Solids) => s.list.filter((q) => !(q.kind === "ball" && q.r === .075));

function limb(s: Solids, a: V3, b: V3) {
  for (let i = 0; i < 8; i++) s.ball("black", mix(a[0], b[0], i / 7), mix(a[1], b[1], i / 7), mix(a[2], b[2], i / 7), .075);
}

const hold = (k: number) => (s: Solids, p: Body, hands: V3[]): Dot[] => {
  const dots: Dot[] = [], dx = X(k), hop = p.pose.hop ?? 0, body = bulk(s);
  const top = Math.max(...body.map((q) => q.hi[2])), deep = -Math.min(...body.map((q) => q.lo[1]));
  // A pixel of the building's picture, in their own.
  const here: Put = (col, row, colour) => [(col - 99.5) / 10 - dx, 0, (113.5 - row) / 7.07 - hop, colour];
  const mid = 100 + Math.round(dx * 10);
  const head = Math.round(114 - (top + hop) * 7.07), eyes = Math.round(114 - ((p.eyeline ?? top - .5) + hop - Math.min(deep, .45)) * 7.07);
  // As it is worn: on top of the head; or jammed down over the eyes.
  const worn = head + 2, low = Math.max(eyes, head + 4), deeper = Math.min(1, Math.max(0, low - head - 5));
  if (k < OFF) dots.push(...cap(here, mid, worn - (k >= GRUNT + 6 && k % 2 ? 1 : 0), 2));
  else if (k < OFF + 6) { const t = span(k, OFF, OFF + 6); dots.push(...cap(here, 100, mix(worn, 86, t * t), 2)); }
  else if (k >= DOWN && k < ON) { const t = span(k, DOWN, ON); dots.push(...cap(here, 100, mix(86, low, t), 2)); }
  else if (k >= ON && k < RIGHT) {
    // Back to front: its back to us while they face us, and its peak once they turn their back.
    const squash = k < ON + 4 ? 1 : 0;
    dots.push(...cap(here, mid, low + squash, p.face === 0 ? 2 : 0, deeper));
  } else if (k >= RIGHT) {
    // Round it goes, and up where it belongs.
    const t = span(k, RIGHT, RIGHT + 14);
    dots.push(...cap(here, mid, mix(low, worn, swing(t * 1.4 - .4)), k < RIGHT + 4 ? 0 : k < RIGHT + 9 ? 1 : 2, Math.round(deeper * (1 - swing(t)))));
  }
  // Soot: a black cloud bursts out from under it as it lands, and leaves its smudges on cheeks and chin.
  if (k >= ON && k < ON + 12) {
    const far = 5 + (k - ON) * .6;
    for (const [i, j] of [[-1, -.2], [1, -.2], [-.8, .5], [.8, .5]]) {
      const col = mid + Math.round(i * far), row = low - 2 + Math.round(j * far);
      for (const [a, b] of k < ON + 7 ? [[0, 0], [1, 0], [0, 1], [1, 1], [-1, 0], [0, -1]] : [[0, 0]]) dots.push(here(col + a, row + b, "#4c3d48"));
    }
  }
  if (p.face === 0 && k >= ON && k < RIGHT) {
    for (const [i, j] of [[-3, 1], [-2, 1], [-3, 2], [2, 2], [3, 2], [3, 1], [0, 3], [1, 3]]) dots.push(here(mid + i, low + j, "#38343f"));
  }
  // A shout when they see where it went: ink on a pale ground, so that it shows on the wall.
  if (k >= 168 && k < 178) for (let i = -1; i <= 2; i++) for (let j = -1; j <= 6; j++)
    dots.push(here(mid + 7 + i, head - 8 + j, i >= 0 && i < 2 && j >= 0 && j < 6 && j !== 4 ? "#230820" : "#faf3e0"));
  // A hand shading the eyes as they peer; and the salute.
  const peering = k >= 22 && k < GRUNT + 4, saluting = k >= ROUND + 6 && k < RIGHT - 4, turning = k >= RIGHT && k < RIGHT + 12;
  if (peering || saluting || turning) {
    const [x, y, z] = hands[0];
    const col = peering ? mid - 6 : saluting ? mid + 6 : mid + 5 + (k % 6 < 3 ? 0 : -1);
    const row = peering ? head + 3 : low - 3;
    const [hx, , hz] = here(col, row, ""), hand: V3 = [hx, -.3, hz + .3];
    const elbow: V3 = [mix(x, hand[0], .5) + (peering ? -.2 : .3), mix(y, -.3, .5), mix(z, hand[2], .35)];
    limb(s, [x, y, z], elbow); limb(s, elbow, hand);
    s.ball("black", hand[0] + (peering ? .08 : -.08), hand[1], hand[2], .1);
  }
  return dots;
};

const down = (side: -1 | 1): Arm => [side, .12, 0, -.32];
const out = (side: -1 | 1, up = .22): Arm => [side, .42, .12, up];

function pose(_seat: number, k: number): Pose {
  const x = X(k), arms: Arm[] = [down(-1), down(1)];
  const p: Pose = { dx: x, arms, hold: hold(k), blink: [10, 11, 156, 157, 244, 245].includes(k) };
  const face = (f: Face) => (p.face = f);
  const walk = (f: Face) => { face(f); p.step = Math.floor(k / 3) % 4; };
  // A stub finds the shoulder for an arm drawn in `hold`.
  const own = (side: -1 | 1) => (p.arms = [[side, 0, 0, 0], down(side < 0 ? 1 : -1)]);
  if (k >= 16 && k < GRUNT + 4) {
    // Up on their toes, peering.
    face(3);
    p.look = [0, 1];
    p.hop = .22 * swing(span(k, 22, 30));
    if (k >= 22) own(-1);
  } else if (k >= GRUNT + 4 && k < 88) {
    // Oh! Up it goes.
    face(0);
    p.look = [0, 1];
    p.hop = k >= OFF && k < OFF + 8 ? .25 * Math.sin(Math.PI * span(k, OFF, OFF + 8)) : 0;
    if (k >= OFF + 4) p.arms = [out(-1, .36), out(1, .36)];
  } else if (k >= 88 && k < 136) {
    // This way! No, that way! Arms out, eyes up.
    p.arms = [out(-1), out(1)];
    p.look = [0, 1];
    if ((k < 102) || (k >= 104 && k < 118) || (k >= 120 && k < 134)) walk(k >= 104 && k < 118 ? 3 : 1);
    else face(0);
  } else if (k >= 136 && k < 162) {
    // Ready for it... where is it?
    face(k >= LANDS + 6 && k < LANDS + 10 ? 3 : k >= LANDS + 10 && k < LANDS + 14 ? 1 : 0);
    if (k < LANDS + 4) { p.arms = [out(-1, .05), out(1, .05)]; p.blink = k >= LANDS - 4; }
    else p.look = k % 14 < 7 ? [-1, 0] : [1, 0];
  } else if (k >= 162 && k < 176) walk(3);
  else if (k >= 176 && k < AGAIN + 8) {
    // There! Behind them all along.
    face(3);
    p.look = [0, 1];
  } else if (k >= AGAIN + 8 && k < ON) {
    face(0);
    p.look = [0, 1];
    p.arms = [out(-1, .3), out(1, .3)];
  } else if (k >= ON && k < ROUND) {
    // Who turned out the lights?
    face(0);
    p.sunk = k < ON + 4 ? .14 : 0;
    const feel = k >= ON + 8 ? .12 * Math.sin((k - ON - 8) / 4) : 0;
    p.arms = k < ON + 6 ? [out(-1, .1), out(1, .1)] : [[-1, .25 + feel, .3, -.05], [1, .25 - feel, .3, -.05]];
    p.lean = k >= ON + 8 ? .08 * Math.sin((k - ON - 8) / 4) : 0;
  } else if (k >= ROUND && k < RIGHT - 4) {
    face(2);
    if (k >= ROUND + 6) own(1);
  } else if (k >= RIGHT && k < RIGHT + 12) own(1);
  return p;
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 2 }], least: 1,
  pose,
  // Its anchor 20 rows up, so that its picture reaches the cap at its highest; no shadows fall from dots.
  stand: [{ x: 0, y: .9 + 20 / (10 * Math.SQRT1_2), draw: sky }],
} satisfies Act;
